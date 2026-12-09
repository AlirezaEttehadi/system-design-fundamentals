---
theme: default
title: Change Data Capture (CDC)
info: |
  Change Data Capture (CDC) — System Design Fundamentals, Session 129.
  A Persian-narrated educational video covering why databases need downstream
  sync, batch polling pitfalls, CDC event anatomy, timestamp vs trigger vs
  log-based capture, CDC vs domain events vs event sourcing, transactional
  outbox, search and warehouse use cases, cache invalidation, Debezium and
  Kafka Connect, snapshots, lag, log retention, ordering, deletes, schema
  evolution, security, and production best practices.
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
  ogTitle: Change Data Capture (CDC)
  ogDescription: Streaming the database commit log without dual-write hazards
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 50%">
<div class="sc-kicker">System Design Fundamentals · Session 129</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Data Sync</div>
<h1 style="font-size: 2.05rem; line-height: 1.08">Change Data Capture<br><span style="color:#f4c14a">(CDC)</span></h1>
<div class="mt-3 text-lg muted leading-snug">Streaming the Database Commit Log</div>
<div class="mt-4 text-sm muted leading-snug" style="max-width:26rem">
How modern architectures synchronize search engines, caches, and microservices without dual-write hazards
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 440 320" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <ScGlyph kind="app" :x="70" :y="70" :scale="0.45" label="App writes" :labelSize="11" />
    <ScArrow :x1="70" :y1="110" :x2="70" :y2="155" color="#f4c14a" :width="2" />
    <ScGlyph kind="db" :x="70" :y="200" :scale="0.5" label="Primary DB" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="145" y="155" width="130" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="210" y="190" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">CDC</text>
    <text x="210" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:11px">commit log</text>
    <ScArrow :x1="110" :y1="200" :x2="140" :y2="200" color="#5eead4" :width="2" />
  </g>
  <g class="sc-in" style="--d:.34s">
    <ScArrow :x1="280" :y1="200" :x2="320" :y2="200" color="#d8b4fe" :width="2" />
    <ScGlyph kind="queue" :x="365" :y="200" :scale="0.45" label="Stream" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.46s">
    <rect x="40" y="270" width="360" height="36" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="220" y="293" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Beyond batch database polling</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی صد و بیست‌ونهم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو ⁨Change Data Capture⁩ یا همان ⁨CDC⁩ است: چطور تغییرات پایگاه داده را به‌صورت جریان زنده بگیریم، نه با ⁨polling⁩ دسته‌ای و سنگین.

در سیستم‌های واقعی، پایگاه داده تنها نیست. هر چیزی که در پایگاه اصلی نوشته می‌شود، باید در موتور جستجو، ⁨cache⁩، انبار داده، و سرویس‌های پایین‌دستی هم بازتاب پیدا کند. روش قدیمی این بود که هر چند دقیقه یا هر چند ساعت دوباره جدول را پرس‌وجو کنیم. روش مدرن این است که از لاگ ⁨commit⁩ پایگاه استفاده کنیم و تغییرات را مثل یک جریان رویداد پخش کنیم—بدون این‌که مسیر نوشتن اپلیکیشن را شلوغ کنیم یا به دام ⁨dual-write⁩ بیفتیم.

در حدود دوازده تا پانزده دقیقه‌ی آینده سه رویکرد ⁨CDC⁩، آناتومی رویداد، ⁨Outbox⁩، ⁨Debezium⁩، و چالش‌های عملیاتی را مرور می‌کنیم. شروع کنیم از خود مشکل.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">The Core Problem</div>

# Databases Do Not Live in Isolation

<div class="sc-lead">One transactional store · many specialized downstream consumers</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="db" :x="140" :y="150" :scale="0.6" label="Primary DB" :labelSize="12" />
    <text x="140" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:11px">orders · users · products</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="200" :y1="90" :x2="320" :y2="50" color="#5eead4" :width="2" />
    <ScArrow :x1="200" :y1="130" :x2="320" :y2="110" color="#7dd3fc" :width="2" />
    <ScArrow :x1="200" :y1="170" :x2="320" :y2="170" color="#a5b4fc" :width="2" />
    <ScArrow :x1="200" :y1="200" :x2="320" :y2="230" color="#f4c14a" :width="2" />
    <ScArrow :x1="200" :y1="230" :x2="320" :y2="280" color="#fb7185" :width="2" />
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="330" y="20" width="240" height="48" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="450" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Search Index</text>
    <rect x="330" y="85" width="240" height="48" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="450" y="115" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Redis Cache</text>
    <rect x="330" y="150" width="240" height="48" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="450" y="180" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Warehouse / Lakehouse</text>
    <rect x="330" y="215" width="240" height="48" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="450" y="245" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Fraud Detection</text>
    <rect x="600" y="150" width="280" height="48" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="740" y="180" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Downstream Services</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

پایگاه تراکنشی معمولاً منبع حقیقت برای نوشتن است: سفارش‌ها، کاربران، محصولات. اما پلتفرم‌های مدرن فقط با یک پایگاه زندگی نمی‌کنند. موتور جستجو مثل ⁨Elasticsearch⁩ یا ⁨OpenSearch⁩ برای جستجوی سریع لازم است؛ ⁨Redis⁩ برای ⁨cache⁩؛ انبار داده یا ⁨lakehouse⁩ برای تحلیل؛ موتور تشخیص تقلب برای تصمیم لحظه‌ای؛ و سرویس‌های پایین‌دستی که هرکدام مدل خواندن خودشان را می‌خواهند.

پس مسئله این نیست که «داده کجا نوشته شود؟»—مسئله این است که همان داده چطور بلافاصله و قابل‌اعتماد به این سیستم‌های جانبی برسد، بدون این‌که مسیر نوشتن اصلی را خراب کنیم. حالا ببینیم روش قدیمی ⁨batch querying⁩ چرا دردسر می‌سازد.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Legacy Approach</div>

# The Pain of Periodic Batch Querying

<div class="sc-lead"><code>SELECT * WHERE updated_at &gt; :last_poll</code> · every few minutes or hours</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="40" width="160" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="110" y="70" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Poll job</text>
    <text x="110" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">cron / scheduler</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="200" :y1="75" :x2="260" :y2="75" color="#5eead4" :width="2.2" flow />
    <ScGlyph kind="db" :x="320" :y="75" :scale="0.48" label="Production DB" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="380" :y1="75" :x2="450" :y2="75" color="#a5b4fc" :width="2.2" flow />
    <rect x="460" y="40" width="200" height="70" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="560" y="70" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Diff rows</text>
    <text x="560" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">updated_at window</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="670" :y1="75" :x2="730" :y2="75" color="#fb7185" :width="2.2" flow />
    <rect x="740" y="40" width="150" height="70" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="815" y="70" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Sync sinks</text>
    <text x="815" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">search · cache</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <text x="460" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Traditional polling loop</text>
  </g>
