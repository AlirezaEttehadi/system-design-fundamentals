---
theme: default
title: Zero-Downtime Schema Migrations
info: |
  Zero-Downtime Schema Migrations: Changing production databases while old and
  new code coexist — System Design Fundamentals, Session 145. A Persian-narrated
  educational video covering shared-database rename traps during rolling deploys,
  versioned migration tools, execution placement, the compatibility rule,
  expand-and-contract (name → full_name), batched backfills, lock queueing and
  timeouts, online schema-change tools, concurrent indexes, constraint validation,
  version-dependent defaults, roll-forward vs down migrations, production-like
  testing, and document-database lazy migration. All slide text is English;
  speaker notes are Persian.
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
  ogTitle: Zero-Downtime Schema Migrations — Compatible Schema Changes
  ogDescription: Expand-and-contract, backfills, locks, and safe cleanup under mixed versions
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 145</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Release Engineering</div>
<h1 style="font-size: 1.4rem; line-height: 1.12">Zero-Downtime<br><span style="color:#f4c14a">Schema Migrations</span></h1>
<div class="mt-4 text-base muted leading-snug" style="max-width:26rem">
Changing production databases while old and new code coexist
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 300" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <text x="230" y="26" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Shared database · mixed app versions</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="20" y="45" width="70" height="42" rx="9" fill="rgba(125,211,252,0.22)" stroke="#7dd3fc" />
    <text x="55" y="71" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">v1</text>
    <rect x="100" y="45" width="70" height="42" rx="9" fill="rgba(125,211,252,0.22)" stroke="#7dd3fc" />
    <text x="135" y="71" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">v1</text>
    <rect x="180" y="45" width="70" height="42" rx="9" fill="rgba(52,211,153,0.22)" stroke="#34d399" />
    <text x="215" y="71" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">v2</text>
    <rect x="260" y="45" width="70" height="42" rx="9" fill="rgba(52,211,153,0.22)" stroke="#34d399" />
    <text x="295" y="71" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">v2</text>
    <rect x="340" y="45" width="100" height="42" rx="9" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" />
    <text x="390" y="71" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="800">rolling…</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="215" :y1="95" :x2="215" :y2="145" color="#f4c14a" :width="2.2" flow />
    <rect x="95" y="150" width="270" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="230" y="180" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Shared Database</text>
    <text x="230" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:12px">users.name  →  users.full_name ?</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="70" y="245" width="320" height="40" rx="10" fill="rgba(248,113,113,0.1)" stroke="#f87171" />
    <text x="230" y="271" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">One-step rename breaks one of the fleets</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی صد و چهل‌وپنجم از ⁨System Design Fundamentals⁩. موضوع امروز ⁨Zero-Downtime Schema Migrations⁩ است: تغییر اسکیمای پروداکشن وقتی نسخه‌ی قدیم و جدید اپلیکیشن هم‌زمان به یک پایگاه‌داده وصل‌اند.

مثال راهنما: تغییر نام ⁨name⁩ به ⁨full_name⁩. در توسعه یک ⁨RENAME⁩ کافی است؛ در ⁨rolling deployment⁩ بعضی سرورها ⁨v1⁩اند و بعضی ⁨v2⁩. یک تغییر یک‌مرحله‌ای یکی از دو نسخه را می‌شکند. در دوازده تا پانزده دقیقه‌ی آینده قانون سازگاری، ⁨expand and contract⁩، ⁨backfill⁩ دسته‌ای، قفل‌ها، و پاک‌سازی دیرهنگام را می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">The Overlap Window</div>

# The Real Problem Is Version Overlap

<div class="sc-lead">Both fleets share one schema — renaming first or deploying first still breaks someone.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="20" width="400" height="115" rx="14" fill="rgba(248,113,113,0.08)" stroke="#f87171" />
    <text x="230" y="52" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Path A · Rename schema first</text>
    <text x="230" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:13px">DB has full_name only</text>
    <text x="230" y="110" text-anchor="middle" fill="#f87171" style="font-size:13px" font-weight="700">Old servers still query name → fail</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="490" y="20" width="400" height="115" rx="14" fill="rgba(248,113,113,0.08)" stroke="#f87171" />
    <text x="690" y="52" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Path B · Deploy new code first</text>
    <text x="690" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:13px">DB still has name only</text>
    <text x="690" y="110" text-anchor="middle" fill="#f87171" style="font-size:13px" font-weight="700">New servers expect full_name → fail</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="160" y="160" width="600" height="85" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="195" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Challenge is not SQL syntax — it is compatibility during coexistence</text>
    <text x="460" y="225" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Old + new app versions · one shared database · gradual rollout</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

چالش واقعی سینتکس ⁨SQL⁩ نیست؛ هم‌پوشانی نسخه‌هاست. اگر اول اسکیما فقط ⁨full_name⁩ شود، ⁨v1⁩ که هنوز ⁨name⁩ می‌خواند می‌شکند. اگر اول کد جدید بیاید و پایگاه‌داده هنوز فقط ⁨name⁩ داشته باشد، ⁨v2⁩ می‌شکند.

پس در ⁨rollout⁩ تدریجی لحظه‌ی امنی برای ⁨rename⁩ یک‌مرحله‌ای نیست. باید اسکیما در تمام هم‌زیستی—و حتی بعد از ⁨rollback⁩ اپلیکیشن—با هر دو نسخه سازگار بماند.

</div>
-->

---
layout: default
class: sc
section: Migrations
---

<div class="sc-kicker">Definition</div>

# What a Schema Migration Does

<div class="sc-lead">Versioned scripts, committed with app code, recorded in a migration-history table.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="260" height="160" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="170" y="75" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Repo · migrations/</text>
    <text x="170" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px" class="sc-mono">V042__add_full_name.sql</text>
    <text x="170" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px" class="sc-mono">V043__backfill.sql</text>
    <text x="170" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:12px" class="sc-mono">V044__drop_name.sql</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="320" :y1="120" :x2="390" :y2="120" color="#f4c14a" :width="2.2" flow />
    <rect x="400" y="55" width="200" height="130" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="500" y="100" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Apply missing</text>
    <text x="500" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:12px">in version order</text>
    <text x="500" y="158" text-anchor="middle" fill="#93a6bd" style="font-size:12px">dev → staging → prod</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="620" :y1="120" :x2="680" :y2="120" color="#f4c14a" :width="2.2" flow />
    <rect x="690" y="55" width="200" height="130" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="790" y="95" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">schema_history</text>
    <text x="790" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">042 · applied</text>
    <text x="790" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:11px" class="sc-mono">043 · applied</text>
    <text x="790" y="175" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" class="sc-mono">044 · pending</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مهاجرت اسکیما یعنی اسکریپت نسخه‌دار که معمولاً کنار کد در مخزن commit می‌شود. ابزار، مهاجرت‌های اعمال‌نشده را به ترتیب اجرا می‌کند و در جدولی مثل ⁨schema_history⁩ ثبت می‌کند.

