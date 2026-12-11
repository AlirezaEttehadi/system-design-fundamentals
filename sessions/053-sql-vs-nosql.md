---
theme: default
title: SQL vs NoSQL
info: |
  SQL vs NoSQL — System Design Fundamentals, Session 53.
  A Persian-narrated educational video covering relational vs non-relational
  data stores: schema-on-write vs schema-on-read, normalization and
  denormalization, querying trade-offs, ACID and eventual consistency,
  scaling paths, workload examples, myths, selection guidance, and
  polyglot persistence.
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
duration: 20min
timer: countdown
defaults:
  layout: default
seoMeta:
  ogTitle: SQL vs NoSQL
  ogDescription: Choosing a data store by workload and trade-offs
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 53</div>
<h1 style="font-size: 2.55rem; line-height: 1.05">SQL <span style="color:#93a6bd; font-weight:500">vs</span><br><span style="color:#c4b5fd">NoSQL</span></h1>
<div class="mt-3 text-base muted leading-snug">Choosing a data store by workload and trade-offs</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip" style="font-size: 0.68rem; padding: 0.12rem 0.5rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">SQL</span>
<span class="sc-chip" style="font-size: 0.68rem; padding: 0.12rem 0.5rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">NoSQL</span>
<span class="sc-chip gold" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Trade-offs</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 480 280" class="sc-svg">
<!-- SQL side -->
<g class="sc-in" style="--d:.06s">
<rect x="16" y="24" width="200" height="232" rx="16" fill="rgba(125,211,252,0.08)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="116" y="52" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">Relational</text>
<!-- mini table -->
<rect x="40" y="72" width="152" height="28" rx="6" fill="rgba(125,211,252,0.18)" stroke="#7dd3fc" />
<text x="116" y="91" text-anchor="middle" fill="#e0f2fe" style="font-size: 12px" font-weight="700">users</text>
<rect x="40" y="108" width="152" height="22" rx="4" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
<text x="52" y="123" fill="#93a6bd" style="font-size: 10px" class="sc-mono">id · name · email</text>
<rect x="40" y="138" width="152" height="22" rx="4" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
<text x="52" y="153" fill="#93a6bd" style="font-size: 10px" class="sc-mono">1 · Ada · a@…</text>
<rect x="40" y="168" width="152" height="22" rx="4" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
<text x="52" y="183" fill="#93a6bd" style="font-size: 10px" class="sc-mono">2 · Lin · l@…</text>
<text x="116" y="230" text-anchor="middle" fill="#7dd3fc" style="font-size: 12px" font-weight="700">Tables &amp; joins</text>
</g>
<!-- NoSQL side -->
<g class="sc-in" style="--d:.16s">
<rect x="264" y="24" width="200" height="232" rx="16" fill="rgba(168,85,247,0.08)" stroke="#c4b5fd" stroke-width="1.8" />
<text x="364" y="52" text-anchor="middle" fill="#e9d5ff" style="font-size: 15px" font-weight="800">Distributed</text>
<rect x="288" y="72" width="152" height="48" rx="8" fill="rgba(168,85,247,0.14)" stroke="#c4b5fd" />
<text x="364" y="92" text-anchor="middle" fill="#e9d5ff" style="font-size: 11px" font-weight="700">doc · order:101</text>
<text x="364" y="110" text-anchor="middle" fill="#93a6bd" style="font-size: 10px" class="sc-mono">{ items: [...] }</text>
<rect x="288" y="132" width="70" height="36" rx="8" fill="rgba(251,146,60,0.12)" stroke="#fb923c" />
<text x="323" y="154" text-anchor="middle" fill="#fdba74" style="font-size: 11px" font-weight="700">kv</text>
<rect x="378" y="132" width="62" height="36" rx="8" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" />
<text x="409" y="154" text-anchor="middle" fill="#e9d5ff" style="font-size: 11px" font-weight="700">col</text>
<rect x="288" y="180" width="152" height="28" rx="8" fill="rgba(251,146,60,0.1)" stroke="#fb923c" />
<text x="364" y="199" text-anchor="middle" fill="#fdba74" style="font-size: 11px" font-weight="700">partitioned records</text>
<text x="364" y="230" text-anchor="middle" fill="#c4b5fd" style="font-size: 12px" font-weight="700">Flexible models</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام، خوش اومدید به جلسه‌ی پنجاه‌وسوم. امروز می‌خوایم درباره‌ی SQL vs NoSQL حرف بزنیم. انتخاب data store بر اساس workload و trade-offهاست، نه بر اساس مد یا محبوبیت.

روی اسلاید یه دوگانه‌ی ساده می‌بینید. این‌ور، آبی، جدول‌های relational با Join. اون‌ور، بنفش، رکوردهای توزیع‌شده با مدل‌های منعطف. پیام اصلی اینه که هیچ‌کدوم مطلقاً بهتر نیست. هر دسته برای شکل خاصی از داده، query، و مقیاس طراحی شده.

حدود بیست دقیقه وقت داریم. مدل‌ها، schema، transaction، scalability، و یه چارچوب تصمیم رو مرور می‌کنیم تا بتونید آگاهانه انتخاب کنید.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Framing</div>

# The Decision

<div class="sc-lead">SQL vs NoSQL is a system-design choice — not a popularity contest.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.45rem">
<div v-click class="sc-card sc-in" style="--d:.04s; padding: 0.55rem 0.7rem; border-color: rgba(125,211,252,0.4); text-align: center">
<div style="font-size: 0.88rem; color:#bae6fd; font-weight:700">Data modeling</div>
</div>
<div v-click class="sc-card sc-in" style="--d:.06s; padding: 0.55rem 0.7rem; border-color: rgba(125,211,252,0.4); text-align: center">
<div style="font-size: 0.88rem; color:#bae6fd; font-weight:700">Querying</div>
</div>
<div v-click class="sc-card sc-in" style="--d:.08s; padding: 0.55rem 0.7rem; border-color: rgba(168,85,247,0.4); text-align: center">
<div style="font-size: 0.88rem; color:#e9d5ff; font-weight:700">Failure behavior</div>
</div>
<div v-click class="sc-card sc-in" style="--d:.1s; padding: 0.55rem 0.7rem; border-color: rgba(168,85,247,0.4); text-align: center">
<div style="font-size: 0.88rem; color:#e9d5ff; font-weight:700">Scaling</div>
</div>
<div v-click class="sc-card sc-in" style="--d:.12s; padding: 0.55rem 0.7rem; border-color: rgba(251,146,60,0.45); text-align: center">
<div style="font-size: 0.88rem; color:#fdba74; font-weight:700">Consistency</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(244,193,74,0.5); text-align: center; grid-column: 1 / -1">
<div style="font-size: 0.92rem; color:#fde68a; font-weight:700">What trade-offs does this workload require?</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