</svg>

<div class="sc-grid-3 mt-2" style="gap:0.6rem">
  <div class="sc-card bad sc-in" style="--d:.12s; padding:0.7rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">High latency</div>
    <div class="sc-card-sub mt-1" style="font-size:0.82rem">Stale views between polls</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.2s; padding:0.7rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">Expensive scans</div>
    <div class="sc-card-sub mt-1" style="font-size:0.82rem">Repetitive load on prod DB</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.28s; padding:0.7rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">Brittle failures</div>
    <div class="sc-card-sub mt-1" style="font-size:0.82rem">Partial crashes · ambiguous sync</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

روش سنتی این است: یک جاب زمان‌بندی‌شده هر چند دقیقه یا هر چند ساعت می‌آید و می‌پرسد «از آخرین ⁨poll⁩ تا حالا چه ردیف‌هایی ⁨updated_at⁩شان عوض شده؟» بعد همان تفاضل را به جستجو و ⁨cache⁩ و بقیه‌ی سیستم‌ها می‌فرستد.

سه درد عملیاتی بزرگ دارد. اول، تأخیر بالا: بین دو ⁨poll⁩، نماهای بیرونی کهنه می‌مانند. دوم، اسکن تکراری و گران روی پایگاه عملیاتی—وقتی جدول به میلیون‌ها ردیف برسد، همین پرس‌وجوهای دوره‌ای فشار جدی می‌گذارند. سوم، شکست شکننده: اگر جاب وسط کار بمیرد، معلوم نیست کدام بخش همگام شده و کدام نه. حالا ببینیم ⁨CDC⁩ اصلاً چیست.

</div>
-->

---
layout: default
class: sc
section: CDC
---

<div class="sc-kicker">Definition</div>

# What is Change Data Capture?

<div class="sc-lead">Application writes normally · CDC passively fans out committed mutations</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="80" width="170" height="90" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="105" y="120" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">App Writes</text>
    <text x="105" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">normal path</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="200" :y1="125" :x2="255" :y2="125" color="#f4c14a" :width="2.2" flow />
    <rect x="265" y="80" width="190" height="90" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="360" y="115" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Primary DB</text>
    <text x="360" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">source of truth</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="465" :y1="125" :x2="520" :y2="125" color="#5eead4" :width="2.2" flow />
    <rect x="530" y="80" width="160" height="90" rx="14" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="610" y="115" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">CDC</text>
    <text x="610" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">intercept commits</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="700" :y1="125" :x2="755" :y2="125" color="#d8b4fe" :width="2.2" flow />
    <ScGlyph kind="queue" :x="820" :y="125" :scale="0.48" label="Broker" :labelSize="11" />
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="180" y="210" width="560" height="45" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="460" y="238" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Decouple sync from the application write path</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Change Data Capture⁩ یعنی گرفتن تغییرات سطح ردیف که در پایگاه ⁨commit⁩ شده‌اند و تبدیل آن‌ها به رویدادهای قابل‌مصرف. اپلیکیشن مثل همیشه در پایگاه اصلی می‌نویسد؛ پایگاه منبع حقیقت می‌ماند. مکانیزم ⁨CDC⁩ تغییرات ⁨commit⁩شده را می‌گیرد و به یک جریان یا ⁨message broker⁩ می‌فرستد تا پایین‌دستی‌ها به‌روز شوند.

اصل مهم این است: همگام‌سازی از مسیر نوشتن اپلیکیشن جدا می‌شود. دیگر لازم نیست کد اپلیکیشن برای هر ⁨sink⁩ یک ⁨poll⁩ یا یک انتشار دستی اضافه کند. ⁨CDC⁩ به‌صورت غیرفعال تغییرات را می‌گیرد و پخش می‌کند. در اسلاید بعد آناتومی خودِ رویداد را می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: CDC
---

<div class="sc-kicker">Event Anatomy</div>

# Anatomy of a CDC Change Event

<div class="sc-lead">Operation · source metadata · before / after row state</div>

<div class="sc-grid-2 mt-2" style="gap:0.75rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.75rem 0.9rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fde68a">Event fields</div>
    <div class="mt-2" style="font-family:var(--slidev-font-mono); font-size:0.82rem; line-height:1.65; color:#d5e0ee">
      <div><span class="muted">op</span> · <code>c</code> / <code>u</code> / <code>d</code></div>
      <div><span class="muted">table</span> · source table name</div>
      <div><span class="muted">ts</span> · commit timestamp</div>
      <div><span class="muted">pos</span> · WAL LSN / binlog offset</div>
      <div><span class="muted">tx</span> · transaction context</div>
      <div><span class="muted">before</span> · prior row snapshot</div>
      <div><span class="muted">after</span> · new row snapshot</div>
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.65rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#99f6e4">Example payload</div>
<pre class="mt-2 text-left" style="font-size:0.68rem; line-height:1.35; margin:0; background:transparent; border:none; padding:0"><code>{
  "op": "u",
  "source": { "table": "orders", "lsn": "0/16B3748" },
  "before": { "id": 42, "status": "pending" },
  "after":  { "id": 42, "status": "paid" }
}</code></pre>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

یک رویداد ⁨CDC⁩ معمولاً چند بخش دارد. عملیات: ⁨c⁩ برای ⁨insert⁩، ⁨u⁩ برای ⁨update⁩، ⁨d⁩ برای ⁨delete⁩. متادیتای منبع: نام جدول، زمان ⁨commit⁩، موقعیت در لاگ مثل ⁨WAL LSN⁩ یا ⁨binlog offset⁩، و زمینه‌ی تراکنش. و مهم‌تر از همه، وضعیت ردیف: کلید اصلی، تصویر ⁨before⁩ قبل از تغییر، و تصویر ⁨after⁩ بعد از تغییر.

چرا این‌ها مهم‌اند؟ چون پایین‌دستی با ⁨before/after⁩ می‌تواند حالت را بازسازی کند، و با ⁨LSN⁩ یا ⁨offset⁩ می‌تواند ⁨idempotent⁩ بماند و بعد از کرش از جای درست ادامه دهد. بدون موقعیت لاگ، بازیابی و جلوگیری از دوباره‌کاری سخت می‌شود. حالا جریان چهارمرحله‌ای ⁨CDC⁩ را ببینیم.

</div>
-->

---
layout: default
class: sc
section: Workflow
---

<div class="sc-kicker">High-Level Workflow</div>

# The 4-Stage CDC Pipeline