فایده: تاریخچه‌ی منظم و مسیر یکسان در ⁨dev⁩، ⁨staging⁩ و ⁨production⁩. این تکرارپذیری می‌آورد، ولی هنوز نمی‌گوید آن ⁨SQL⁩ در پنجره‌ی نسخه‌های مخلوط امن است یا نه.

</div>
-->

---
layout: default
class: sc
section: Tools
---

<div class="sc-kicker">Tooling Reality</div>

# Migration Tools Track Changes—They Don’t Make Them Safe

<div class="sc-lead">Bookkeeping and ordered execution ≠ compatibility design for mixed versions.</div>

<div class="sc-grid-2 mt-2" style="gap:0.75rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.85rem 1rem">
    <div class="sc-chip teal" style="font-size:0.72rem">Representative tools</div>
    <div class="mt-3" style="font-size:0.88rem; line-height:1.55; color:#eaf0f8">
      <div><b style="color:#c7d2fe">Flyway</b> · <b style="color:#c7d2fe">Liquibase</b></div>
      <div class="mt-1"><b style="color:#99f6e4">Alembic</b> · Django / Rails migrations</div>
      <div class="mt-1"><b style="color:#a7f3d0">goose</b> · <b style="color:#a7f3d0">golang-migrate</b></div>
      <div class="mt-1"><b style="color:#fde68a">Prisma Migrate</b> · <b style="color:#fde68a">Drizzle</b></div>
    </div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.14s; padding:0.85rem 1rem">
    <div class="sc-chip bad" style="font-size:0.72rem">Important limit</div>
    <div class="sc-card-title mt-3" style="font-size:1.05rem; color:#fecaca">Execution ≠ safety</div>
    <div class="sc-card-sub mt-2" style="font-size:0.9rem; line-height:1.4">
      Tools apply and record SQL. They do not make a dangerous rename safe during a gradual rollout by themselves.
    </div>
  </div>
</div>

<div v-click class="sc-chip gold mt-3 sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.82rem">
  Safe rollout is an engineering sequence — not a product feature of the migration runner
</div>

<!--
<div dir="rtl" lang="fa">

ابزارهای نماینده: ⁨Flyway⁩ و ⁨Liquibase⁩؛ ⁨Alembic⁩؛ مهاجرت ⁨Django⁩ و ⁨Rails⁩؛ در ⁨Go⁩ مثل ⁨goose⁩ یا ⁨golang-migrate⁩؛ و ⁨Prisma Migrate⁩ یا ⁨Drizzle⁩. هدف مقایسه‌ی محصول نیست.

ابزار اجرا و ثبت را نظم می‌دهد؛ خودش ⁨rename⁩ خطرناک را در ⁨rollout⁩ تدریجی بی‌خطر نمی‌کند. ایمنی از طراحی توالی سازگار می‌آید—⁨expand and contract⁩، قفل کوتاه، ⁨backfill⁩ دسته‌ای.

</div>
-->

---
layout: default
class: sc
section: Execution
---

<div class="sc-kicker">When Migrations Run</div>

# Where Should Migrations Run?

<div class="sc-lead">Startup, one pipeline job, or a separately released schema change — each has trade-offs.</div>

<table class="sc-table mt-2 sc-in" style="--d:.06s; font-size:0.78rem">
  <thead>
    <tr>
      <th>Approach</th>
      <th>What happens</th>
      <th>Watch-outs</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.1s">
      <td style="color:#bae6fd; font-weight:700">App startup</td>
      <td>Each process may try to migrate</td>
      <td>Concurrent attempts · locks · slow boot</td>
    </tr>
    <tr class="sc-in" style="--d:.16s">
      <td style="color:#a7f3d0; font-weight:700">Pipeline job</td>
      <td>One migration step before/with deploy</td>
      <td>Common for larger systems</td>
    </tr>
    <tr class="sc-in" style="--d:.22s">
      <td style="color:#fde68a; font-weight:700">Separate release</td>
      <td>Schema ships ahead of app code</td>
      <td>Needs explicit compatibility planning</td>
    </tr>
  </tbody>
</table>

<div v-click class="sc-chip gold mt-3 sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.8rem">
  Prefer a single controlled runner — many startups racing for the same lock is fragile
</div>

<!--
<div dir="rtl" lang="fa">

مهاجرت کجا اجرا شود؟ هنگام استارت اپ: ساده است، ولی چند نمونه ممکن است هم‌زمان برای قفل رقابت کنند و استارت کند شود. جاب جدا در خط لوله: در سیستم‌های بزرگ رایج‌تر و کنترل‌پذیرتر است. انتشار جدای اسکیما: اسکیما جلوتر می‌رود، به شرط سازگاری با کد قدیم.

یک اجراکننده‌ی کنترل‌شده معمولاً از چند استارت همزمان امن‌تر است.

</div>
-->

---
layout: default
class: sc
section: Rule
---

<div class="sc-kicker">Governing Rule</div>

# The Compatibility Rule

<div class="sc-lead">Every schema state must work with every application version still running — including after app rollback.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="35" width="200" height="90" rx="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="140" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800">Old app · v1</text>
    <text x="140" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Still online</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="360" y="35" width="200" height="90" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="460" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">New app · v2</text>
    <text x="460" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Rolling in</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="680" y="35" width="200" height="90" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="780" y="75" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Shared schema</text>
    <text x="780" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">One DB</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="250" :y1="80" :x2="350" :y2="80" color="#3a4d68" :width="2" noHead />
    <ScArrow :x1="570" :y1="80" :x2="670" :y2="80" color="#3a4d68" :width="2" />
    <ScArrow :x1="140" :y1="135" :x2="780" :y2="175" color="#7dd3fc" :width="1.8" dashed />
    <ScArrow :x1="460" :y1="135" :x2="780" :y2="175" color="#34d399" :width="1.8" dashed />
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="120" y="185" width="680" height="60" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="460" y="222" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">App rollback ≠ automatic schema rollback — keep old code working on the new schema</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