این تصمیم یه انتخاب معماریه، نه مسابقه‌ی محبوبیت. وقتی می‌گیم SQL یا NoSQL، در واقع داریم درباره‌ی مدل‌سازی داده، شکل queryها، رفتار موقع خرابی، مسیر مقیاس، و سطح consistency حرف می‌زنیم.

هر کلیک یه بُعد رو نشون می‌ده تا معلوم بشه بحث فقط «کدوم فناوری ترنده» نیست. سؤال وسط اسلاید رو برجسته کن: این workload به چه trade-offهایی نیاز داره؟ جواب درست از تحلیل نیاز میاد، نه از برچسب دیتابیس.

</div>
-->

---
layout: default
class: sc
section: SQL
---

<div class="sc-kicker">Relational</div>

# What Is a SQL Database?

<div class="sc-lead" style="font-size: 0.95rem">Tables, enforced schema, and relationships via keys.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem; align-items: start">
<div>
<svg viewBox="0 0 420 210" class="sc-svg">
<g class="sc-in" style="--d:.05s">
<rect x="20" y="20" width="160" height="100" rx="12" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
<text x="100" y="44" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">users</text>
<text x="36" y="68" fill="#93a6bd" style="font-size: 11px" class="sc-mono">id (PK)</text>
<text x="36" y="88" fill="#d5e0ee" style="font-size: 11px" class="sc-mono">name</text>
<text x="36" y="108" fill="#d5e0ee" style="font-size: 11px" class="sc-mono">email</text>
</g>
<g class="sc-in" style="--d:.12s">
<ScArrow :x1="180" :y1="70" :x2="230" :y2="70" color="#7dd3fc" :width="2" flow />
<rect x="250" y="20" width="150" height="120" rx="12" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
<text x="325" y="44" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">orders</text>
<text x="266" y="68" fill="#93a6bd" style="font-size: 11px" class="sc-mono">id (PK)</text>
<text x="266" y="88" fill="#7dd3fc" style="font-size: 11px" class="sc-mono">user_id (FK)</text>
<text x="266" y="108" fill="#d5e0ee" style="font-size: 11px" class="sc-mono">total</text>
<text x="266" y="128" fill="#d5e0ee" style="font-size: 11px" class="sc-mono">created_at</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="20" y="150" width="380" height="48" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="36" y="180" fill="#93a6bd" style="font-size: 12px" class="sc-mono">SELECT * FROM orders JOIN users ON …</text>
</g>
</svg>
</div>
<div>
<div class="sc-list" style="gap: 0.28rem">
<div v-click class="sc-card item" style="padding: 0.4rem 0.7rem 0.4rem 2rem !important; font-size: 0.78rem">Tables · rows and columns</div>
<div v-click class="sc-card item" style="padding: 0.4rem 0.7rem 0.4rem 2rem !important; font-size: 0.78rem">Enforced schema</div>
<div v-click class="sc-card item" style="padding: 0.4rem 0.7rem 0.4rem 2rem !important; font-size: 0.78rem">Primary key</div>
<div v-click class="sc-card item" style="padding: 0.4rem 0.7rem 0.4rem 2rem !important; font-size: 0.78rem">Foreign key</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

دیتابیس SQL داده رو توی جدول نگه می‌داره: ردیف و ستون، با schema اجباری. Primary key هویت هر ردیف رو مشخص می‌کنه و foreign key رابطه رو می‌سازه. توی مثال، user_id توی جدول سفارش‌ها به users وصل می‌شه. یعنی هر سفارش مال یه کاربر شناخته‌شده‌ست.

با کلیک‌ها جزءها رو یکی‌یکی معرفی کن، بعد مثال JOIN رو نشون بده. پیام مهم: رابطه‌ها توی مدل داده ثبت می‌شن و موقع query با SQL با هم ترکیب می‌شن.

</div>
-->

---
layout: default
class: sc
section: NoSQL
---

<div class="sc-kicker">Non-relational</div>

# What Is NoSQL?

<div class="sc-lead" style="font-size: 0.95rem">An umbrella term for several different data models.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.4rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(251,146,60,0.45)">
<div class="sc-chip" style="font-size: 0.55rem; border-color: rgba(251,146,60,0.5); color:#fdba74">Key-value</div>
<div style="font-size: 0.84rem; color:#fdba74; font-weight:700; margin-top: 0.35rem">Redis, DynamoDB</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Known key → fast get / set</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(168,85,247,0.45)">
<div class="sc-chip" style="font-size: 0.55rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">Document</div>
<div style="font-size: 0.84rem; color:#e9d5ff; font-weight:700; margin-top: 0.35rem">MongoDB</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Nested JSON-like records</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(196,181,253,0.45)">
<div class="sc-chip" style="font-size: 0.55rem; border-color: rgba(196,181,253,0.5); color:#ddd6fe">Wide-column</div>
<div style="font-size: 0.84rem; color:#ddd6fe; font-weight:700; margin-top: 0.35rem">Cassandra</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Partitioned rows, high write volume</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.55rem">Graph</div>
<div style="font-size: 0.84rem; color:#fde68a; font-weight:700; margin-top: 0.35rem">Neo4j</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Nodes and edges as first-class data</div>
</div>
</div>

<div v-click class="sc-card bad mt-2" style="padding: 0.45rem 0.85rem; text-align: center">
<div style="font-size: 0.8rem; color:#fecaca; font-weight:700">NoSQL is an umbrella term, not one database model.</div>
</div>
<!--
<div dir="rtl" lang="fa">

NoSQL یه چتر واژه‌ست، نه یه مدل واحد. چهار خانواده‌ی رایج رو نشون بده. key-value مثل Redis و DynamoDB. document مثل MongoDB. wide-column مثل Cassandra. و graph مثل Neo4j.

هر خانواده الگوی دسترسی و محدودیت خودش رو داره. اشتباه رایج اینه که همه‌ی NoSQLها رو یه فناوری یکسان فرض کنیم. با کلیک هشدار پایانی رو نشون بده و تأکید کن انتخاب باید روی خانواده‌ی مناسب باشه، نه روی برچسب کلی.

</div>
-->

---
layout: default
class: sc
section: Schema
---

<div class="sc-kicker">Structure</div>

# Schema-on-Write vs Schema-on-Read

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(125,211,252,0.5)">
<div class="sc-chip" style="font-size: 0.58rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">SQL · Schema-on-write</div>
<div class="sc-list mt-2" style="gap: 0.3rem">
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.74rem">Database enforces structure</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.74rem">Invalid rows are rejected</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.74rem">Structural changes require migrations</div>
</div>
</div>
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(168,85,247,0.5)">
<div class="sc-chip" style="font-size: 0.58rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">NoSQL · Schema-on-read</div>
<div class="sc-list mt-2" style="gap: 0.3rem">
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.74rem">Application interprets structure</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.74rem">Records may have different fields</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.74rem">New fields can be introduced gradually</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