<div class="sc-lead">Capture → Build Events → Publish → Consume · only committed work</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="40" width="190" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="115" y="80" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">1 · Capture</text>
    <text x="115" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:12px">intercept commits</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="220" :y1="90" :x2="250" :y2="90" color="#3a4d68" :width="2" />
    <rect x="260" y="40" width="190" height="100" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="355" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">2 · Build</text>
    <text x="355" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:12px">normalize schema</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="460" :y1="90" :x2="490" :y2="90" color="#3a4d68" :width="2" />
    <rect x="500" y="40" width="190" height="100" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="595" y="80" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">3 · Publish</text>
    <text x="595" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Kafka topic</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="700" :y1="90" :x2="730" :y2="90" color="#3a4d68" :width="2" />
    <rect x="740" y="40" width="160" height="100" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="820" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">4 · Consume</text>
    <text x="820" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:12px">update models</text>
  </g>
</svg>

<div v-click class="sc-chip gold mt-3 sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.4">
  Core rule: only committed transactions · rollbacks must never leak downstream
</div>

<!--
<div dir="rtl" lang="fa">

جریان سطح‌بالای ⁨CDC⁩ چهار مرحله دارد. اول ⁨Capture⁩: تغییرات ⁨commit⁩شده را در مبدأ می‌گیرد. دوم ⁨Build Events⁩: فرمت خاص پایگاه را به رویداد استاندارد با شمای مشخص تبدیل می‌کند. سوم ⁨Publish⁩: رویداد را به صف بادوام مثل یک ⁨topic⁩ در ⁨Apache Kafka⁩ می‌فرستد. چهارم ⁨Consume⁩: مصرف‌کننده‌ها رویداد را می‌خوانند و مدل خواندن محلی‌شان را به‌روز می‌کنند.

قانون طلایی: فقط تراکنش‌های ⁨commit⁩شده باید بیرون بروند. اگر نوشتن ⁨rollback⁩ شود، پایین‌دستی‌ها نباید هیچ اثری ببینند. این همان مرز صحت بین لاگ پایگاه و جریان رویداد است. حالا سه رویکرد پیاده‌سازی را یکی‌یکی بررسی می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Approaches
---

<div class="sc-kicker">Approach 1</div>

# Timestamp-Based CDC (Polling)

<div class="sc-lead">Dead simple · works on almost any legacy SQL database</div>

<div class="sc-card sc-in mt-3" style="--d:.08s; padding:0.85rem 1rem">
<pre style="font-size:0.9rem; line-height:1.5; margin:0; background:transparent; border:none; padding:0"><code>SELECT * FROM orders
WHERE updated_at > :last_sync_time
ORDER BY updated_at ASC;</code></pre>
</div>

<div class="sc-grid-2 mt-3" style="gap:0.7rem">
  <div class="sc-card good sc-in" style="--d:.16s; padding:0.75rem">
    <div class="sc-chip good" style="font-size:0.65rem">Strengths</div>
    <div class="mt-2 muted" style="font-size:0.9rem; line-height:1.45">
      No log permissions · no custom extensions · easy to prototype
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:0.75rem; border-color:rgba(244,193,74,0.4)">
    <div class="sc-chip gold" style="font-size:0.65rem">Context</div>
    <div class="mt-2 muted" style="font-size:0.9rem; line-height:1.45">
      Only for low-stakes, small systems where latency and intermediate loss are tolerable
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

رویکرد اول، ⁨CDC⁩ مبتنی بر ⁨timestamp⁩ است—در واقع همان ⁨polling⁩ هوشمندتر. یک زمان آخرین همگام‌سازی نگه می‌دارید و ردیف‌هایی را می‌خوانید که ⁨updated_at⁩شان بعد از آن زمان است، معمولاً با ⁨ORDER BY updated_at ASC⁩.

نقطه‌قوتش سادگی مطلق است: تقریباً روی هر پایگاه ⁨SQL⁩ قدیمی کار می‌کند، نیازی به دسترسی لاگ یا افزونه‌ی خاص ندارد، و برای نمونه‌سازی عالی است. اما این را به‌عنوان ⁨event-driven capture⁩ واقعی حساب نکنید؛ هنوز ⁨polling⁩ است. فقط برای سیستم‌های کوچک و کم‌ریسک مناسب است که تأخیر و از دست رفتن حالت‌های میانی قابل تحمل باشد. حالا تله‌های پنهانش را ببینیم.

</div>
-->

---
layout: default
class: sc
section: Approaches
---

<div class="sc-kicker">Approach 1 · Traps</div>

# Hidden Traps of Timestamp-Based CDC

<div class="sc-lead">Five architectural flaws that show up in production</div>

<div class="sc-grid-2 mt-2" style="gap:0.55rem">
  <div class="sc-card bad sc-in" style="--d:.08s; padding:0.65rem 0.75rem">
    <div class="sc-card-title" style="font-size:0.92rem; color:#fecaca">Hard deletes disappear</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">No row left to poll · need soft-delete columns</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.12s; padding:0.65rem 0.75rem">
    <div class="sc-card-title" style="font-size:0.92rem; color:#fecaca">Missed intermediate updates</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Three mutations between polls → only final state</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.16s; padding:0.65rem 0.75rem">
    <div class="sc-card-title" style="font-size:0.92rem; color:#fecaca">Unindexed scans</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Missing index on <code>updated_at</code> → table scans</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.2s; padding:0.65rem 0.75rem">
    <div class="sc-card-title" style="font-size:0.92rem; color:#fecaca">Clock skew / granularity</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Same-millisecond stamps → misses or duplicates</div>
  </div>
</div>
<div class="sc-card bad sc-in mt-2" style="--d:.28s; padding:0.65rem 0.85rem">
  <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">Unreliable application updates</div>
  <div class="sc-card-sub mt-1" style="font-size:0.85rem">Forgotten <code>updated_at</code> stamps silently drop changes from the sync window</div>
</div>

<!--
<div dir="rtl" lang="fa">

این رویکرد در پروداکشن تله‌های ظریف دارد. ⁨Hard delete⁩ ردیف را حذف می‌کند؛ دیگر چیزی برای ⁨poll⁩ نیست مگر ⁨soft-delete⁩ داشته باشید. اگر بین دو ⁨poll⁩ یک ردیف سه بار عوض شود، فقط حالت نهایی دیده می‌شود و به‌روزرسانی‌های میانی از بین می‌روند.

بدون ایندکس مناسب روی ⁨updated_at⁩، پرس‌وجو به اسکن فاجعه‌بار جدول تبدیل می‌شود. هم‌زمانی میلی‌ثانیه‌ای یا ⁨clock skew⁩ باعث از دست رفتن یا تکرار می‌شود. و بدتر از همه: اگر اپلیکیشن فراموش کند ⁨updated_at⁩ را به‌روز کند، تغییر بی‌صدا از پنجره‌ی همگام‌سازی می‌افتد. به همین دلیل برای سیستم‌های جدی معمولاً به سراغ رویکردهای قوی‌تر می‌رویم.

</div>
-->

---
layout: default
class: sc
section: Approaches
---

<div class="sc-kicker">Approach 2</div>

# Trigger-Based CDC