قانون حاکم: هر وضعیت اسکیما باید با همه‌ی نسخه‌های اپلیکیشنِ هنوز در حال اجرا سازگار باشد—از جمله ⁨v1⁩ بعد از ⁨rollback⁩.

اگر اسکیما جلو برود و کد را برگردانید، اسکیما معمولاً خودکار برنمی‌گردد؛ به‌خصوص اگر داده نوشته شده یا ستونی حذف شده باشد. پس اسکیمای جدید باید تا وقتی ⁨rollback⁩ محتمل است با ⁨v1⁩ کار کند. همین دلیل است که پاک‌سازی مخرب را عمداً دیر می‌گذاریم. حالا ببینیم کدام تغییرها معمولاً سازگارند.

</div>
-->

---
layout: default
class: sc
section: Compatibility
---

<div class="sc-kicker">Change Classification</div>

# Compatible vs. Breaking Schema Changes

<div class="sc-lead">Usually safe · often logically OK but operationally risky · commonly breaking — with engine caveats.</div>

<table class="sc-table mt-1 sc-in" style="--d:.06s; font-size:0.72rem">
  <thead>
    <tr>
      <th>Usually compatible</th>
      <th>Qualified / risky</th>
      <th>Often breaking</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td style="color:#a7f3d0">Add table</td>
      <td style="color:#fde68a">Add index <span style="color:#93a6bd">(locks / load)</span></td>
      <td style="color:#fecaca">Drop / rename column or table</td>
    </tr>
    <tr>
      <td style="color:#a7f3d0">Add nullable column</td>
      <td style="color:#fde68a">Type widening <span style="color:#93a6bd">(check values)</span></td>
      <td style="color:#fecaca">Narrow / incompatible type change</td>
    </tr>
    <tr>
      <td style="color:#93a6bd">—</td>
      <td style="color:#fde68a">Defaults / rewrite behavior</td>
      <td style="color:#fecaca">NOT NULL with no default</td>
    </tr>
  </tbody>
</table>

<div v-click class="sc-chip gold mt-3 sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.78rem">
  Type widening is often safer than narrowing — still inspect existing rows and conversion rules for your engine
</div>

<!--
<div dir="rtl" lang="fa">

تقسیم تقریبی—با قید تفاوت موتور و نسخه: افزودن جدول یا ستون ⁨nullable⁩ معمولاً سازگار است. افزودن ایندکس منطقاً اغلب سازگار است، ولی ممکن است قفل یا بار بسازد. حذف/تغییرنام، نوع ناسازگار، یا ⁨NOT NULL⁩ بدون پیش‌فرض معمولاً شکننده است.

گسترده‌کردن نوع اغلب امن‌تر از باریک‌کردن است؛ باز هم مقادیر موجود را بررسی کنید. برای تغییر شکننده سراغ ⁨expand and contract⁩ می‌رویم.

</div>
-->

---
layout: default
class: sc
section: Pattern
---

<div class="sc-kicker">Parallel Change</div>

# Expand and Contract: The Core Pattern

<div class="sc-lead">Add new structure while keeping the old · remove the old only after every dependency is gone.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="380" height="150" rx="16" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="2" />
    <text x="230" y="85" text-anchor="middle" fill="#c7d2fe" style="font-size:18px" font-weight="800">Expand</text>
    <text x="230" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Add full_name · keep name</text>
    <text x="230" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Dual-write · backfill · dual-read support</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="500" y="40" width="380" height="150" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
    <text x="690" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:18px" font-weight="800">Contract</text>
    <text x="690" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Stop old reads/writes</text>
    <text x="690" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Drop name only when unused</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="180" y="210" width="560" height="42" rx="10" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="237" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">One breaking rename → several compatible steps</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨expand and contract⁩ یا ⁨parallel change⁩: تغییر شکننده را به گام‌های سازگار بشکنید. در ⁨Expand⁩ ساختار جدید را اضافه و قدیم را نگه می‌دارید؛ داده را پر و هر دو را می‌نویسید. در ⁨Contract⁩ فقط وقتی وابستگی زنده نمانده قدیم را حذف می‌کنید.

ممکن است چند روز یا هفته و چند استقرار طول بکشد، ولی سرویس آنلاین می‌ماند. حالا توالی ⁨name⁩ به ⁨full_name⁩.

</div>
-->

---
layout: default
class: sc
section: Rename
---

<div class="sc-kicker">Rename · Steps 1–2</div>

# Rename Sequence, Part 1: Add and Dual-Write

<div class="sc-lead">Add nullable `full_name` · deploy code that writes both columns but still reads `name`.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g v-click class="sc-in" style="--d:.04s">
    <rect x="30" y="30" width="420" height="100" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="240" y="65" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">1 · Schema expand</text>
    <text x="240" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:13px" class="sc-mono">ADD COLUMN full_name NULL</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <rect x="470" y="30" width="420" height="100" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="680" y="65" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">2 · Dual-write deploy</text>
    <text x="680" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Write name + full_name · read name</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <rect x="120" y="160" width="680" height="85" rx="14" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="460" y="195" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Old code ignores the new nullable column · no assumption that backfill is done</text>
    <text x="460" y="222" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Reading the established column keeps mixed versions safe</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

گام یک: ⁨full_name⁩ را ⁨nullable⁩ اضافه کنید؛ کد قدیم معمولاً نادیده‌اش می‌گیرد. گام دو: کدی مستقر کنید که هم ⁨name⁩ و هم ⁨full_name⁩ را بنویسد، ولی هنوز از ⁨name⁩ بخواند.

هنوز از ⁨name⁩ می‌خوانیم چون ⁨backfill⁩ کامل نیست. نوشتن دوتایی سطرهای جدید را هم‌تراز نگه می‌دارد. قدم بعد پر کردن گذشته است.

</div>
-->

---
layout: default
class: sc
section: Rename
---

<div class="sc-kicker">Rename · Step 3</div>