فرق کلیدی اینه که مسئولیت کجاست. توی schema-on-write دیتابیس ساختار رو اجباری می‌کنه. ردیف نامعتبر رد می‌شه و عوض کردن ساختار معمولاً migration می‌خواد. توی schema-on-read اپ شکل داده رو تفسیر می‌کنه. رکوردها می‌تونن فیلدهای متفاوت داشته باشن و فیلد جدید رو می‌تونید کم‌کم اضافه کنید.

ریسک SQL: migrationهای سنگین و زمان‌بر. ریسک NoSQL: ناسازگاری تدریجی رکوردها، اگه اپ همه‌ی نسخه‌ها رو درست نخونه. هر دو رو به عنوان جابه‌جایی مسئولیت توضیح بده، نه برتری مطلق.

</div>
-->

---
layout: default
class: sc
section: Schema
---

<div class="sc-kicker">Evolution</div>

# Schema Evolution

<div class="sc-lead" style="font-size: 0.9rem">Adding <span class="sc-mono" style="color:#bae6fd">phone_number</span> — two different paths.</div>

<svg viewBox="0 0 920 130" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="20" y="28" width="240" height="74" rx="12" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
<text x="140" y="58" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">1 · Existing users table</text>
<text x="140" y="80" text-anchor="middle" fill="#93a6bd" style="font-size: 11px" class="sc-mono">id · name · email</text>
</g>
<ScArrow :x1="270" :y1="65" :x2="310" :y2="65" color="#94a3b8" :width="2" />
<g v-click class="sc-in" style="--d:.06s">
<rect x="330" y="28" width="260" height="74" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
<text x="460" y="58" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">2 · Add phone_number</text>
<text x="460" y="80" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">column or field</text>
</g>
<ScArrow :x1="600" :y1="65" :x2="640" :y2="65" color="#94a3b8" :width="2" />
<g v-click class="sc-in" style="--d:.08s">
<rect x="660" y="28" width="240" height="74" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
<text x="780" y="58" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">3 · Deploy app changes</text>
<text x="780" y="80" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">read / write new field</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.45rem">
<div v-click class="sc-card" style="padding: 0.5rem 0.75rem; border-color: rgba(125,211,252,0.45)">
<div style="font-size: 0.8rem; color:#bae6fd; font-weight:700">SQL: alter table first</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Plan migrations on large tables carefully</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.75rem; border-color: rgba(168,85,247,0.45)">
<div style="font-size: 0.8rem; color:#e9d5ff; font-weight:700">NoSQL: begin writing the new field</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Older records may lack the field</div>
</div>
</div>

<div v-click class="sc-card mt-2" style="padding: 0.4rem 0.85rem; border-color: rgba(244,193,74,0.45); text-align: center">
<div style="font-size: 0.78rem; color:#fde68a; font-weight:700">Flexibility moves responsibility into application code.</div>
</div>
<!--
<div dir="rtl" lang="fa">

timeline مهاجرت رو قدم‌به‌قدم باز کن. جدول فعلی کاربرها، اضافه کردن phone_number، بعد deploy تغییرهای اپ. توی SQL معمولاً اول ALTER TABLE میاد. روی جدول‌های بزرگ این کار برنامه‌ریزی می‌خواد. توی NoSQL می‌تونید نوشتن فیلد جدید رو شروع کنید، ولی رکوردهای قدیمی ممکنه اون فیلد رو نداشته باشن.

با کلیک پایانی بگو انعطاف، مسئولیت رو می‌ندازه روی کد اپ. انعطاف رایگان نیست. ناسازگاری نسخه‌های داده باید توی لایه‌ی برنامه مدیریت بشه.

</div>
-->

---
layout: default
class: sc
section: Modeling
---

<div class="sc-kicker">SQL modeling</div>

# Normalization and Joins

<div class="sc-lead" style="font-size: 0.9rem">Separate entities · combine them at query time.</div>

<svg viewBox="0 0 920 150" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="30" width="200" height="90" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="140" y="70" text-anchor="middle" fill="#bae6fd" style="font-size: 16px" font-weight="800">Users</text>
<text x="140" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">identity once</text>
</g>
<ScArrow :x1="250" :y1="75" :x2="300" :y2="75" color="#7dd3fc" :width="2.2" flow />
<g class="sc-in" style="--d:.1s">
<rect x="320" y="30" width="200" height="90" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="420" y="70" text-anchor="middle" fill="#bae6fd" style="font-size: 16px" font-weight="800">Orders</text>
<text x="420" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">references users</text>
</g>
<ScArrow :x1="530" :y1="75" :x2="580" :y2="75" color="#7dd3fc" :width="2.2" flow />
<g class="sc-in" style="--d:.15s">
<rect x="600" y="30" width="200" height="90" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="700" y="70" text-anchor="middle" fill="#bae6fd" style="font-size: 16px" font-weight="800">Products</text>
<text x="700" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">catalog facts</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.45rem">
<div v-click class="sc-card" style="padding: 0.5rem 0.8rem; border-color: rgba(125,211,252,0.45); text-align: center">
<div style="font-size: 0.86rem; color:#bae6fd; font-weight:700">Normalize · store each fact once</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.8rem; text-align: center">
<div style="font-size: 0.82rem; color:#d5e0ee" class="sc-mono">SELECT · JOIN · WHERE</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

توی مدل relational موجودیت‌ها جدا می‌شن: کاربرها، سفارش‌ها، محصول‌ها. هدف normalize اینه که هر واقعیت یه بار ذخیره بشه تا آپدیت متناقض کمتر پیش بیاد. رابطه‌ها با کلید نگه داشته می‌شن و موقع query با JOIN ترکیب می‌شن.

کلیدواژه‌های SELECT، JOIN و WHERE رو به عنوان زبان ترکیب داده معرفی کن. پیام اسلاید: SQL موقع نوشتن از تکرار دوری می‌کنه و موقع خوندن قطعه‌ها رو به هم می‌چسبونه. این الگو برای گزارش‌های متنوع و یکپارچگی داده خیلی قویه.

</div>
-->

---
layout: default
class: sc
section: Modeling
---

<div class="sc-kicker">NoSQL modeling</div>

# Denormalization and Embedding