<div class="sc-lead">Full fidelity inside the write transaction · paid in OLTP overhead</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="app" :x="90" :y="80" :scale="0.45" label="Writer" :labelSize="11" />
    <ScArrow :x1="140" :y1="80" :x2="210" :y2="80" color="#f4c14a" :width="2" />
    <ScGlyph kind="db" :x="270" :y="80" :scale="0.5" label="Table write" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="330" :y1="80" :x2="400" :y2="80" color="#fb7185" :width="2.2" />
    <rect x="410" y="40" width="220" height="80" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="520" y="75" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">AFTER trigger</text>
    <text x="520" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:11px">INSERT / UPDATE / DELETE</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="640" :y1="80" :x2="710" :y2="80" color="#f4c14a" :width="2.2" />
    <rect x="720" y="40" width="170" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="805" y="75" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">audit_log</text>
    <text x="805" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:11px">or outbox</text>
  </g>
</svg>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card good sc-in" style="--d:.16s; padding:0.7rem">
    <div class="sc-chip good" style="font-size:0.65rem">Strengths</div>
    <div class="mt-2 muted" style="font-size:0.85rem; line-height:1.4">
      Exact before/after · hard deletes native · customizable per table
    </div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.24s; padding:0.7rem">
    <div class="sc-chip bad" style="font-size:0.65rem">Drawbacks</div>
    <div class="mt-2 muted" style="font-size:0.85rem; line-height:1.4">
      Runs inside the user write TX · OLTP write penalty · brittle trigger scripts on schema change
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

رویکرد دوم، ⁨trigger-based CDC⁩ است. روی جدول، ⁨trigger⁩های ⁨AFTER INSERT OR UPDATE OR DELETE⁩ می‌گذارید که قبل و بعد و حذف را در جدول ⁨audit_log⁩ یا ⁨outbox⁩ بنویسند.

مزیتش وفاداری کامل است: تصویر قبل و بعد و ⁨hard delete⁩ را بومی می‌گیرد و می‌توانید برای هر جدول سفارشی کنید. اما هزینه جدی است: ⁨trigger⁩ هم‌زمان داخل تراکنش نوشتن کاربر اجرا می‌شود، پس روی ⁨OLTP⁩ پرترافیک تأخیر نوشتن را بالا می‌برد. ضمن این‌که با هر تغییر شمای جدول، اسکریپت‌های ⁨trigger⁩ شکننده می‌شوند و نگهداری‌شان دردسر دارد. برای تولید در مقیاس بالا معمولاً رویکرد سوم را ترجیح می‌دهیم.

</div>
-->

---
layout: default
class: sc
section: Approaches
---

<div class="sc-kicker">Approach 3 · Gold Standard</div>

# Log-Based CDC

<div class="sc-lead">Tail the transaction log asynchronously · minimal write penalty</div>

<svg viewBox="0 0 920 230" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="app" :x="80" :y="70" :scale="0.42" label="App" :labelSize="11" />
    <ScArrow :x1="80" :y1="110" :x2="80" :y2="155" color="#f4c14a" :width="2" />
    <ScGlyph kind="db" :x="80" :y="200" :scale="0.45" label="DB" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="170" y="145" width="220" height="95" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="280" y="180" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Transaction Log</text>
    <text x="280" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:11px">WAL · Binlog · Oplog</text>
    <ScArrow :x1="125" :y1="200" :x2="165" :y2="200" color="#f4c14a" :width="2" />
  </g>
  <g class="sc-in" style="--d:.26s">
    <ScArrow :x1="400" :y1="190" :x2="470" :y2="120" color="#5eead4" :width="2.2" />
    <rect x="480" y="70" width="200" height="80" rx="14" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="580" y="105" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">CDC Connector</text>
    <text x="580" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:11px">async tail · no client wait</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <ScArrow :x1="690" :y1="110" :x2="760" :y2="110" color="#d8b4fe" :width="2.2" />
    <ScGlyph kind="queue" :x="820" :y="110" :scale="0.42" label="Stream" :labelSize="11" />
  </g>
</svg>

<div class="sc-chips mt-1 sc-in" style="--d:.42s">
  <div class="sc-chip teal">MySQL Binlog</div>
  <div class="sc-chip teal">PostgreSQL WAL</div>
  <div class="sc-chip gold">SQL Server CDC</div>
  <div class="sc-chip">MongoDB Change Streams</div>
</div>

<!--
<div dir="rtl" lang="fa">

رویکرد سوم، ⁨log-based CDC⁩، استاندارد تولید مدرن است. پایگاه برای بازیابی از خرابی خودش لاگ تراکنش می‌نویسد: ⁨WAL⁩ در ⁨PostgreSQL⁩، ⁨binlog⁩ در ⁨MySQL⁩، ⁨oplog⁩ در ⁨MongoDB⁩، و جداول ⁨CDC⁩ در ⁨SQL Server⁩. کانکتور ⁨CDC⁩ این لاگ را به‌صورت ناهمزمان دنبال می‌کند و تراکنش کلاینت را معطل نمی‌کند.

مزایا روشن‌اند: جریمه‌ی نوشتن ناچیز، حفظ ترتیب دقیق ⁨commit⁩، گرفتن حالت‌های میانی، و بازیابی از روی ⁨LSN⁩ ذخیره‌شده بعد از کرش. پایگاه از قبل این لاگ را می‌سازد؛ ⁨CDC⁩ فقط به آن انشعاب می‌زند. در اسلاید بعد هر سه رویکرد را در یک جدول مقایسه می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Approaches
---

<div class="sc-kicker">Comparison</div>

# Timestamps vs Triggers vs Log-Based

<div class="sc-lead">Choose by OLTP impact · delete fidelity · operational cost</div>

<table class="sc-table mt-2" style="font-size:0.72rem">
  <thead>
    <tr>
      <th>Dimension</th>
      <th>Timestamp</th>
      <th>Trigger</th>
      <th>Log-Based</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.08s">
      <td>Capture</td>
      <td>Poll <code>updated_at</code></td>
      <td>Sync DB trigger</td>
      <td>Async log tailing</td>
    </tr>
    <tr class="sc-in" style="--d:.12s">
      <td>OLTP write impact</td>
      <td>Read-load spikes</td>
      <td>Direct write latency</td>
      <td style="color:#a7f3d0">Minimal / near-zero</td>
    </tr>
    <tr class="sc-in" style="--d:.16s">
      <td>Captures deletes?</td>
      <td>Soft-deletes only</td>
      <td style="color:#a7f3d0">Hard &amp; soft</td>
      <td style="color:#a7f3d0">Hard &amp; soft</td>
    </tr>
    <tr class="sc-in" style="--d:.2s">
      <td>Intermediate states</td>
      <td style="color:#fecaca">Lost between polls</td>
      <td style="color:#a7f3d0">Captured</td>
      <td style="color:#a7f3d0">Fully preserved</td>
    </tr>
    <tr class="sc-in" style="--d:.24s">
      <td>Ops overhead</td>
      <td>Low setup / query debt</td>
      <td>Complex trigger code</td>
      <td>Infra / log management</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