# Rename Sequence, Part 2: Backfill

<div class="sc-lead">Copy existing `name` values into `full_name` while dual-writes keep new rows current.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="60" y="30" width="800" height="55" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="64" text-anchor="middle" fill="#93a6bd" style="font-size:13px" class="sc-mono">UPDATE users SET full_name = name WHERE full_name IS NULL …</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="60" y="110" width="240" height="70" rx="12" fill="rgba(52,211,153,0.16)" stroke="#34d399" />
    <text x="180" y="140" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Rows done</text>
    <text x="180" y="162" text-anchor="middle" fill="#93a6bd" style="font-size:11px">full_name set</text>
    <rect x="320" y="110" width="240" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="440" y="140" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Rows remaining</text>
    <text x="440" y="162" text-anchor="middle" fill="#93a6bd" style="font-size:11px">still NULL</text>
    <rect x="580" y="110" width="280" height="70" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="720" y="140" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Live dual-writes</text>
    <text x="720" y="162" text-anchor="middle" fill="#93a6bd" style="font-size:11px">new rows stay in sync</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="150" y="205" width="620" height="45" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="460" y="233" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Backfill repairs history · dual-write protects the present</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨backfill⁩ سطرهای قدیمی را می‌رساند: ⁨name⁩ را در ⁨full_name⁩ کپی می‌کند، در حالی که نوشتن دوتایی سطرهای جدید را هم‌زمان نگه می‌دارد.

بدون دوتایی‌نویسی، درج‌های حین پر کردن ناسازگار می‌شوند؛ بدون ⁨backfill⁩، تاریخچه ناقص می‌ماند و سوییچ خواندن خطرناک است. روی جدول خیلی بزرگ یک ⁨UPDATE⁩ غول‌آسا خطرناک است—بعداً می‌گوییم چرا دسته‌ای.

</div>
-->

---
layout: default
class: sc
section: Rename
---

<div class="sc-kicker">Rename · Steps 4–6</div>

# Rename Sequence, Part 3: Switch Reads and Retire Old Writes

<div class="sc-lead">Read the new column · stop old writes · verify · then drop — only after dependencies are gone.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g v-click class="sc-in" style="--d:.03s">
    <rect x="20" y="25" width="280" height="95" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="160" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">4 · Switch reads</text>
    <text x="160" y="88" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Read full_name · write both</text>
  </g>
  <g v-click class="sc-in" style="--d:.03s">
    <rect x="320" y="25" width="280" height="95" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="460" y="60" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">5 · Stop old writes</text>
    <text x="460" y="88" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Write full_name only</text>
  </g>
  <g v-click class="sc-in" style="--d:.03s">
    <rect x="620" y="25" width="280" height="95" rx="12" fill="rgba(248,113,113,0.1)" stroke="#f87171" />
    <text x="760" y="60" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">6 · Contract</text>
    <text x="760" y="88" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Drop name after verify</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <rect x="100" y="145" width="720" height="105" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="185" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Before drop: check logs and query metrics</text>
    <text x="460" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Include rare background jobs and infrequent reports that still touch name</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

گام چهار: بعد از ⁨backfill⁩، از ⁨full_name⁩ بخوانید و هنوز هر دو را بنویسید—برای ⁨rollback⁩ احتمالی. گام پنج: وقتی همه از ستون جدید می‌خوانند، نوشتن روی ⁨name⁩ را متوقف کنید. گام شش: بعد از تأیید نبودن وابستگی زنده، ⁨name⁩ را حذف کنید.

قبل از حذف مخرب، لاگ و متریک کوئری را چک کنید. مسیر اصلی کافی نیست؛ جاب پس‌زمینه، گزارش هفتگی، یا اسکریپت نادر ممکن است هنوز ⁨name⁩ را لمس کند. ازقلم‌انداختن‌شان ⁨contract⁩ را به قطعی تبدیل می‌کند.

</div>
-->

---
layout: default
class: sc
section: Timeline
---

<div class="sc-kicker">Operational Reality</div>

# A Safe Migration Takes Multiple Deployments

<div class="sc-lead">A five-minute local rename becomes a staged production sequence across days or weeks.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <line x1="60" y1="80" x2="860" y2="80" stroke="#2a3f5c" stroke-width="3" />
  </g>
  <g class="sc-in" style="--d:.08s">
    <circle cx="90" cy="80" r="10" fill="#a5b4fc" />
    <text x="90" y="40" text-anchor="middle" fill="#c7d2fe" style="font-size:11px" font-weight="700">Expand</text>
    <text x="90" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:10px">Day 1</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <circle cx="230" cy="80" r="10" fill="#7dd3fc" />
    <text x="230" y="40" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="700">Dual-write</text>
    <text x="230" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:10px">Deploy</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <circle cx="370" cy="80" r="10" fill="#f4c14a" />
    <text x="370" y="40" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">Backfill</text>
    <text x="370" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:10px">Hours+</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <circle cx="510" cy="80" r="10" fill="#5eead4" />
    <text x="510" y="40" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Switch reads</text>
    <text x="510" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:10px">Deploy</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <circle cx="650" cy="80" r="10" fill="#34d399" />
    <text x="650" y="40" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">Stop old writes</text>
    <text x="650" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:10px">Deploy</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <circle cx="800" cy="80" r="10" fill="#f87171" />
    <text x="800" y="40" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">Contract</text>
    <text x="800" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:10px">Later</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="140" y="160" width="640" height="75" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="460" y="195" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Availability preserved at every checkpoint</text>
    <text x="460" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Same idea applies to type changes and required fields</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در توسعه ⁨rename⁩ ممکن است پنج دقیقه باشد؛ در پروداکشن عمداً چند استقرار در چند روز می‌شود: ⁨expand⁩، دوتایی‌نویسی، ⁨backfill⁩، سوییچ خواندن، توقف نوشتن قدیم، ⁨contract⁩.

این کندی مکانیزم ایمنی است؛ در هر ایست سرویس در دسترس می‌ماند. همین ایده برای تغییر نوع و فیلد اجباری هم صدق می‌کند.

</div>
-->

---
layout: default
class: sc
section: Backfill
---

<div class="sc-kicker">Large Tables</div>

# Large Backfills: Why One Giant UPDATE Is Risky