<div class="sc-lead" style="font-size: 0.9rem">Store related data together for the read shape.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem; align-items: start">
<div v-click>
<pre class="sc-card" style="padding: 0.7rem 0.9rem; margin: 0; font-size: 0.72rem; line-height: 1.45; border-color: rgba(168,85,247,0.5); color:#e9d5ff; overflow: hidden"><code class="sc-mono">{
  "_id": "order:101",
  "user": "Ada",
  "shipping": {
    "city": "Tehran",
    "zip": "14…"
  },
  "items": [{
    "name": "Keyboard",
    "price": 79
  }]
}</code></pre>
</div>
<div>
<div v-click class="sc-card" style="padding: 0.5rem 0.75rem; border-color: rgba(168,85,247,0.45)">
<div style="font-size: 0.84rem; color:#e9d5ff; font-weight:700">Denormalize</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Optimize for the read shape</div>
</div>
<div v-click class="sc-card mt-2" style="padding: 0.5rem 0.75rem; border-color: rgba(251,146,60,0.45)">
<div style="font-size: 0.8rem; color:#fdba74; font-weight:700">Embedded shipping address</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">No join needed for order view</div>
</div>
<div v-click class="sc-card mt-2" style="padding: 0.5rem 0.75rem; border-color: rgba(251,146,60,0.45)">
<div style="font-size: 0.8rem; color:#fdba74; font-weight:700">Embedded product name &amp; price</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Snapshot for this order</div>
</div>
<div v-click class="sc-card bad mt-2" style="padding: 0.45rem 0.75rem; text-align: center">
<div style="font-size: 0.76rem; color:#fecaca; font-weight:700">Copies must be kept in sync.</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

توی خیلی از طراحی‌های NoSQL، داده‌های مرتبط داخل یه سند embed می‌شن تا شکل خوندن سریع باشه. آدرس ارسال و اسم و قیمت محصول کنار سفارش میان. برای نشون دادن سفارش معمولاً Join لازم نیست.

این denormalize است: بهینه‌سازی برای الگوی خوندن. هزینه‌ش رو با کلیک آخر بگو. کپی‌ها باید با هم sync بمونن. اگه قیمت کاتالوگ عوض بشه، نسخه‌های کپی‌شده توی سفارش‌های مختلف ممکنه استراتژی آپدیت بخوان، یا باید snapshot رو بپذیرید.

</div>
-->

---
layout: default
class: sc
section: Queries
---

<div class="sc-kicker">Access</div>

# Querying: Flexible vs Predefined

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(125,211,252,0.5)">
<div class="sc-chip" style="font-size: 0.58rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">SQL</div>
<div class="sc-list mt-2" style="gap: 0.28rem">
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.76rem">Filters</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.76rem">Joins</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.76rem">Aggregates</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.76rem">Sorting</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.76rem">Ad hoc questions</div>
</div>
</div>
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(168,85,247,0.5)">
<div class="sc-chip" style="font-size: 0.58rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">NoSQL</div>
<div class="sc-list mt-2" style="gap: 0.28rem">
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.76rem">Access patterns defined first</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.76rem">Partition-key-oriented queries</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.76rem">Multiple tables or indexes may serve different questions</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

SQL آزادی query بیشتری می‌ده: فیلتر، Join، aggregation، sort، و سؤال‌های ad-hoc که از قبل طراحی نشدن. توی خیلی از سیستم‌های NoSQL الگوهای دسترسی اول تعریف می‌شن. queryها حول partition key می‌چرخن و برای سؤال‌های متفاوت ممکنه جدول یا index جدا لازم باشه.

هر دو ستون رو با کلیک باز کن و تضاد رو واضح بگو. آزادی، در برابر کارایی وقتی الگو از قبل شناخته شده. هیچ‌کدوم همیشه برنده نیست. بستگی داره به نوع سؤال‌های آینده‌ی محصول.

</div>
-->

---
layout: default
class: sc
section: Consistency
---

<div class="sc-kicker">ACID</div>

# Transactions and ACID

<div class="sc-lead" style="font-size: 0.9rem">Both sides of a transfer succeed — or neither does.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem; align-items: start">
<svg viewBox="0 0 440 200" class="sc-svg">
<g class="sc-in" style="--d:.05s">
<rect x="20" y="30" width="160" height="80" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="100" y="62" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">Account A</text>
<text x="100" y="88" text-anchor="middle" fill="#fb7185" style="font-size: 18px" font-weight="800">−$100</text>
</g>
<g class="sc-in" style="--d:.1s">
<ScArrow :x1="190" :y1="70" :x2="230" :y2="70" color="#94a3b8" :width="2" />
<rect x="250" y="30" width="160" height="80" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="330" y="62" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Account B</text>
<text x="330" y="88" text-anchor="middle" fill="#34d399" style="font-size: 18px" font-weight="800">+$100</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="60" y="130" width="320" height="52" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="220" y="162" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" class="sc-mono">BEGIN · UPDATE · UPDATE · COMMIT</text>
</g>
</svg>
<div>
<div class="sc-grid-2" style="gap: 0.35rem">
<div v-click class="sc-card" style="padding: 0.45rem 0.55rem; text-align: center; border-color: rgba(125,211,252,0.4)">
<div style="font-size: 0.78rem; color:#bae6fd; font-weight:700">Atomicity</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.55rem; text-align: center; border-color: rgba(125,211,252,0.4)">
<div style="font-size: 0.78rem; color:#bae6fd; font-weight:700">Consistency</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.55rem; text-align: center; border-color: rgba(125,211,252,0.4)">
<div style="font-size: 0.78rem; color:#bae6fd; font-weight:700">Isolation</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.55rem; text-align: center; border-color: rgba(125,211,252,0.4)">
<div style="font-size: 0.78rem; color:#bae6fd; font-weight:700">Durability</div>
</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

برای پرداخت و انتقال وجه، هر دو تغییر باید با هم موفق بشن یا هیچ‌کدوم اعمال نشه. اگه از حساب A کم بشه ولی به حساب B اضافه نشه، پول گم می‌شه. برای همین transaction با BEGIN، دو تا UPDATE، و COMMIT معنا پیدا می‌کنه.

چهار ویژگی ACID رو یکی‌یکی نشون بده: Atomicity، Consistency، Isolation، Durability. اینا دلیل رایج انتخاب دیتابیس relational برای پول و موجودی‌ان، جایی که correctness بر راحتی مقیاس افقی اولویت داره.

</div>
-->

---
layout: default
class: sc
section: Consistency
---

<div class="sc-kicker">Replication</div>

# Eventual Consistency

<div class="sc-lead" style="font-size: 0.9rem">Replicas may temporarily diverge — then converge.</div>

<svg viewBox="0 0 920 150" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="30" width="220" height="90" rx="14" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" />
<text x="150" y="68" text-anchor="middle" fill="#e9d5ff" style="font-size: 14px" font-weight="800">1 · Write to replica A</text>
<text x="150" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">accepted quickly</text>
</g>
<ScArrow :x1="270" :y1="75" :x2="320" :y2="75" color="#94a3b8" :width="2" />
<g v-click class="sc-in" style="--d:.08s">
<rect x="340" y="30" width="240" height="90" rx="14" fill="rgba(251,146,60,0.12)" stroke="#fb923c" />
<text x="460" y="68" text-anchor="middle" fill="#fdba74" style="font-size: 14px" font-weight="800">2 · Replica B differs</text>
<text x="460" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">temporary divergence</text>
</g>
<ScArrow :x1="590" :y1="75" :x2="640" :y2="75" color="#94a3b8" :width="2" />
<g v-click class="sc-in" style="--d:.1s">
<rect x="660" y="30" width="220" height="90" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="770" y="68" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">3 · Replicas converge</text>
<text x="770" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">same value eventually</text>
</g>
</svg>