اگر بخواهیم جمع‌بندی کنیم: ⁨timestamp⁩ راه‌اندازی آسان دارد ولی بدهی پرس‌وجو و از دست رفتن حذف سخت و حالت میانی را می‌پذیرد. ⁨trigger⁩ وفاداری بالا می‌دهد ولی مستقیم روی تأخیر نوشتن ⁨OLTP⁩ اثر می‌گذارد و نگهداری‌اش سخت است. ⁨log-based⁩ کمترین اثر روی نوشتن را دارد، حذف و حالت‌های میانی را حفظ می‌کند، ولی باید زیرساخت لاگ، ⁨slot⁩، نگهداری و کانکتور را اداره کنید.

معمار باید بر اساس محدودیت عملیاتی انتخاب کند: اگر سیستم کوچک و کم‌ریسک است، ⁨timestamp⁩ کافی است؛ اگر نیاز به fidelity کامل داخل پایگاه دارید، ⁨trigger⁩؛ برای ⁨OLTP⁩ پرترافیک، معمولاً ⁨log-based⁩ استاندارد است. حالا مفاهیم نزدیک ولی متفاوت را از هم جدا کنیم.

</div>
-->

---
layout: default
class: sc
section: Concepts
---

<div class="sc-kicker">Demystifying</div>

# CDC vs Domain Events vs Event Sourcing

<div class="sc-lead">Row changes · business facts · event stream as source of truth</div>

<div class="sc-grid-3 mt-3" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.8rem">
    <div class="sc-chip teal" style="font-size:0.65rem">CDC</div>
    <div class="sc-card-title mt-3" style="font-size:1rem">Row-level change</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">
      <code>customers</code> row 42 · address updated
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.8rem; border-color:rgba(244,193,74,0.45)">
    <div class="sc-chip gold" style="font-size:0.65rem">Domain Event</div>
    <div class="sc-card-title mt-3" style="font-size:1rem">Business-level fact</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">
      <code>CustomerAddressChanged</code> · <code>OrderPlaced</code>
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:0.8rem">
    <div class="sc-chip" style="font-size:0.65rem">Event Sourcing</div>
    <div class="sc-card-title mt-3" style="font-size:1rem">Events are the truth</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">
      Append-only stream replaces current-state tables as primary store
    </div>
  </div>
</div>

<div v-click class="sc-chip gold mt-4 sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.35">
  One checkout may update four tables · CDC emits four row changes · a domain event carries one business intent
</div>

<!--
<div dir="rtl" lang="fa">

اینجا خیلی‌ها قاطی می‌کنند. ⁨CDC⁩ تغییر سطح ردیف پایگاه است: ردیف ۴۲ جدول ⁨customers⁩ آدرسش عوض شد. ⁨Domain Event⁩ واقعیت سطح کسب‌وکار است که کد اپلیکیشن منتشر می‌کند: ⁨CustomerAddressChanged⁩ یا ⁨OrderPlaced⁩. ⁨Event Sourcing⁩ الگوی معماری است که جریان رویداد ⁨append-only⁩ خودش منبع حقیقت اصلی می‌شود و جدول وضعیت فعلی را جایگزین می‌کند.

مثال روشن: یک ⁨checkout⁩ ممکن است چهار جدول را در یک تراکنش عوض کند. ⁨CDC⁩ چهار تغییر جدول را می‌بیند؛ در حالی که یک رویداد دامنه می‌تواند نیت واحد کسب‌وکار را بیان کند. هر سه مفیدند، ولی یکی نیستند. حالا ببینیم چطور ⁨Outbox⁩ شکاف ⁨dual-write⁩ را با ⁨CDC⁩ می‌بندد.

</div>
-->

---
layout: default
class: sc
section: Outbox
---

<div class="sc-kicker">Dual Writes</div>

# Transactional Outbox + CDC

<div class="sc-lead">One ACID transaction · CDC streams safe domain events · no 2PC</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="20" width="420" height="100" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="230" y="50" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Failure mode · dual write</text>
    <text x="230" y="78" text-anchor="middle" fill="#93a6bd" style="font-size:12px">DB commit OK · Kafka publish times out</text>
    <text x="230" y="100" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Inconsistency</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="480" y="20" width="420" height="100" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="690" y="50" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Outbox solution</text>
    <text x="690" y="78" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Same TX: orders + outbox_events</text>
    <text x="690" y="100" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Atomic local persistence</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScGlyph kind="db" :x="200" :y="195" :scale="0.42" label="orders + outbox" :labelSize="11" />
    <ScArrow :x1="280" :y1="195" :x2="380" :y2="195" color="#5eead4" :width="2.2" />
    <rect x="390" y="155" width="200" height="80" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="490" y="190" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">CDC on outbox</text>
    <text x="490" y="212" text-anchor="middle" fill="#93a6bd" style="font-size:11px">only outbox_events</text>
    <ScArrow :x1="600" :y1="195" :x2="700" :y2="195" color="#d8b4fe" :width="2.2" />
    <ScGlyph kind="queue" :x="770" :y="195" :scale="0.42" label="Kafka" :labelSize="11" />
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مسئله‌ی کلاسیک ⁨dual-write⁩ این است: اپلیکیشن در پایگاه می‌نویسد، بعد می‌خواهد به ⁨Kafka⁩ هم منتشر کند. اگر شبکه قطع شود یا ⁨timeout⁩ بخورد، یکی موفق می‌شود و دیگری نه—ناسازگاری.

الگوی ⁨Transactional Outbox⁩ این شکاف را می‌بندد: در یک تراکنش ⁨ACID⁩، هم داده‌ی کسب‌وکار را در ⁨orders⁩ می‌نویسید و هم رویداد را در ⁨outbox_events⁩. بعد کانکتور ⁨CDC⁩ فقط جدول ⁨outbox⁩ را می‌خواند و رویدادهای دامنه را امن به ⁨Kafka⁩ می‌فرستد. بدون ⁨two-phase commit⁩، وضعیت پایگاه و رویدادهای منتشرشده هم‌راستا می‌مانند. این ترکیب یکی از قدرتمندترین الگوهای معماری مدرن است.

</div>
-->

---
layout: default
class: sc
section: Use Cases
---

<div class="sc-kicker">Use Cases</div>

# Search Indexing &amp; Data Warehousing