<div class="sc-lead">Huge single transactions create long locks, heavy logs, delayed cleanup, and replica lag.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="30" width="400" height="180" rx="14" fill="rgba(248,113,113,0.08)" stroke="#f87171" />
    <text x="240" y="65" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">One giant UPDATE</text>
    <text x="240" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Long row locks</text>
    <text x="240" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Huge WAL / redo volume</text>
    <text x="240" y="156" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Delayed old-version cleanup</text>
    <text x="240" y="184" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Replica lag spikes</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="480" y="30" width="400" height="180" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="680" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Small committed batches</text>
    <text x="680" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Bounded lock duration</text>
    <text x="680" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Steady, controllable load</text>
    <text x="680" y="156" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Progress you can pause</text>
    <text x="680" y="184" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Room to watch replicas</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

روی جدول صدها میلیون سطری، یک ⁨UPDATE⁩ عظیم فقط کند نیست: قفل طولانی، حجم زیاد ⁨WAL⁩ یا لاگ، تأخیر پاک‌سازی نسخه‌های قدیمی سطر، و جهش ⁨replica lag⁩.

دسته‌های کوچکِ commit‌شده مدت قفل را محدود می‌کنند، بار را کنترل‌پذیر نگه می‌دارند، و اجازه توقف و ازسرگیری می‌دهند. اندازه‌ی جدول هزینه‌ی همان ⁨SQL⁩ ساده را عوض می‌کند.

</div>
-->

---
layout: default
class: sc
section: Backfill
---

<div class="sc-kicker">Resumable Work</div>

# Batched Backfills That Can Resume Safely

<div class="sc-lead">Bounded update · commit · pause · checkpoint · continue — ideally idempotent.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="20" y="50" width="130" height="70" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="85" y="80" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">Select batch</text>
    <text x="85" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:10px">e.g. 2–5k rows</text>
  </g>
  <g v-click class="sc-in" style="--d:.03s">
    <ScArrow :x1="160" :y1="85" :x2="190" :y2="85" color="#93a6bd" :width="1.8" />
    <rect x="195" y="50" width="120" height="70" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="255" y="90" text-anchor="middle" fill="#c7d2fe" style="font-size:11px" font-weight="800">UPDATE</text>
  </g>
  <g v-click class="sc-in" style="--d:.03s">
    <ScArrow :x1="325" :y1="85" :x2="355" :y2="85" color="#93a6bd" :width="1.8" />
    <rect x="360" y="50" width="120" height="70" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="420" y="90" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="800">COMMIT</text>
  </g>
  <g v-click class="sc-in" style="--d:.03s">
    <ScArrow :x1="490" :y1="85" :x2="520" :y2="85" color="#93a6bd" :width="1.8" />
    <rect x="525" y="50" width="120" height="70" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="585" y="80" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="800">Pause</text>
    <text x="585" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:10px">watch lag</text>
  </g>
  <g v-click class="sc-in" style="--d:.03s">
    <ScArrow :x1="655" :y1="85" :x2="685" :y2="85" color="#93a6bd" :width="1.8" />
    <rect x="690" y="50" width="210" height="70" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="795" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="800">Checkpoint</text>
    <text x="795" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:10px">then continue</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <rect x="140" y="160" width="640" height="80" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="195" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700" class="sc-mono">WHERE full_name IS NULL</text>
    <text x="460" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Idempotent retries · hundreds of millions of rows may take hours while the app stays up</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

حلقه: چند هزار سطر را انتخاب کنید، به‌روز کنید، ⁨COMMIT⁩، مکث، ذخیره‌ی پیشرفت، ادامه. شرط ⁨WHERE full_name IS NULL⁩ کار را ⁨idempotent⁩ می‌کند تا تلاش دوباره امن باشد.

⁨replica lag⁩ را ببینید و در صورت نیاز توقف کنید. صدها میلیون سطر ممکن است ساعت‌ها طول بکشد، ولی اپ می‌تواند آنلاین بماند. بعد: قفل‌ها.

</div>
-->

---
layout: default
class: sc
section: Locks
---

<div class="sc-kicker">Lock Queuing</div>

# Locks: The Wait Can Be the Outage

<div class="sc-lead">Milliseconds of DDL after the lock is held can still queue application traffic for minutes.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="40" y="30" width="260" height="90" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="170" y="65" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Long analytics query</text>
    <text x="170" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Holds a lock</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <ScArrow :x1="320" :y1="75" :x2="380" :y2="75" color="#f87171" :width="2" />
    <rect x="390" y="30" width="240" height="90" rx="12" fill="rgba(248,113,113,0.12)" stroke="#f87171" />
    <text x="510" y="65" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Migration waits</text>
    <text x="510" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Needs exclusive lock</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <ScArrow :x1="650" :y1="75" :x2="700" :y2="75" color="#f87171" :width="2" />
    <rect x="710" y="30" width="180" height="90" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="800" y="65" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">App queries</text>
    <text x="800" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Queue behind it</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="120" y="150" width="680" height="95" rx="14" fill="rgba(248,113,113,0.08)" stroke="#f87171" />
    <text x="460" y="190" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Outage risk is lock acquisition, not only DDL duration</text>
    <text x="460" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:12px">A change that takes milliseconds once locked can still stall traffic for minutes</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سناریوی درس را تصور کنید: یک کوئری تحلیلی طولانی قفلی نگه داشته. مهاجرت برای گرفتن قفل قوی‌تر—مثلاً انحصاری—پشت آن صف می‌کشد. بعد کوئری‌های جدید اپ پشت همان مهاجرت صف می‌بندند.

نتیجه: خود ⁨DDL⁩ بعد از گرفتن قفل شاید فقط چند میلی‌ثانیه طول بکشد، ولی پنجره‌ی انتظار می‌تواند دقیقه‌ها ترافیک را متوقف کند. ریسک را فقط با مدت اجرای تغییر نسنجید؛ زمانِ به‌دست آوردن قفل می‌تواند همان قطعی باشد.

</div>
-->

---
layout: default
class: sc
section: Online DDL
---

<div class="sc-kicker">Mitigations</div>

# Bound Lock Waits and Use Online Schema-Change Tools

<div class="sc-lead">Fail fast and retry later · or copy in the background and swap with a brief final lock.</div>