<div class="sc-grid-3 mt-2" style="gap: 0.4rem">
<div v-click class="sc-card" style="padding: 0.45rem 0.6rem; text-align: center; border-color: rgba(168,85,247,0.4)">
<div style="font-size: 0.78rem; color:#e9d5ff; font-weight:700">Lower latency</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.6rem; text-align: center; border-color: rgba(168,85,247,0.4)">
<div style="font-size: 0.78rem; color:#e9d5ff; font-weight:700">Higher availability</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.6rem; text-align: center; border-color: rgba(251,146,60,0.45)">
<div style="font-size: 0.78rem; color:#fdba74; font-weight:700">Temporary divergence</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

Eventual consistency یعنی بعد از نوشتن، همه‌ی replicaها فوراً یکسان نیستن. ممکنه یه مدت فرق داشته باشن و بعد همگرا بشن. این مدل اغلب latency کمتر و availability بالاتر میاره، در ازای اینکه اختلاف موقت رو بپذیرید.

timeline سه‌مرحله‌ای رو با کلیک باز کن. بگو بعضی دیتابیس‌های NoSQL می‌ذارن سطح consistency رو برای هر query تنظیم کنید. یعنی برای بعضی خوندن‌ها می‌تونید سخت‌گیرتر باشید. سؤال طراحی اینه: کاربر تا چه حد اختلاف موقت رو تحمل می‌کنه؟

</div>
-->

---
layout: default
class: sc
section: Consistency
---

<div class="sc-kicker">Modern NoSQL</div>

# Transactions in Modern NoSQL

<div class="sc-lead" style="font-size: 0.95rem">The SQL / NoSQL distinction has narrowed — the exact database matters.</div>

<div v-click class="sc-card mt-1" style="padding: 0.65rem 0.9rem; border-color: rgba(244,193,74,0.5); text-align: center">
<div style="font-size: 1.05rem; color:#fde68a; font-weight:800">NoSQL does not mean “no transactions”.</div>
</div>

<div class="sc-grid-2 mt-2" style="gap: 0.45rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(168,85,247,0.45)">
<div style="font-size: 0.84rem; color:#e9d5ff; font-weight:700">MongoDB</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Multi-document transactions</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(251,146,60,0.45)">
<div style="font-size: 0.84rem; color:#fdba74; font-weight:700">DynamoDB</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Transactional APIs</div>
</div>
</div>

<div v-click class="sc-card mt-2" style="padding: 0.55rem 0.85rem">
<div style="font-size: 0.78rem; color:#d5e0ee; font-weight:600; margin-bottom: 0.35rem">Possible trade-offs</div>
<div class="sc-grid-3" style="gap: 0.35rem">
<div style="font-size: 0.72rem; color:#93a6bd; text-align: center; padding: 0.35rem; border: 1px solid #2a3f5c; border-radius: 10px">Restrictions</div>
<div style="font-size: 0.72rem; color:#93a6bd; text-align: center; padding: 0.35rem; border: 1px solid #2a3f5c; border-radius: 10px">Performance cost</div>
<div style="font-size: 0.72rem; color:#93a6bd; text-align: center; padding: 0.35rem; border: 1px solid #2a3f5c; border-radius: 10px">Workload-specific behavior</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

پیام متعادل اسلاید رو واضح بگو. NoSQL لزوماً یعنی «بدون transaction» نیست. MongoDB تراکنش چندسندی داره و DynamoDB هم APIهای transactional می‌ده. مرز قدیمی SQL و NoSQL باریک‌تر شده و محصول مشخص مهم‌تر از برچسب کلیه.

ولی trade-offها رو یادتون نره: محدودیت‌ها، هزینه‌ی performance، و رفتار وابسته به workload. قبل از اینکه به transaction توی NoSQL تکیه کنید، مستندات همون دیتابیس رو چک کنید، نه فرض‌های کلی دسته‌بندی. انتخاب رو همیشه بذارید روی قابلیت واقعی محصول.

</div>
-->

---
layout: default
class: sc
section: Scaling
---

<div class="sc-kicker">SQL scale</div>

# SQL Scaling

<div class="sc-lead" style="font-size: 0.9rem">Grow the primary first · then replicas · then shards.</div>

<svg viewBox="0 0 920 115" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="30" y="20" width="220" height="75" rx="12" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
<text x="140" y="52" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">4 CPU / 16 GB</text>
<text x="140" y="74" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">vertical start</text>
</g>
<ScArrow :x1="260" :y1="57" :x2="300" :y2="57" color="#94a3b8" :width="2" />
<g v-click class="sc-in" style="--d:.06s">
<rect x="320" y="20" width="220" height="75" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
<text x="430" y="52" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">16 CPU / 128 GB</text>
<text x="430" y="74" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">bigger machine</text>
</g>
<ScArrow :x1="550" :y1="57" :x2="590" :y2="57" color="#94a3b8" :width="2" />
<g v-click class="sc-in" style="--d:.08s">
<rect x="610" y="20" width="280" height="75" rx="12" fill="rgba(125,211,252,0.18)" stroke="#38bdf8" />
<text x="750" y="52" text-anchor="middle" fill="#e0f2fe" style="font-size: 13px" font-weight="800">64 CPU / 512 GB</text>
<text x="750" y="74" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">vertical ceiling approaches</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.45rem">
<div v-click class="sc-card" style="padding: 0.5rem 0.75rem; border-color: rgba(125,211,252,0.4)">
<div style="font-size: 0.82rem; color:#bae6fd; font-weight:700">Read replicas</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Scale read traffic off the primary</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.75rem; border-color: rgba(251,146,60,0.45)">
<div style="font-size: 0.82rem; color:#fdba74; font-weight:700">Sharding when one primary is not enough</div>
<div class="sc-card-sub mt-1" style="font-size: 0.7rem">Operational complexity rises sharply</div>
</div>
</div>

<div v-click class="sc-card bad mt-2" style="padding: 0.4rem 0.85rem; text-align: center">
<div style="font-size: 0.76rem; color:#fecaca; font-weight:700">Sharding makes joins and cross-shard transactions harder.</div>
</div>
<!--
<div dir="rtl" lang="fa">

مسیر رایج مقیاس SQL رو توضیح بده. اول ماشین primary رو بزرگ‌تر کنید. بعد read replica برای خوندن‌ها. و وقتی یه primary کافی نیست برید سراغ sharding. عدد CPU و حافظه فقط حس رشد عمودی رو می‌دن و سقف سخت‌افزار رو یادآوری می‌کنن.