<div class="sc-lead">Keep search and analytics fresh without taxing the OLTP path</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.8rem">
    <div class="sc-chip teal" style="font-size:0.65rem">Search indexing</div>
    <div class="mt-3" style="font-family:var(--slidev-font-mono); font-size:0.78rem; line-height:1.55; color:#d5e0ee">
      PostgreSQL → Debezium → Kafka<br>→ Elasticsearch consumer
    </div>
    <div class="sc-card-sub mt-3" style="font-size:0.82rem">
      Fast index updates · no search-cluster latency on the user request
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.8rem; border-color:rgba(244,193,74,0.4)">
    <div class="sc-chip gold" style="font-size:0.65rem">Warehousing / Lakehouse</div>
    <div class="mt-3 muted" style="font-size:0.88rem; line-height:1.45">
      Stream OLTP changes continuously into Snowflake, BigQuery, or Databricks
    </div>
    <div class="sc-card-sub mt-3" style="font-size:0.82rem">
      Sub-minute analytical views · no heavy nightly ETL on the primary cluster
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

دو کاربرد خیلی رایج. برای ایندکس جستجو: ⁨PostgreSQL⁩ به ⁨Debezium⁩، بعد ⁨Kafka⁩، بعد مصرف‌کننده‌ای که ⁨Elasticsearch⁩ را به‌روز می‌کند. ایندکس سریع تازه می‌ماند، بدون این‌که تأخیر خوشه‌ی جستجو روی درخواست کاربر بنشیند.

برای انبار داده و ⁨lakehouse⁩: تغییرات ⁨OLTP⁩ به‌صورت پیوسته به ⁨Snowflake⁩، ⁨BigQuery⁩ یا ⁨Databricks⁩ می‌روند. نماهای تحلیلی تقریباً زیر دقیقه‌ای تازه می‌مانند و دیگر لازم نیست شب‌ها ⁨ETL⁩ سنگین روی کلاستر تراکنشی اصلی اجرا کنید. موتور جستجو و انبار تازه می‌مانند، بدون فشار تحلیلی روی پایگاه عملیاتی.

</div>
-->

---
layout: default
class: sc
section: Use Cases
---

<div class="sc-kicker">Use Cases</div>

# Cache Invalidation &amp; Read Models

<div class="sc-lead">Safer eviction · local materialized views · watch the coupling caveat</div>

<svg viewBox="0 0 920 165" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="30" width="420" height="110" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="230" y="65" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Cache invalidation</text>
    <text x="230" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">CDC → invalidator worker</text>
    <text x="230" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:12px">evict Redis / Memcached keys</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="480" y="30" width="420" height="110" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="690" y="65" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Microservice read models</text>
    <text x="690" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Service A CDC events</text>
    <text x="690" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:12px">→ Service B local view</text>
  </g>
</svg>

<div v-click class="sc-chip bad mt-3 sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.35">
  Caveat: raw table coupling across microservices can break encapsulation — prefer stable outbox contracts
</div>

<!--
<div dir="rtl" lang="fa">

برای ⁨cache⁩، ⁨CDC⁩ تغییرات ردیف را به یک ⁨worker⁩ باطل‌ساز می‌فرستد و کلیدها را از ⁨Redis⁩ یا ⁨Memcached⁩ بیرون می‌اندازد. باطل‌سازی معمولاً امن‌تر از به‌روزرسانی مشتاقانه‌ی ⁨cache⁩ است، چون ریسک حالت کهنه و ناسازگار را کمتر می‌کند.

برای مدل خواندن مایکروسرویس‌ها هم سرویس ⁨A⁩ رویدادهای ⁨CDC⁩ می‌دهد و سرویس ⁨B⁩ یک نمای محلی بهینه‌شده می‌سازد. اما هشدار مهم: اگر ساختار خام جدول پایگاه را بین سرویس‌های مستقل به اشتراک بگذارید، encapsulation می‌شکند. مگر این‌که با قرارداد پایدار ⁨outbox⁩ این مرز را مدیریت کنید. حالا سراغ ابزارهای رایج تولید می‌رویم.

</div>
-->

---
layout: default
class: sc
section: Tooling
---

<div class="sc-kicker">Technology Spotlight</div>

# Debezium &amp; Apache Kafka Connect

<div class="sc-lead">Log tailing · offset persistence · schema history</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.7rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#99f6e4">Connector knobs</div>
    <div class="mt-2" style="font-family:var(--slidev-font-mono); font-size:0.78rem; line-height:1.6; color:#d5e0ee">
      <div><code>topic.prefix</code> · namespace isolation</div>
      <div><code>table.include.list</code> · whitelist</div>
      <div><span class="muted">offsets</span> · binlog coordinates</div>
      <div><span class="muted">schema history</span> · migrations</div>
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.55rem 0.7rem">
<pre class="text-left" style="font-size:0.65rem; line-height:1.3; margin:0; background:transparent; border:none; padding:0"><code>{
  "connector.class": "io.debezium.connector.mysql.MySqlConnector",
  "topic.prefix": "dbserver1",
  "table.include.list": "inventory.orders",
  "schema.history.internal.kafka.topic": "schemahistory.inventory"
}</code></pre>
  </div>
</div>

<svg viewBox="0 0 920 95" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.24s">
    <text x="460" y="35" text-anchor="middle" fill="#93a6bd" style="font-size:13px">DB log → Debezium / Kafka Connect → Avro or JSON → Kafka topics</text>
    <text x="460" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Offsets survive restarts · consumers resume without data loss</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Debezium⁩ روی ⁨Kafka Connect⁩ می‌نشیند و لاگ پایگاه را دنبال می‌کند. تنظیماتی مثل ⁨topic.prefix⁩ فضای نام را جدا می‌کند، ⁨table.include.list⁩ فقط جدول‌های لازم را سفید می‌کند، ⁨offset⁩ مختصات ⁨binlog⁩ را نگه می‌دارد، و تاریخچه‌ی شما تغییرات مهاجرت جدول را پیگیری می‌کند.

جریان ساده است: لاگ پایگاه به موتور ⁨Debezium⁩، بعد ⁨Avro⁩ یا ⁨JSON⁩ به ⁨topic⁩های ⁨Kafka⁩. مهم این است که ⁨Kafka Connect⁩ ⁨offset⁩ را پایدار نگه می‌دارد؛ پس اگر کانکتور ری‌استارت شود، از جای درست ادامه می‌دهد و مصرف‌کننده‌ها بدون از دست رفتن داده می‌توانند از سر بگیرند. حالا چالش‌های عملیاتی واقعی را باز می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Ops
---

<div class="sc-kicker">Operations</div>

# Initial Snapshots &amp; Replication Lag

<div class="sc-lead">Bootstrap history carefully · watch lag metrics continuously</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.8rem">
    <div class="sc-chip gold" style="font-size:0.65rem">Initial snapshotting</div>
    <div class="mt-3 muted" style="font-size:0.88rem; line-height:1.45">
      Seeding sinks from huge tables — e.g. hundreds of millions of rows — without exhausting DB memory or locking tables
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.8rem">
    <div class="sc-chip teal" style="font-size:0.65rem">Lag metrics</div>
    <div class="mt-2" style="font-size:0.82rem; line-height:1.5; color:#d5e0ee">
      <div>1. Connector log lag vs current WAL/binlog</div>
      <div>2. Age of oldest unprocessed event</div>
      <div>3. Consumer lag on Kafka topics</div>
      <div>4. Sink error rates</div>
      <div>5. Dead-Letter Queue volume</div>
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