<div class="sc-grid-2 mt-2" style="gap:0.75rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.85rem 1rem">
    <div class="sc-chip gold" style="font-size:0.72rem">Lock timeout</div>
    <div class="sc-card-title mt-2" style="font-size:1rem">Short wait · clean fail</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem; line-height:1.4">
      Migration aborts instead of blocking app queries indefinitely, then retries when the lock is free.
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.85rem 1rem">
    <div class="sc-chip teal" style="font-size:0.72rem">Online tools</div>
    <div class="sc-card-title mt-2" style="font-size:1rem">gh-ost · pt-online-schema-change</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem; line-height:1.4">
      Especially useful for some large-table changes in MySQL: background copy, then a brief final swap lock.
    </div>
  </div>
</div>

<div v-click class="sc-chip good mt-3 sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.8rem">
  Prefer a failed retryable migration over an unpredictable multi-minute request pile-up
</div>

<!--
<div dir="rtl" lang="fa">

زمان‌انتظار قفل را کوتاه بگذارید تا مهاجرت سریع شکست بخورد و بعداً retry شود، نه اینکه درخواست‌ها نامحدود پشتش بمانند.

برای بعضی جدول‌های خیلی بزرگ—به‌خصوص در ⁨MySQL⁩—⁨gh-ost⁩ و ⁨pt-online-schema-change⁩ در پس‌زمینه کپی می‌کنند و با قفل کوتاه نهایی جابه‌جا می‌شوند. رفتار دقیق نسخه‌وابسته است؛ ایده‌شان کوتاه کردن قفل روی جدول اصلی است.

</div>
-->

---
layout: default
class: sc
section: Indexes
---

<div class="sc-kicker">Index Builds</div>

# Index Creation Has Its Own Trade-Offs

<div class="sc-lead">Blocking builds vs concurrent builds — speed, locks, resources, and failure cleanup differ.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="25" width="420" height="150" rx="14" fill="rgba(248,113,113,0.08)" stroke="#f87171" />
    <text x="240" y="60" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">PostgreSQL CREATE INDEX</text>
    <text x="240" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">May block writes while building</text>
    <text x="240" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Often faster wall-clock</text>
    <text x="240" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Simpler operationally</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="470" y="25" width="420" height="150" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="680" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">CREATE INDEX CONCURRENTLY</text>
    <text x="680" y="88" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Avoids blocking writes</text>
    <text x="680" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Longer · uses disk / CPU / I/O</text>
    <text x="680" y="142" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Not in a transaction · failed → invalid index</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="100" y="195" width="720" height="55" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="228" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Analogues: MySQL InnoDB online index builds · SQL Server WITH (ONLINE = ON)</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در ⁨PostgreSQL⁩، ⁨CREATE INDEX⁩ ممکن است نوشتن را مسدود کند. ⁨CREATE INDEX CONCURRENTLY⁩ نوشتن را باز می‌گذارد، ولی طولانی‌تر است، منابع می‌خورد، داخل تراکنش معمولی نیست، و شکست می‌تواند ایندکس نامعتبر بگذارد که باید حذف شود.

گزینه‌های مشابه درس: ساخت آنلاین ایندکس در ⁨MySQL InnoDB⁩ و ⁨WITH (ONLINE = ON)⁩ در ⁨SQL Server⁩—رفتارها یکسان نیستند.

</div>
-->

---
layout: default
class: sc
section: Constraints
---

<div class="sc-kicker">Validation · Defaults</div>

# Constraints and Defaults Need Version Awareness

<div class="sc-lead">Validate in stages · constant defaults may rewrite a whole table—or not—depending on version.</div>

<div class="sc-grid-2 mt-2" style="gap:0.75rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.8rem 1rem">
    <div class="sc-chip teal" style="font-size:0.7rem">PostgreSQL constraints</div>
    <div class="mt-2" style="font-size:0.82rem; line-height:1.45; color:#eaf0f8">
      <div><b style="color:#c7d2fe">1.</b> Add FK/CHECK as <span class="sc-mono" style="color:#fde68a">NOT VALID</span></div>
      <div class="mt-1"><b style="color:#c7d2fe">2.</b> Enforce on new / updated rows</div>
      <div class="mt-1"><b style="color:#c7d2fe">3.</b> Later <span class="sc-mono" style="color:#a7f3d0">VALIDATE</span> old rows · lighter lock</div>
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.8rem 1rem">
    <div class="sc-chip gold" style="font-size:0.7rem">Constant defaults</div>
    <div class="mt-2" style="font-size:0.82rem; line-height:1.45; color:#eaf0f8">
      <div><b style="color:#a7f3d0">PG 11+</b>: add column + constant default without full rewrite</div>
      <div class="mt-2"><b style="color:#fecaca">Older PG</b>: often rewrote every row</div>
      <div class="mt-2" style="color:#93a6bd">Always check engine + version behavior</div>
    </div>
  </div>
</div>

<div v-click class="sc-chip gold mt-3 sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.78rem">
  Adding constraints can scan existing rows and hold locks — stage validation when your engine supports it
</div>

<!--
<div dir="rtl" lang="fa">

افزودن قید ممکن است سطرهای موجود را اسکن و قفل کند. در ⁨PostgreSQL⁩ می‌توان ⁨FK/CHECK⁩ را با ⁨NOT VALID⁩ افزود تا روی سطر جدید/به‌روزشده اعمال شود؛ بعد ⁨VALIDATE⁩ داده‌ی قدیم را با قفل سبک‌تر چک می‌کند.

از ⁨PostgreSQL 11⁩ به بعد، ستون با پیش‌فرض ثابت لزوماً کل جدول را بازنویسی نمی‌کند؛ نسخه‌های قدیمی‌تر اغلب بازنویسی می‌کردند. همیشه موتور و نسخه را چک کنید.

</div>
-->

---
layout: default
class: sc
section: Down Migrations
---

<div class="sc-kicker">Reversibility Myth</div>

# Down Migrations May Lose Data