با کلیک آخر هشدار رو بگو. sharding، Join و transaction بین‌شارد رو سخت‌تر می‌کنه و پیچیدگی عملیاتی رو بالا می‌بره. یعنی SQL مقیاس می‌پذیره، ولی پله‌های آخر گرون و سخت‌ان و باید آگاهانه انتخاب بشن.

</div>
-->

---
layout: default
class: sc
section: Scaling
---

<div class="sc-kicker">NoSQL scale</div>

# NoSQL Scaling

<div class="sc-lead" style="font-size: 0.9rem">Designed to scale out with a partition key.</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="30" y="55" width="150" height="70" rx="12" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
<text x="105" y="95" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Application</text>
</g>
<ScArrow :x1="190" :y1="90" :x2="240" :y2="90" color="#94a3b8" :width="2" />
<g v-click class="sc-in" style="--d:.08s">
<rect x="260" y="55" width="160" height="70" rx="12" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" />
<text x="340" y="85" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">Partition key</text>
<text x="340" y="106" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">route the write</text>
</g>
<ScArrow :x1="430" :y1="90" :x2="480" :y2="90" color="#94a3b8" :width="2" />
<g v-click class="sc-in" style="--d:.1s">
<rect x="500" y="18" width="95" height="48" rx="10" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" />
<text x="547" y="47" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="700">Node 1</text>
<rect x="610" y="18" width="95" height="48" rx="10" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" />
<text x="657" y="47" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="700">Node 2</text>
<rect x="720" y="18" width="95" height="48" rx="10" fill="rgba(168,85,247,0.12)" stroke="#c4b5fd" />
<text x="767" y="47" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="700">Node 3</text>
<rect x="830" y="18" width="70" height="48" rx="10" fill="rgba(251,146,60,0.12)" stroke="#fb923c" />
<text x="865" y="47" text-anchor="middle" fill="#fdba74" style="font-size: 12px" font-weight="700">Node 4</text>
<ScArrow :x1="547" :y1="66" :x2="547" :y2="90" color="#94a3b8" :width="1.5" />
<ScArrow :x1="657" :y1="66" :x2="657" :y2="90" color="#94a3b8" :width="1.5" />
<ScArrow :x1="767" :y1="66" :x2="767" :y2="90" color="#94a3b8" :width="1.5" />
<ScArrow :points="[[865,42],[900,42],[900,90],[492,90]]" color="#94a3b8" :width="1.5" />
</g>
</svg>

<div class="sc-grid-2 mt-1" style="gap: 0.4rem">
<div v-click class="sc-card" style="padding: 0.45rem 0.7rem; text-align: center; border-color: rgba(168,85,247,0.4)">
<div style="font-size: 0.78rem; color:#e9d5ff; font-weight:700">Add nodes · redistribute data</div>
</div>
<div v-click class="sc-card" style="padding: 0.45rem 0.7rem; text-align: center; border-color: rgba(251,146,60,0.45)">
<div style="font-size: 0.78rem; color:#fdba74; font-weight:700">High write throughput · large datasets</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سیستم‌های NoSQL توزیع‌شده، مخصوصاً مدل‌های wide-column، اغلب از اول برای مقیاس افقی طراحی شدن. اپ می‌نویسه، partition key مسیر داده رو تعیین می‌کنه، و nodeها بار رو تقسیم می‌کنن.

با اضافه کردن node می‌تونید داده رو دوباره پخش کنید و توان نوشتن و حجم داده رو بالا ببرید. این قدرت وقتی معنا داره که الگوی دسترسی با partition key جور باشه. وگرنه مقیاس افقی به‌تنهایی معجزه نمی‌کنه. طراحی کلید رو جدی بگیرید.

</div>
-->

---
layout: default
class: sc
section: Workloads
---

<div class="sc-kicker">Examples</div>

# Example: Payments vs Chat

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(125,211,252,0.5)">
<div class="sc-chip" style="font-size: 0.58rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Payments → SQL</div>
<div class="sc-list mt-2" style="gap: 0.28rem">
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.74rem">Structured relationships</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.74rem">Correctness first</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.74rem">Transactions</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.74rem">Reports</div>
</div>
</div>
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(168,85,247,0.5)">
<div class="sc-chip" style="font-size: 0.58rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">Chat → Wide-column NoSQL</div>
<div class="sc-list mt-2" style="gap: 0.28rem">
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.74rem">Very high write volume</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.74rem">Repeated access pattern</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.74rem">Append-heavy messages</div>
<div class="item" style="padding: 0.35rem 0.55rem 0.35rem 1.7rem !important; font-size: 0.74rem">Partition by conversation</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

دو تا workload متضاد رو بذارید کنار هم. پرداخت‌ها رابطه‌ی ساخت‌یافته، correctness، transaction و گزارش می‌خوان. اینجا SQL معمولاً منطقیه. چت حجم نوشتن خیلی بالا داره، الگوی دسترسی تکراری، پیام‌های append، و partition بر اساس گفتگو. اینجا wide-column NoSQL اغلب مناسب‌تره.

هدف اسلاید این نیست که بگه یکی بهتره. هدف اینه که شکل داده و الگوی دسترسی، انتخاب دیتابیس رو تعیین می‌کنن. همین دو تا مثال رو توی ذهن نگه دارید برای اسلایدهای تصمیم بعدی.

</div>
-->

---
layout: default
class: sc
section: Myths
---

<div class="sc-kicker">Reality check</div>

# Common Myths

<div class="sc-list mt-1" style="gap: 0.4rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.85rem">
<div style="font-size: 0.78rem; color:#fecaca; font-weight:700">Myth: NoSQL is always faster</div>
<div style="font-size: 0.76rem; color:#a7f3d0; margin-top: 0.25rem">Reality: Performance depends on the access pattern.</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.85rem">
<div style="font-size: 0.78rem; color:#fecaca; font-weight:700">Myth: SQL cannot scale</div>
<div style="font-size: 0.76rem; color:#a7f3d0; margin-top: 0.25rem">Reality: SQL can scale with replicas, caching, indexing, and sharding.</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.85rem">
<div style="font-size: 0.78rem; color:#fecaca; font-weight:700">Myth: SQL and NoSQL are completely separate</div>
<div style="font-size: 0.76rem; color:#a7f3d0; margin-top: 0.25rem">Reality: The categories increasingly overlap.</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سه تا ساده‌سازی رایج رو درست کنید، بدون اینکه یکی رو قهرمان کنید. NoSQL همیشه سریع‌تر نیست. performance به الگوی دسترسی بستگی داره. اینکه SQL نمی‌تونه مقیاس بشه غلطه. با replica، cache، index و اگه لازم شد sharding، مقیاس می‌پذیره.

و مرز دو دسته روزبه‌روز بیشتر روی هم می‌افته. اسلاید رو با لحن متعادل بخون. هدف از بین بردن افسانه‌ست، نه تبلیغ یه اردوگاه. تصمیم هنوز از workload میاد.