دو گلوگاه عملیاتی مهم. اول، ⁨initial snapshot⁩: وقتی می‌خواهید جدول‌های عظیم تاریخی را برای پایین‌دستی‌ها بذر اولیه بزنید—مثلاً صدها میلیون ردیف—باید مراقب حافظه‌ی پایگاه و قفل جدول باشید. اگر بی‌احتیاط ⁨backfill⁩ کنید، هم پایگاه و هم مصرف‌کننده‌های پایین‌دستی زیر فشار می‌ترکند.

دوم، پایش ⁨replication lag⁩: فاصله‌ی کانکتور از موقعیت فعلی ⁨WAL/binlog⁩، سن قدیمی‌ترین رویداد پردازش‌نشده، ⁨consumer lag⁩ روی ⁨topic⁩های ⁨Kafka⁩، نرخ خطای ⁨sink⁩، و حجم ⁨Dead-Letter Queue⁩. بدون این متریک‌ها، دیر می‌فهمید سیستم عقب افتاده. اسلاید بعد سراغ نگهداری لاگ و خطر پر شدن دیسک می‌رویم.

</div>
-->

---
layout: default
class: sc
section: Ops
---

<div class="sc-kicker">Operations</div>

# Log Retention &amp; Disk Exhaustion

<div class="sc-lead">Replication slots and binlog windows can crash a healthy database</div>

<div class="sc-grid-2 mt-3" style="gap:0.7rem">
  <div class="sc-card bad sc-in" style="--d:.08s; padding:0.85rem">
    <div class="sc-chip bad" style="font-size:0.65rem">PostgreSQL</div>
    <div class="mt-3 muted" style="font-size:0.9rem; line-height:1.45">
      Inactive replication slots block WAL recycling → rapid disk growth → database crash
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.85rem; border-color:rgba(244,193,74,0.4)">
    <div class="sc-chip gold" style="font-size:0.65rem">MySQL</div>
    <div class="mt-3 muted" style="font-size:0.9rem; line-height:1.45">
      Binlog retention must outlast connector outages so CDC can recover from saved offsets
    </div>
  </div>
</div>

<div v-click class="sc-chip teal mt-4 sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.35">
  Balance disaster recovery: keep logs long enough to recover · short enough to protect disk
</div>

<!--
<div dir="rtl" lang="fa">

یکی از فاجعه‌های رایج ⁨PostgreSQL⁩ این است: یک ⁨replication slot⁩ یتیم یا غیرفعال مانع بازیافت ⁨WAL⁩ می‌شود. فایل‌های ⁨WAL⁩ روی دیسک جمع می‌شوند تا فضا تمام شود و خود پایگاه از کار بیفتد—در حالی که ⁨CDC⁩ شاید حتی خاموش باشد.

در ⁨MySQL⁩ باید دوره‌ی نگهداری ⁨binlog⁩ را طوری تنظیم کنید که اگر کانکتور چند ساعت از دسترس خارج شد، هنوز بتواند از ⁨offset⁩ ذخیره‌شده بازیابی کند. تعادل سخت است: لاگ را آن‌قدر نگه دارید که بازیابی ممکن باشد، ولی نه آن‌قدر که دیسک را بترکانید. پایش فضای دیسک و سلامت ⁨slot⁩ اینجا حیاتی است.

</div>
-->

---
layout: default
class: sc
section: Ops
---

<div class="sc-kicker">Operations</div>

# Event Ordering &amp; Handling Deletes

<div class="sc-lead">Commit order is sacred at the source · downstream concurrency can scramble it</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.8rem">
    <div class="sc-chip gold" style="font-size:0.65rem">Ordering hazards</div>
    <div class="mt-3 muted" style="font-size:0.88rem; line-height:1.45">
      Kafka key partitioning or concurrent worker pools can reorder arrival
    </div>
    <div class="mt-3" style="color:#a7f3d0; font-size:0.85rem; font-weight:700">
      Fix: idempotency with LSN / timestamps
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.8rem">
    <div class="sc-chip teal" style="font-size:0.65rem">Deletes policy</div>
    <div class="mt-3" style="font-size:0.85rem; line-height:1.5; color:#d5e0ee">
      <div>• Hard delete downstream</div>
      <div>• Soft-delete flag</div>
      <div>• Kafka tombstone (null payload for compaction)</div>
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

ترتیب ⁨commit⁩ در پایگاه حفظ می‌شود، اما پایین‌دست می‌تواند آن را به هم بزند: پارتیشن‌بندی روی کلید در ⁨Kafka⁩ یا استخرهای همزمان ⁨worker⁩ ممکن است ترتیب رسیدن پیام‌ها را عوض کند. راه‌حل این است که مصرف‌کننده‌ها با ⁨LSN⁩ یا ⁨timestamp⁩ ⁨idempotent⁩ باشند و ترتیب را خودشان بررسی کنند.

برای حذف هم باید سیاست روشن داشته باشید: آیا پایین‌دست واقعاً ⁨hard delete⁩ می‌کند؟ یا پرچم ⁨soft-delete⁩ می‌زند؟ یا از ⁨tombstone⁩های ⁨Kafka⁩ با ⁨payload⁩ تهی برای ⁨log compaction⁩ استفاده می‌کنید؟ بدون قرارداد صریح حذف، مدل‌های خواندن دیر یا زود منحرف می‌شوند.

</div>
-->

---
layout: default
class: sc
section: Ops
---

<div class="sc-kicker">Operations</div>

# Schema Evolution, Security &amp; Privacy

<div class="sc-lead">Compatible changes · least privilege · mask PII by default</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.85rem">
    <div class="sc-chip gold" style="font-size:0.65rem">Schema evolution</div>
    <div class="mt-3 muted" style="font-size:0.88rem; line-height:1.45">
      Adding, dropping, or renaming columns ripples to every sink
    </div>
    <div class="mt-3" style="color:#fde68a; font-size:0.85rem; line-height:1.4">
      Prefer backward-compatible changes · version with Schema Registry
    </div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.16s; padding:0.85rem">
    <div class="sc-chip bad" style="font-size:0.65rem">Security &amp; compliance</div>
    <div class="mt-3" style="font-size:0.85rem; line-height:1.5; color:#d5e0ee">
      <div>• Least-privilege DB credentials</div>
      <div>• Column masking / exclusion (PII, passwords)</div>
      <div>• Encryption in transit</div>
      <div>• GDPR / CCPA retention on streams</div>
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