<div class="sc-lead">Recreating a column restores shape, not deleted values — reversing can discard newer writes.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="35" width="400" height="120" rx="14" fill="rgba(248,113,113,0.08)" stroke="#f87171" />
    <text x="240" y="75" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Down migration</text>
    <text x="240" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Recreates column shape</text>
    <text x="240" y="140" text-anchor="middle" fill="#f87171" style="font-size:12px" font-weight="700">Does not restore deleted data</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="480" y="35" width="400" height="120" rx="14" fill="rgba(248,113,113,0.08)" stroke="#f87171" />
    <text x="680" y="75" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Reverse new column</text>
    <text x="680" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Writes accumulated in full_name</text>
    <text x="680" y="140" text-anchor="middle" fill="#f87171" style="font-size:12px" font-weight="700">Can disappear if schema rolls back</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="160" y="180" width="600" height="60" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="460" y="216" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Teams often fix forward with a new migration</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مهاجرت رو به پایین ممکن است شکل ستون را دوباره بسازد، ولی داده‌ی حذف‌شده برنمی‌گردد. اگر ستون جدید مدتی نوشته شده و اسکیما را برعکس کنید، آن نوشته‌ها می‌توانند از بین بروند. برگشت‌پذیری ساختاری با برگشت‌پذیری داده‌ای یکی نیست.

به همین دلیل خیلی از تیم‌ها با یک مهاجرت جدید جلو می‌روند—⁨roll forward⁩. ⁨expand and contract⁩ هم کمک می‌کند بدون برگرداندن فوری اسکیما، اپ را ⁨rollback⁩ کنید و پاک‌سازی مخرب را عقب بیندازید.

</div>
-->

---
layout: default
class: sc
section: Rollback
---

<div class="sc-kicker">App vs Schema</div>

# Rollback the Application, Not Necessarily the Schema

<div class="sc-lead">Compatible expand/contract states let you roll app versions back without reversing the database.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="80" y="30" width="760" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="72" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Schema: name + full_name · dual-compatible</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="80" y="125" width="300" height="70" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="230" y="167" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">App v2 → v1</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="400" :y1="160" :x2="520" :y2="160" color="#34d399" :width="2.2" label="rollback" :ly="-18" labelColor="#a7f3d0" labelSize="12" />
    <rect x="540" y="125" width="300" height="70" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="690" y="155" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Still works</text>
    <text x="690" y="178" text-anchor="middle" fill="#93a6bd" style="font-size:11px">No schema reverse required</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="160" y="215" width="600" height="40" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="460" y="241" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Delay destructive cleanup until the new code is stable</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اگر اسکیما در حالت ⁨expand⁩ باشد—هر دو ستون وجود دارند و کدها سازگار نوشته شده‌اند—می‌توانید اپلیکیشن را از ⁨v2⁩ به ⁨v1⁩ برگردانید بدون اینکه اسکیما را فوراً برعکس کنید. این فشار اضطراری برای ⁨down migration⁩ پرریسک را کم می‌کند.

پاک‌سازی مخرب—حذف ⁨name⁩—باید صبر کند تا کد جدید پایدار شود و احتمال ⁨rollback⁩ پایین بیاید. تا آن روز، سازگاری خودش مکانیزم ایمنی است.

</div>
-->

---
layout: default
class: sc
section: Testing
---

<div class="sc-kicker">Staging Realism</div>

# Test on Production-Like Data

<div class="sc-lead">Tiny development databases hide runtime, lock behavior, and load impact.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="250" height="100" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="165" y="80" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Prod snapshot</text>
    <text x="165" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Recent restore → staging</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="310" :y1="90" :x2="360" :y2="90" color="#f4c14a" :width="2.2" flow />
    <rect x="370" y="40" width="250" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="495" y="80" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Run migration</text>
    <text x="495" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Measure duration · locks</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="640" :y1="90" :x2="690" :y2="90" color="#f4c14a" :width="2.2" flow />
    <rect x="700" y="40" width="180" height="100" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="790" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Review</text>
    <text x="790" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Impact · retry plan</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="120" y="170" width="680" height="70" rx="12" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="460" y="200" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Linters catch risky patterns early</text>
    <text x="460" y="228" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Examples: Rails strong_migrations · PostgreSQL squawk</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

پایگاه کوچک توسعه زمان و قفل واقعی را پنهان می‌کند. وقتی مناسب است، اسنپ‌شات اخیر پروداکشن را روی ⁨staging⁩ برگردانید، مهاجرت را اجرا کنید، و مدت، قفل، و اثر بار را اندازه بگیرید.

لینترهایی مثل ⁨strong_migrations⁩ در ⁨Rails⁩ یا ⁨squawk⁩ برای ⁨PostgreSQL⁩ الگوهای خطرناک را در مرور زود نشان می‌دهند—نمونه، نه استاندارد جهانی.

</div>
-->

---
layout: default
class: sc
section: Documents
---

<div class="sc-kicker">Document Stores</div>

# Document Databases Still Have Schemas

<div class="sc-lead">Flexible documents do not remove application compatibility — old shapes must stay supported.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="25" width="280" height="120" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="170" y="55" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Old document</text>
    <text x="170" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:12px" class="sc-mono">{ "name": "Ada" }</text>
    <text x="170" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">New code expects full_name</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <rect x="330" y="25" width="260" height="120" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="55" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Schema version field</text>
    <text x="460" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:12px" class="sc-mono">"schema_version": 2</text>
    <text x="460" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Drives conversion logic</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <rect x="610" y="25" width="280" height="120" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="750" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Lazy migration</text>
    <text x="750" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Read → convert</text>
    <text x="750" y="112" text-anchor="middle" fill="#93a6bd" style="font-size:11px">→ write new shape</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="140" y="170" width="640" height="70" rx="12" fill="rgba(248,113,113,0.08)" stroke="#f87171" />
    <text x="460" y="200" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Trade-off: support old document versions until migration finishes</text>
    <text x="460" y="228" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Same compatibility rule — just enforced in application code</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

پایگاه سندی اسکیمای جدولی اجباری ندارد، ولی اپ هنوز شکل سند را فرض می‌کند. سند با ⁨name⁩ و کدی که ⁨full_name⁩ می‌خواهد بدون استراتژی می‌شکند.

الگوی رایج: فیلد نسخه‌ی اسکیما و مهاجرت تنبل هنگام خواندن/نوشتن. هزینه: پشتیبانی از شکل‌های قدیمی تا اتمام مهاجرت—همان قانون سازگاری در لایه‌ی اپ.

</div>
-->

---
layout: default
class: sc
section: Checklist
---

<div class="sc-kicker">Pre-Deploy Review</div>