</div>
-->

---
layout: default
class: sc
section: Choose
---

<div class="sc-kicker">SQL fit</div>

# When to Choose SQL

<div class="sc-lead" style="font-size: 0.9rem">A strong default for many new applications.</div>

<div class="sc-list mt-1" style="gap: 0.28rem">
<div v-click class="sc-card item" style="padding: 0.42rem 0.7rem 0.42rem 2.1rem !important; font-size: 0.8rem; border-color: rgba(125,211,252,0.35)">Data is structured</div>
<div v-click class="sc-card item" style="padding: 0.42rem 0.7rem 0.42rem 2.1rem !important; font-size: 0.8rem; border-color: rgba(125,211,252,0.35)">Relationships are important</div>
<div v-click class="sc-card item" style="padding: 0.42rem 0.7rem 0.42rem 2.1rem !important; font-size: 0.8rem; border-color: rgba(125,211,252,0.35)">Transactions are required</div>
<div v-click class="sc-card item" style="padding: 0.42rem 0.7rem 0.42rem 2.1rem !important; font-size: 0.8rem; border-color: rgba(125,211,252,0.35)">Queries and reports vary</div>
<div v-click class="sc-card item" style="padding: 0.42rem 0.7rem 0.42rem 2.1rem !important; font-size: 0.8rem; border-color: rgba(125,211,252,0.35)">One primary plus replicas is sufficient</div>
</div>

<div v-click class="sc-card mt-2" style="padding: 0.45rem 0.85rem; border-color: rgba(125,211,252,0.5); text-align: center">
<div style="font-size: 0.82rem; color:#bae6fd; font-weight:700">Relational is often the simplest starting point.</div>
</div>
<!--
<div dir="rtl" lang="fa">

SQL رو وقتی جدی بگیرید که داده ساخت‌یافته‌ست، رابطه‌ها مهم‌ان، transaction لازمه، queryها و گزارش‌ها متنوع‌ان، و یه primary به‌علاوه‌ی replica فعلاً کافیه. برای خیلی از اپ‌های جدید، دیتابیس relational نقطه‌ی شروع ساده‌تر و کم‌ریسک‌تریه.

callout پایانی رو با تأکید بگو. ساده‌ترین شروع اغلب relationalه. بعداً اگه یه بار خاص فوران کرد، می‌تونید بخش‌هایی رو بسپرید به NoSQL. نه اینکه از روز اول همه‌چیز رو پیچیده کنید.

</div>
-->

---
layout: default
class: sc
section: Choose
---

<div class="sc-kicker">NoSQL fit</div>

# When to Choose NoSQL

<div class="sc-lead" style="font-size: 0.9rem">When NoSQL trade-offs match the workload.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem; align-items: start">
<div class="sc-list" style="gap: 0.26rem">
<div v-click class="sc-card item" style="padding: 0.38rem 0.65rem 0.38rem 1.9rem !important; font-size: 0.74rem; border-color: rgba(168,85,247,0.35)">Dataset or write volume is very large</div>
<div v-click class="sc-card item" style="padding: 0.38rem 0.65rem 0.38rem 1.9rem !important; font-size: 0.74rem; border-color: rgba(168,85,247,0.35)">Access patterns are known</div>
<div v-click class="sc-card item" style="padding: 0.38rem 0.65rem 0.38rem 1.9rem !important; font-size: 0.74rem; border-color: rgba(168,85,247,0.35)">Records evolve frequently</div>
<div v-click class="sc-card item" style="padding: 0.38rem 0.65rem 0.38rem 1.9rem !important; font-size: 0.74rem; border-color: rgba(168,85,247,0.35)">Horizontal scale is central</div>
<div v-click class="sc-card item" style="padding: 0.38rem 0.65rem 0.38rem 1.9rem !important; font-size: 0.74rem; border-color: rgba(168,85,247,0.35)">Regional availability matters</div>
</div>
<div v-click class="sc-card" style="padding: 0.65rem 0.8rem; border-color: rgba(251,146,60,0.45)">
<div style="font-size: 0.78rem; color:#fdba74; font-weight:700; margin-bottom: 0.4rem">Examples</div>
<div class="sc-grid-2" style="gap: 0.3rem">
<div style="font-size: 0.7rem; color:#d5e0ee; padding: 0.3rem 0.45rem; border: 1px solid #2a3f5c; border-radius: 8px">Sessions</div>
<div style="font-size: 0.7rem; color:#d5e0ee; padding: 0.3rem 0.45rem; border: 1px solid #2a3f5c; border-radius: 8px">Carts</div>
<div style="font-size: 0.7rem; color:#d5e0ee; padding: 0.3rem 0.45rem; border: 1px solid #2a3f5c; border-radius: 8px">Activity feeds</div>
<div style="font-size: 0.7rem; color:#d5e0ee; padding: 0.3rem 0.45rem; border: 1px solid #2a3f5c; border-radius: 8px">Chat messages</div>
<div style="font-size: 0.7rem; color:#d5e0ee; padding: 0.3rem 0.45rem; border: 1px solid #2a3f5c; border-radius: 8px">Event logs</div>
<div style="font-size: 0.7rem; color:#d5e0ee; padding: 0.3rem 0.45rem; border: 1px solid #2a3f5c; border-radius: 8px">IoT data</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

NoSQL وقتی جذاب می‌شه که حجم داده یا نوشتن خیلی بزرگه، الگوهای دسترسی شناخته‌شده‌ان، رکوردها زیاد عوض می‌شن، مقیاس افقی محور طراحیه، یا availability منطقه‌ای مهمه. مثال‌ها رو مرور کن: session، سبد خرید، activity feed، پیام چت، event log، و داده‌ی IoT.

تأکید کن اینا جاهایی‌ان که trade-offهای NoSQL می‌تونن به درد بخورن. نه اینکه هر سیستم مدرنی باید NoSQL باشه. اگه الگوی دسترسی هنوز معلوم نیست، عجله نکنید و اول نیاز رو روشن کنید.

</div>
-->

---
layout: default
class: sc
section: Polyglot
---

<div class="sc-kicker">Multiple stores</div>

# Polyglot Persistence

<div class="sc-lead" style="font-size: 0.9rem">Real systems often combine databases — at an operational cost.</div>

<table class="sc-table mt-1" style="font-size: 0.78rem">
<thead>
<tr>
<th style="width: 34%">Data</th>
<th style="width: 28%">Database</th>
<th style="width: 38%">Reason</th>
</tr>
</thead>
<tbody>
<tr v-click>
<td>Orders and payments</td>
<td style="color:#bae6fd">PostgreSQL</td>
<td>Transactions</td>
</tr>
<tr v-click>
<td>Sessions and carts</td>
<td style="color:#fdba74">Redis</td>
<td>Fast lookups</td>
</tr>
<tr v-click>
<td>Browsing events</td>
<td style="color:#e9d5ff">Cassandra</td>
<td>High volume</td>
</tr>
</tbody>
</table>