تغییر شما—اضافه، حذف یا تغییرنام ستون—روی همه‌ی مصرف‌کننده‌های پایین‌دست اثر می‌گذارد. بهتر است تغییرات ⁨backward-compatible⁩ بدهید و با ⁨Schema Registry⁩ نسخه‌بندی کنید تا شکست ناگهانی در ⁨sink⁩ کمتر شود.

از نظر امنیت و حریم خصوصی: ⁨CDC⁩ به‌صورت پیش‌فرض تقریباً همه‌چیز را می‌گیرد. اگر ⁨masking⁩ ستون نداشته باشید، ممکن است کارت اعتباری، رمز هش‌شده، یا داده‌ی خصوصی کاربر وارد جریان شود. حداقل دسترسی پایگاه، حذف یا ماسک ستون‌های حساس، رمزنگاری در مسیر، و قوانین نگهداری ⁨GDPR/CCPA⁩ روی جریان تغییرات الزامی‌اند—نه اختیاری.

</div>
-->

---
layout: default
class: sc
section: Practices
---

<div class="sc-kicker">Production Checklist</div>

# Best Practices Checklist

<div class="sc-lead">CDC is powerful · operational hygiene is mandatory</div>

<div class="mt-2" style="display:grid; gap:0.4rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.55rem 0.85rem; display:flex; gap:0.7rem; align-items:center">
    <span style="color:#a7f3d0; font-weight:800">☐</span>
    <span style="font-size:0.9rem">Default to log-based CDC for high-throughput OLTP</span>
  </div>
  <div class="sc-card sc-in" style="--d:.1s; padding:0.55rem 0.85rem; display:flex; gap:0.7rem; align-items:center">
    <span style="color:#a7f3d0; font-weight:800">☐</span>
    <span style="font-size:0.9rem">Transactional Outbox for business-level events</span>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.55rem 0.85rem; display:flex; gap:0.7rem; align-items:center">
    <span style="color:#a7f3d0; font-weight:800">☐</span>
    <span style="font-size:0.9rem">Strictly idempotent downstream consumers</span>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.55rem 0.85rem; display:flex; gap:0.7rem; align-items:center">
    <span style="color:#a7f3d0; font-weight:800">☐</span>
    <span style="font-size:0.9rem">Whitelist tables · mask sensitive columns</span>
  </div>
  <div class="sc-card sc-in" style="--d:.22s; padding:0.55rem 0.85rem; display:flex; gap:0.7rem; align-items:center">
    <span style="color:#a7f3d0; font-weight:800">☐</span>
    <span style="font-size:0.9rem">Monitor slots, WAL disk, and connector lag</span>
  </div>
  <div class="sc-card sc-in" style="--d:.26s; padding:0.55rem 0.85rem; display:flex; gap:0.7rem; align-items:center">
    <span style="color:#a7f3d0; font-weight:800">☐</span>
    <span style="font-size:0.9rem">Explicit tombstone / delete conventions</span>
  </div>
  <div class="sc-card sc-in" style="--d:.3s; padding:0.55rem 0.85rem; display:flex; gap:0.7rem; align-items:center">
    <span style="color:#a7f3d0; font-weight:800">☐</span>
    <span style="font-size:0.9rem">Test restart, replay, and snapshot failures before prod</span>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

چک‌لیست مهندسی را یکی‌یکی مرور کنیم. برای ⁨OLTP⁩ پرترافیک، پیش‌فرض را ⁨log-based CDC⁩ بگذارید. برای رویدادهای سطح کسب‌وکار از ⁨Transactional Outbox⁩ استفاده کنید. مصرف‌کننده‌ها را اکیداً ⁨idempotent⁩ طراحی کنید. فقط جدول‌های لازم را سفید کنید و ستون‌های حساس را ماسک کنید. ⁨replication slot⁩، فضای دیسک ⁨WAL⁩ و ⁨lag⁩ کانکتور را پایش کنید. قرارداد حذف و ⁨tombstone⁩ را صریح بنویسید. و قبل از پروداکشن، ری‌استارت، ⁨replay⁩ و شکست ⁨snapshot⁩ را تمرین کنید.

⁨CDC⁩ الگوی قدرتمندی است، اما بدون بهداشت عملیاتی بالغ، خودش به منبع ناپایداری تبدیل می‌شود. حالا جمع‌بندی نهایی.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">Key Takeaways</div>
<h1 style="font-size:1.35rem">Summary &amp; Architectural Wrap-Up</h1>
<div class="sc-lead">From static tables to live change streams — without dual writes</div>

<div class="sc-grid-2 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.75rem">
    <div class="sc-chip teal" style="font-size:0.65rem">Streaming DB</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.88rem; line-height:1.4">CDC turns static databases into live streaming event logs</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.75rem">
    <div class="sc-chip gold" style="font-size:0.65rem">Sync without dual writes</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.88rem; line-height:1.4">Cache invalidation · search indexing · real-time analytics</div>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:0.75rem">
    <div class="sc-chip good" style="font-size:0.65rem">Outbox bridge</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.88rem; line-height:1.4">Bridges raw mutations to rich domain events safely</div>
  </div>
  <div class="sc-card sc-in" style="--d:.32s; padding:0.75rem">
    <div class="sc-chip" style="font-size:0.65rem">Ops maturity</div>
    <div class="mt-2" style="color:#eaf0f8; font-size:0.88rem; line-height:1.4">Lag · slots · retention · schema · privacy — treat as first-class</div>
  </div>
</div>

<div class="mt-4 flex gap-3 flex-wrap justify-center">
  <span class="sc-chip teal" style="font-size:0.72rem">Q&amp;A welcome</span>
  <span class="sc-chip gold" style="font-size:0.72rem">Share Debezium / Kafka stories</span>
  <span class="sc-chip good" style="font-size:0.72rem">Comments &amp; feedback</span>
</div>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی: ⁨CDC⁩ پایگاه ایستا را به یک لاگ رویداد زنده تبدیل می‌کند. با آن می‌توانید ⁨cache⁩ را باطل کنید، ایندکس جستجو را تازه نگه دارید، و تحلیل لحظه‌ای بسازید—بدون ⁨dual-write⁩ خطرناک. ⁨Outbox⁩ فاصله‌ی بین جهش خام جدول و رویداد غنی دامنه را پل می‌زند. و موفقیت واقعی در پروداکشن به بلوغ عملیاتی بستگی دارد: ⁨lag⁩، ⁨slot⁩، نگهداری لاگ، شما، و حریم خصوصی.

از همراهی‌تان ممنونم. اگر با ⁨Debezium⁩، ⁨Kafka Connect⁩ یا ⁨Outbox⁩ تجربه دارید، در نظرات بنویسید—کجا خوب کار کرد و کجا غافلگیرتان کرد. سؤال و بازخوردتان برای بهتر شدن جلسه‌های بعدی خیلی ارزشمند است. تا ویدیوی بعد مراقب سیستم‌هایتان باشید.

</div>
-->