# Migration Safety Checklist

<div class="sc-lead">A practical review from this chapter — not an exhaustive universal standard.</div>

<div class="sc-grid-2 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.04s; padding:0.65rem 0.85rem">
    <div style="font-size:0.82rem; color:#a7f3d0; font-weight:700">✓ Compatible with all live app versions</div>
  </div>
  <div class="sc-card sc-in" style="--d:.08s; padding:0.65rem 0.85rem">
    <div style="font-size:0.82rem; color:#a7f3d0; font-weight:700">✓ Controlled migration execution</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.65rem 0.85rem">
    <div style="font-size:0.82rem; color:#a7f3d0; font-weight:700">✓ Staged expand / contract</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.65rem 0.85rem">
    <div style="font-size:0.82rem; color:#a7f3d0; font-weight:700">✓ Bounded, resumable, idempotent backfill</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.65rem 0.85rem">
    <div style="font-size:0.82rem; color:#a7f3d0; font-weight:700">✓ Short lock timeout · online DDL if needed</div>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:0.65rem 0.85rem">
    <div style="font-size:0.82rem; color:#a7f3d0; font-weight:700">✓ Production-like testing · delayed cleanup</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

قبل از استقرار بپرسید: با همه‌ی نسخه‌های زنده سازگار است؟ اجرا کنترل‌شده است؟ تغییر شکننده به ⁨expand/contract⁩ شکسته شده؟ ⁨backfill⁩ محدود، قابل ازسرگیری و ⁨idempotent⁩ است؟ قفل‌تایم‌اوت کوتاه و در صورت نیاز ⁨online DDL⁩؟ تست شبیه پروداکشن و پاک‌سازی دیرهنگام؟

چک‌لیست خلاصه‌ی فصل است، نه استاندارد جامع همه‌ی موتورها.

</div>
-->

---
layout: default
class: sc
section: Walkthrough
---

<div class="sc-kicker">End-to-End</div>

# End-to-End Rename Walkthrough

<div class="sc-lead">No single step requires an all-at-once switch — each stage stays dual-compatible.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.03s">
    <rect x="15" y="30" width="140" height="85" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="85" y="60" text-anchor="middle" fill="#c7d2fe" style="font-size:11px" font-weight="800">1 Add</text>
    <text x="85" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:10px">full_name NULL</text>
  </g>
  <g v-click class="sc-in" style="--d:.03s">
    <rect x="165" y="30" width="140" height="85" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="235" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">2 Dual-write</text>
    <text x="235" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:10px">read name</text>
  </g>
  <g v-click class="sc-in" style="--d:.03s">
    <rect x="315" y="30" width="140" height="85" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="385" y="60" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="800">3 Backfill</text>
    <text x="385" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:10px">batched</text>
  </g>
  <g v-click class="sc-in" style="--d:.03s">
    <rect x="465" y="30" width="140" height="85" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="535" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="800">4 Switch</text>
    <text x="535" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:10px">read full_name</text>
  </g>
  <g v-click class="sc-in" style="--d:.03s">
    <rect x="615" y="30" width="140" height="85" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="685" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="800">5 Retire</text>
    <text x="685" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:10px">write new only</text>
  </g>
  <g v-click class="sc-in" style="--d:.03s">
    <rect x="765" y="30" width="140" height="85" rx="10" fill="rgba(248,113,113,0.12)" stroke="#f87171" />
    <text x="835" y="60" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="800">6 Drop</text>
    <text x="835" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:10px">after verify</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="80" y="140" width="760" height="110" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="180" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="800">Old + new servers · shared DB · compatibility at every stage</text>
    <text x="460" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Opening rename trap solved by sequenced compatible states — not one ALTER</text>
    <text x="460" y="235" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Verify jobs/reports before destructive cleanup</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

برگردیم به ⁨name⁩ → ⁨full_name⁩: هیچ مرحله‌ای سوییچ همه‌ی دنیا در یک لحظه نیست. اضافه کردن ستون، دوتایی‌نویسی با خواندن قدیم، ⁨backfill⁩ دسته‌ای، سوییچ خواندن، توقف نوشتن قدیم، و حذف فقط بعد از بررسی جاب‌ها و گزارش‌های نادر.

در هر مرحله سرور قدیم و جدید می‌توانند به یک پایگاه‌داده وصل باشند، چون هر وضعیت با نسخه‌های زنده سازگار طراحی شده.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Takeaways</div>

# Summary: Compatibility Is the Safety Mechanism

<div class="sc-lead">Zero-downtime migration is a sequence of compatible states — not a special SQL command.</div>

<div class="sc-grid-3 mt-2" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.05s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#c7d2fe">Versioned migrations</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Track history — they don’t invent safety</div>
  </div>
  <div class="sc-card sc-in" style="--d:.1s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#bae6fd">Old + new compatibility</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Including app rollback windows</div>
  </div>
  <div class="sc-card sc-in" style="--d:.15s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#99f6e4">Expand / contract</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Break renames into safe steps</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fde68a">Backfills &amp; locks</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Batch · timeout · online DDL care</div>
  </div>
  <div class="sc-card sc-in" style="--d:.25s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#a7f3d0">Production-like tests</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Measure duration and lock impact</div>
  </div>
  <div class="sc-card sc-in" style="--d:.3s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">Roll forward · delay drop</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Patience before destructive cleanup</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی: مهاجرت بدون قطعی یک دستور جادویی ⁨SQL⁩ نیست؛ دنباله‌ای از وضعیت‌های سازگار است. ابزارهای مهاجرت تاریخچه را نظم می‌دهند، ولی سازگاری را طراحی نمی‌کنند. قانون اصلی این است که اسکیما با همه‌ی نسخه‌های زنده‌ی اپ—حتی بعد از ⁨rollback⁩—کار کند.

⁨expand and contract⁩ تغییر شکننده را می‌شکند؛ ⁨backfill⁩ را دسته‌ای کنید؛ قفل را جدی بگیرید؛ روی داده‌ی شبیه پروداکشن تست کنید؛ و قبل از پاک‌سازی مخرب صبور باشید. ایمنی از سازگاری نسخه‌های هم‌پوشان می‌آید، نه از عجله برای یک ⁨rename⁩ تمیز. ممنون که همراه بودید.

</div>
-->