<div v-click class="sc-card mt-2" style="padding: 0.45rem 0.85rem; border-color: rgba(244,193,74,0.45); text-align: center">
<div style="font-size: 0.78rem; color:#fde68a; font-weight:700">Use multiple databases only when the benefit justifies the operational cost.</div>
</div>
<!--
<div dir="rtl" lang="fa">

Polyglot persistence یعنی سیستم واقعی اغلب چند تا دیتابیس رو با هم ترکیب می‌کنه. PostgreSQL برای سفارش و پرداخت، به‌خاطر transaction. Redis برای session و سبد، به‌خاطر lookup سریع. Cassandra برای رویدادهای مرور، به‌خاطر حجم بالا.

هر فناوری اضافه، deploy، monitoring، backup و مسئولیت عملیاتی جدید میاره. callout پایانی رو جدی بگو. فقط وقتی چند دیتابیس بیارید که سودش هزینه‌ی عملیاتی رو توجیه کنه. چندتایی بودن به‌تنهایی خوب نیست. تناسب با نیاز واقعی مهمه.

</div>
-->

---
layout: default
class: sc
section: Framework
---

<div class="sc-kicker">Decision flow</div>

# Decision Framework

<div class="sc-lead" style="font-size: 0.9rem">Analyze the workload — don’t pick a favorite technology.</div>

<div class="sc-list mt-1" style="gap: 0.32rem">
<div v-click class="sc-card item" style="padding: 0.45rem 0.75rem 0.45rem 2.2rem !important; font-size: 0.74rem">
Are relationships and transactions central? → <span style="color:#bae6fd">SQL</span>
</div>
<div v-click class="sc-card item" style="padding: 0.45rem 0.75rem 0.45rem 2.2rem !important; font-size: 0.74rem">
Are access patterns known and simple? → <span style="color:#e9d5ff">NoSQL may fit</span>
</div>
<div v-click class="sc-card item" style="padding: 0.45rem 0.75rem 0.45rem 2.2rem !important; font-size: 0.74rem">
Is horizontal scale the dominant concern? → <span style="color:#fdba74">Consider distributed NoSQL</span>
</div>
<div v-click class="sc-card item" style="padding: 0.45rem 0.75rem 0.45rem 2.2rem !important; font-size: 0.74rem">
Are requirements mixed? → <span style="color:#fde68a">Consider polyglot persistence</span>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

چارچوب تصمیم رو به صورت تحلیل workload ارائه بده، نه ترجیح فناوری. اگه رابطه و transaction محوره، برید سراغ SQL. اگه الگوهای دسترسی ساده و شناخته‌شده‌ان، NoSQL ممکنه بخوره. اگه مقیاس افقی دغدغه‌ی غالبه، NoSQL توزیع‌شده رو بررسی کنید.

اگه نیازها قاطی‌ان، polyglot persistence رو در نظر بگیرید. چهار قدم رو با کلیک باز کن تا شنونده‌ها یه مسیر ذهنی داشته باشن. تأکید کن این نقشه راهنماست، نه قانون خشک بدون استثنا.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Recap</div>

# SQL vs NoSQL Summary

<table class="sc-table mt-1" style="font-size: 0.72rem">
<thead>
<tr>
<th style="width: 18%">Dimension</th>
<th style="width: 41%">SQL</th>
<th style="width: 41%">NoSQL</th>
</tr>
</thead>
<tbody>
<tr v-click>
<td>Schema</td>
<td style="color:#bae6fd">Fixed, enforced on write</td>
<td style="color:#e9d5ff">Flexible, interpreted on read</td>
</tr>
<tr v-click>
<td>Data model</td>
<td style="color:#bae6fd">Normalized</td>
<td style="color:#e9d5ff">Often denormalized</td>
</tr>
<tr v-click>
<td>Queries</td>
<td style="color:#bae6fd">Flexible</td>
<td style="color:#e9d5ff">Access-pattern driven</td>
</tr>
<tr v-click>
<td>Transactions</td>
<td style="color:#bae6fd">Strong ACID</td>
<td style="color:#e9d5ff">Varies by database</td>
</tr>
<tr v-click>
<td>Scaling</td>
<td style="color:#bae6fd">Vertical first</td>
<td style="color:#e9d5ff">Horizontal by design</td>
</tr>
</tbody>
</table>
<!--
<div dir="rtl" lang="fa">

جدول خلاصه رو ردیف‌به‌ردیف مرور کن: schema، مدل داده، queryها، transactionها، و scalability. اینا trade-offهای اصلی‌ان، نه امتیاز قطعی برنده و بازنده. یادآوری کن همیشه محصول‌های مشخص رو مقایسه کن. PostgreSQL با MongoDB، یا Cassandra با یه دیتابیس relational شاردشده. نه برچسب‌های کلی.

شنونده باید بعد از این اسلاید بتونه فرق‌ها رو توی یه جمله برای هر بُعد بگه. از کلی‌گویی «یکی بهتره» دور شو و همیشه برگرد به مقایسه‌ی موردی محصول‌ها.

</div>
-->

---
layout: center
class: sc
section: Takeaway
---

<div class="sc-kicker">Closing</div>

# The right database depends on the shape of the workload.

<div class="sc-grid-2 mt-4" style="gap: 0.45rem; max-width: 820px; margin-inline: auto">
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(125,211,252,0.4)">
<div style="font-size: 0.82rem; color:#bae6fd; font-weight:700">How is the data related?</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(125,211,252,0.4)">
<div style="font-size: 0.82rem; color:#bae6fd; font-weight:700">How will it be queried?</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(168,85,247,0.4)">
<div style="font-size: 0.82rem; color:#e9d5ff; font-weight:700">How much consistency is required?</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(251,146,60,0.45)">
<div style="font-size: 0.82rem; color:#fdba74; font-weight:700">How much must the system scale?</div>
</div>
</div>

<div v-click class="mt-5" style="font-size: 0.95rem; color:#fde68a; font-weight:700; text-align: center">
SQL, NoSQL, or both — choose deliberately.
</div>
<!--
<div dir="rtl" lang="fa">

با جمله‌ی بزرگ پایانی جمع‌بندی کن. دیتابیس درست به شکل workload بستگی داره. چهار تا سؤال رو یکی‌یکی باز کن. داده چطور به هم ربط داره؟ چطور query می‌شه؟ چقدر consistency لازمه؟ سیستم چقدر باید مقیاس بشه؟

SQL و NoSQL ابزارهایی با trade-off متفاوت‌ان، نه دو تا ایدئولوژی مخالف. پیام آخر: SQL، NoSQL، یا هر دو. آگاهانه انتخاب کنید. از شنونده‌ها بخواه قبل از انتخاب فناوری، همین چهار سؤال رو برای سیستم خودشون جواب بدن.

</div>
-->
