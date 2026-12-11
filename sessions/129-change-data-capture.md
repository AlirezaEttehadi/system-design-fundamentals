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

سلام، خوش اومدید به جلسه‌ی صد و بیست‌ونهم از مجموعه‌ی <bdi dir="ltr">System Design Fundamentals</bdi>. موضوع این ویدیو <bdi dir="ltr">Change Data Capture</bdi>، یا همون <bdi dir="ltr">CDC</bdi>، هست. چطور تغییرات پایگاه داده رو به‌صورت جریان زنده بگیریم، نه با <bdi dir="ltr">polling</bdi> دسته‌ای و سنگین.

تو سیستم‌های واقعی، پایگاه داده تنها نیست. هر چیزی که تو پایگاه اصلی نوشته می‌شه، باید تو موتور جستجو، <bdi dir="ltr">cache</bdi>، انبار داده، و سرویس‌های پایین‌دستی هم بازتاب پیدا کنه. روش قدیمی این بود که هر چند دقیقه یا هر چند ساعت دوباره جدول رو پرس‌وجو کنیم. روش مدرن اینه که از لاگ <bdi dir="ltr">commit</bdi> پایگاه استفاده کنیم و تغییرات رو مثل یه جریان رویداد پخش کنیم. بدون اینکه مسیر نوشتن اپلیکیشن رو شلوغ کنیم یا بیفتیم تو دام <bdi dir="ltr">dual-write</bdi>.

تو حدود دوازده تا پانزده دقیقه‌ی آینده سه رویکرد <bdi dir="ltr">CDC</bdi>، آناتومی رویداد، <bdi dir="ltr">Outbox</bdi>، <bdi dir="ltr">Debezium</bdi>، و چالش‌های عملیاتی رو مرور می‌کنیم. شروع کنیم از خود مشکل.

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

پایگاه تراکنشی معمولاً <bdi dir="ltr">source of truth</bdi> برای نوشتنه. سفارش‌ها، کاربرها، محصول‌ها. ولی پلتفرم‌های مدرن فقط با یه پایگاه زندگی نمی‌کنن. موتور جستجو مثل <bdi dir="ltr">Elasticsearch</bdi> یا <bdi dir="ltr">OpenSearch</bdi> برای جستجوی سریع لازمه. <bdi dir="ltr">Redis</bdi> برای <bdi dir="ltr">cache</bdi>. انبار داده یا <bdi dir="ltr">lakehouse</bdi> برای تحلیل. موتور تشخیص تقلب برای تصمیم لحظه‌ای. و سرویس‌های پایین‌دستی که هر کدوم مدل خواندن خودشون رو می‌خوان.

پس مسئله این نیست که «داده کجا نوشته بشه؟». مسئله اینه که همون داده چطور بلافاصله و قابل‌اعتماد به این سیستم‌های جانبی برسه، بدون اینکه مسیر نوشتن اصلی رو خراب کنیم. حالا ببینیم روش قدیمی <bdi dir="ltr">batch querying</bdi> چرا دردسر می‌سازه.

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

روش سنتی اینه. یه جاب زمان‌بندی‌شده هر چند دقیقه یا هر چند ساعت میاد و می‌پرسه «از آخرین <bdi dir="ltr">poll</bdi> تا حالا چه ردیف‌هایی <bdi dir="ltr">updated_at</bdi>شون عوض شده؟» بعد همون تفاضل رو می‌فرسته به جستجو و <bdi dir="ltr">cache</bdi> و بقیه‌ی سیستم‌ها.

سه تا درد عملیاتی بزرگ داره. اول، تأخیر بالا. بین دو تا <bdi dir="ltr">poll</bdi>، نماهای بیرونی کهنه می‌مونن. دوم، اسکن تکراری و گرون روی پایگاه عملیاتی. وقتی جدول به میلیون‌ها ردیف برسه، همین پرس‌وجوهای دوره‌ای فشار جدی می‌ذارن. سوم، شکست شکننده. اگه جاب وسط کار بمیره، معلوم نیست کدوم بخش همگام شده و کدوم نه. حالا ببینیم <bdi dir="ltr">CDC</bdi> اصلاً چیه.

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

<bdi dir="ltr">Change Data Capture</bdi> یعنی گرفتن تغییرات سطح ردیف که تو پایگاه <bdi dir="ltr">commit</bdi> شدن و تبدیلشون به رویدادهای قابل‌مصرف. اپلیکیشن مثل همیشه تو پایگاه اصلی می‌نویسه. پایگاه <bdi dir="ltr">source of truth</bdi> می‌مونه. مکانیزم <bdi dir="ltr">CDC</bdi> تغییرات <bdi dir="ltr">commit</bdi>شده رو می‌گیره و به یه جریان یا <bdi dir="ltr">message broker</bdi> می‌فرسته تا پایین‌دستی‌ها به‌روز بشن.

اصل مهم اینه. همگام‌سازی از مسیر نوشتن اپلیکیشن جدا می‌شه. دیگه لازم نیست کد اپلیکیشن برای هر <bdi dir="ltr">sink</bdi> یه <bdi dir="ltr">poll</bdi> یا یه انتشار دستی اضافه کنه. <bdi dir="ltr">CDC</bdi> به‌صورت غیرفعال تغییرات رو می‌گیره و پخش می‌کنه. اسلاید بعد آناتومی خودِ رویداد رو می‌بینیم.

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

یه رویداد <bdi dir="ltr">CDC</bdi> معمولاً چند بخش داره. عملیات. <bdi dir="ltr">c</bdi> برای <bdi dir="ltr">insert</bdi>، <bdi dir="ltr">u</bdi> برای <bdi dir="ltr">update</bdi>، <bdi dir="ltr">d</bdi> برای <bdi dir="ltr">delete</bdi>. متادیتای منبع. نام جدول، زمان <bdi dir="ltr">commit</bdi>، موقعیت تو لاگ مثل <bdi dir="ltr">WAL LSN</bdi> یا <bdi dir="ltr">binlog offset</bdi>، و زمینه‌ی تراکنش. و مهم‌تر از همه، وضعیت ردیف. کلید اصلی، تصویر <bdi dir="ltr">before</bdi> قبل از تغییر، و تصویر <bdi dir="ltr">after</bdi> بعد از تغییر.

چرا اینا مهمن؟ چون پایین‌دستی با <bdi dir="ltr">before/after</bdi> می‌تونه حالت رو بازسازی کنه، و با <bdi dir="ltr">LSN</bdi> یا <bdi dir="ltr">offset</bdi> می‌تونه <bdi dir="ltr">idempotent</bdi> بمونه و بعد از کرش از جای درست ادامه بده. بدون موقعیت لاگ، بازیابی و جلوگیری از دوباره‌کاری سخت می‌شه. حالا جریان چهارمرحله‌ای <bdi dir="ltr">CDC</bdi> رو ببینیم.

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

جریان سطح‌بالای <bdi dir="ltr">CDC</bdi> چهار مرحله داره. اول <bdi dir="ltr">Capture</bdi>. تغییرات <bdi dir="ltr">commit</bdi>شده رو تو مبدأ می‌گیره. دوم <bdi dir="ltr">Build Events</bdi>. فرمت خاص پایگاه رو به رویداد استاندارد با شمای مشخص تبدیل می‌کنه. سوم <bdi dir="ltr">Publish</bdi>. رویداد رو به صف بادوام مثل یه <bdi dir="ltr">topic</bdi> تو <bdi dir="ltr">Apache Kafka</bdi> می‌فرسته. چهارم <bdi dir="ltr">Consume</bdi>. مصرف‌کننده‌ها رویداد رو می‌خونن و مدل خواندن محلی‌شون رو به‌روز می‌کنن.

قانون طلایی. فقط تراکنش‌های <bdi dir="ltr">commit</bdi>شده باید بیرون برن. اگه نوشتن <bdi dir="ltr">rollback</bdi> بشه، پایین‌دستی‌ها نباید هیچ اثری ببینن. این همون مرز صحت بین لاگ پایگاه و جریان رویداده. حالا سه رویکرد پیاده‌سازی رو یکی‌یکی بررسی می‌کنیم.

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

رویکرد اول، <bdi dir="ltr">CDC</bdi> مبتنی بر <bdi dir="ltr">timestamp</bdi> هست. در واقع همون <bdi dir="ltr">polling</bdi> هوشمندتر. یه زمان آخرین همگام‌سازی نگه می‌دارید و ردیف‌هایی رو می‌خونید که <bdi dir="ltr">updated_at</bdi>شون بعد از اون زمانه، معمولاً با <bdi dir="ltr">ORDER BY updated_at ASC</bdi>.

نقطه‌قوتش سادگی مطلقه. تقریباً روی هر پایگاه <bdi dir="ltr">SQL</bdi> قدیمی کار می‌کنه، نیازی به دسترسی لاگ یا افزونه‌ی خاص نداره، و برای نمونه‌سازی عالیه. ولی این رو به‌عنوان <bdi dir="ltr">event-driven capture</bdi> واقعی حساب نکنید. هنوز <bdi dir="ltr">polling</bdi> هست. فقط برای سیستم‌های کوچیک و کم‌ریسک مناسبه که تأخیر و از دست رفتن حالت‌های میانی قابل تحمل باشه. حالا تله‌های پنهانش رو ببینیم.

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

این رویکرد تو پروداکشن تله‌های ظریف داره. <bdi dir="ltr">Hard delete</bdi> ردیف رو حذف می‌کنه. دیگه چیزی برای <bdi dir="ltr">poll</bdi> نیست، مگر <bdi dir="ltr">soft-delete</bdi> داشته باشید. اگه بین دو تا <bdi dir="ltr">poll</bdi> یه ردیف سه بار عوض بشه، فقط حالت نهایی دیده می‌شه و به‌روزرسانی‌های میانی از بین می‌رن.

بدون ایندکس مناسب روی <bdi dir="ltr">updated_at</bdi>، پرس‌وجو به اسکن خیلی بدِ جدول تبدیل می‌شه. هم‌زمانی میلی‌ثانیه‌ای یا <bdi dir="ltr">clock skew</bdi> باعث از دست رفتن یا تکرار می‌شه. و بدتر از همه، اگه اپلیکیشن یادش بره <bdi dir="ltr">updated_at</bdi> رو به‌روز کنه، تغییر بی‌صدا از پنجره‌ی همگام‌سازی می‌افته. برای همین برای سیستم‌های جدی معمولاً می‌ریم سراغ رویکردهای قوی‌تر.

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

رویکرد دوم، <bdi dir="ltr">trigger-based CDC</bdi> هست. روی جدول، <bdi dir="ltr">trigger</bdi>های <bdi dir="ltr">AFTER INSERT OR UPDATE OR DELETE</bdi> می‌ذارید که قبل و بعد و حذف رو تو جدول <bdi dir="ltr">audit_log</bdi> یا <bdi dir="ltr">outbox</bdi> بنویسن.

مزیتش وفاداری کامله. تصویر قبل و بعد و <bdi dir="ltr">hard delete</bdi> رو بومی می‌گیره و می‌تونید برای هر جدول سفارشی کنید. ولی هزینه جدیِ. <bdi dir="ltr">trigger</bdi> هم‌زمان داخل تراکنش نوشتن کاربر اجرا می‌شه، پس روی <bdi dir="ltr">OLTP</bdi> پرترافیک تأخیر نوشتن رو بالا می‌بره. ضمن اینکه با هر تغییر شمای جدول، اسکریپت‌های <bdi dir="ltr">trigger</bdi> شکننده می‌شن و نگهداری‌شون دردسر داره. برای تولید تو مقیاس بالا معمولاً رویکرد سوم رو ترجیح می‌دیم.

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

رویکرد سوم، <bdi dir="ltr">log-based CDC</bdi>، استاندارد تولید مدرنه. پایگاه برای بازیابی از خرابی خودش لاگ تراکنش می‌نویسه. <bdi dir="ltr">WAL</bdi> تو <bdi dir="ltr">PostgreSQL</bdi>، <bdi dir="ltr">binlog</bdi> تو <bdi dir="ltr">MySQL</bdi>، <bdi dir="ltr">oplog</bdi> تو <bdi dir="ltr">MongoDB</bdi>، و جدول‌های <bdi dir="ltr">CDC</bdi> تو <bdi dir="ltr">SQL Server</bdi>. کانکتور <bdi dir="ltr">CDC</bdi> این لاگ رو به‌صورت ناهمزمان دنبال می‌کنه و تراکنش کلاینت رو معطل نمی‌کنه.

مزایا روشنن. جریمه‌ی نوشتن ناچیز، حفظ ترتیب دقیق <bdi dir="ltr">commit</bdi>، گرفتن حالت‌های میانی، و بازیابی از روی <bdi dir="ltr">LSN</bdi> ذخیره‌شده بعد از کرش. پایگاه از قبل این لاگ رو می‌سازه. <bdi dir="ltr">CDC</bdi> فقط بهش انشعاب می‌زنه. اسلاید بعد هر سه رویکرد رو تو یه جدول مقایسه می‌کنیم.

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

اگه بخوایم جمع کنیم. <bdi dir="ltr">timestamp</bdi> راه‌اندازی آسون داره ولی بدهی پرس‌وجو و از دست رفتن حذف سخت و حالت میانی رو می‌پذیره. <bdi dir="ltr">trigger</bdi> وفاداری بالا می‌ده ولی مستقیم روی تأخیر نوشتن <bdi dir="ltr">OLTP</bdi> اثر می‌ذاره و نگهداری‌ش سخته. <bdi dir="ltr">log-based</bdi> کمترین اثر رو روی نوشتن داره، حذف و حالت‌های میانی رو حفظ می‌کنه، ولی باید زیرساخت لاگ، <bdi dir="ltr">slot</bdi>، نگهداری و کانکتور رو اداره کنید.

معمار باید بر اساس محدودیت عملیاتی انتخاب کنه. اگه سیستم کوچیک و کم‌ریسکه، <bdi dir="ltr">timestamp</bdi> کافیه. اگه به fidelity کامل داخل پایگاه نیاز دارید، <bdi dir="ltr">trigger</bdi>. برای <bdi dir="ltr">OLTP</bdi> پرترافیک، معمولاً <bdi dir="ltr">log-based</bdi> استاندارده. حالا مفاهیم نزدیک ولی متفاوت رو از هم جدا کنیم.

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

این‌جا خیلی‌ها قاطی می‌کنن. <bdi dir="ltr">CDC</bdi> تغییر سطح ردیف پایگاهه. ردیف ۴۲ جدول <bdi dir="ltr">customers</bdi> آدرسش عوض شد. <bdi dir="ltr">Domain Event</bdi> واقعیت سطح کسب‌وکاره که کد اپلیکیشن منتشر می‌کنه. <bdi dir="ltr">CustomerAddressChanged</bdi> یا <bdi dir="ltr">OrderPlaced</bdi>. <bdi dir="ltr">Event Sourcing</bdi> الگوی معماریه که جریان رویداد <bdi dir="ltr">append-only</bdi> خودش <bdi dir="ltr">source of truth</bdi> اصلی می‌شه و جدول وضعیت فعلی رو جایگزین می‌کنه.

مثال روشن. یه <bdi dir="ltr">checkout</bdi> ممکنه چهار تا جدول رو تو یه تراکنش عوض کنه. <bdi dir="ltr">CDC</bdi> چهار تا تغییر جدول رو می‌بینه. در حالی که یه رویداد دامنه می‌تونه نیت واحد کسب‌وکار رو بیان کنه. هر سه مفیدن، ولی یکی نیستن. حالا ببینیم چطور <bdi dir="ltr">Outbox</bdi> شکاف <bdi dir="ltr">dual-write</bdi> رو با <bdi dir="ltr">CDC</bdi> می‌بنده.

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

مسئله‌ی کلاسیک <bdi dir="ltr">dual-write</bdi> اینه. اپلیکیشن تو پایگاه می‌نویسه، بعد می‌خواد به <bdi dir="ltr">Kafka</bdi> هم منتشر کنه. اگه شبکه قطع بشه یا <bdi dir="ltr">timeout</bdi> بخوره، یکی موفق می‌شه و دیگری نه. ناسازگاری.

الگوی <bdi dir="ltr">Transactional Outbox</bdi> این شکاف رو می‌بنده. تو یه تراکنش <bdi dir="ltr">ACID</bdi>، هم داده‌ی کسب‌وکار رو تو <bdi dir="ltr">orders</bdi> می‌نویسید و هم رویداد رو تو <bdi dir="ltr">outbox_events</bdi>. بعد کانکتور <bdi dir="ltr">CDC</bdi> فقط جدول <bdi dir="ltr">outbox</bdi> رو می‌خونه و رویدادهای دامنه رو امن به <bdi dir="ltr">Kafka</bdi> می‌فرسته. بدون <bdi dir="ltr">two-phase commit</bdi>، وضعیت پایگاه و رویدادهای منتشرشده هم‌راستا می‌مونن. این ترکیب یکی از قوی‌ترین الگوهای معماری مدرنه.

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

دو تا کاربرد خیلی رایج. برای ایندکس جستجو. <bdi dir="ltr">PostgreSQL</bdi> به <bdi dir="ltr">Debezium</bdi>، بعد <bdi dir="ltr">Kafka</bdi>، بعد مصرف‌کننده‌ای که <bdi dir="ltr">Elasticsearch</bdi> رو به‌روز می‌کنه. ایندکس سریع تازه می‌مونه، بدون اینکه تأخیر خوشه‌ی جستجو روی درخواست کاربر بشینه.

برای انبار داده و <bdi dir="ltr">lakehouse</bdi>. تغییرات <bdi dir="ltr">OLTP</bdi> به‌صورت پیوسته می‌رن به <bdi dir="ltr">Snowflake</bdi>، <bdi dir="ltr">BigQuery</bdi> یا <bdi dir="ltr">Databricks</bdi>. نماهای تحلیلی تقریباً زیر دقیقه‌ای تازه می‌مونن و دیگه لازم نیست شب‌ها <bdi dir="ltr">ETL</bdi> سنگین روی کلاستر تراکنشی اصلی اجرا کنید. موتور جستجو و انبار تازه می‌مونن، بدون فشار تحلیلی روی پایگاه عملیاتی.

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

برای <bdi dir="ltr">cache</bdi>، <bdi dir="ltr">CDC</bdi> تغییرات ردیف رو به یه <bdi dir="ltr">worker</bdi> باطل‌ساز می‌فرسته و کلیدها رو از <bdi dir="ltr">Redis</bdi> یا <bdi dir="ltr">Memcached</bdi> بیرون می‌ندازه. باطل‌سازی معمولاً امن‌تر از به‌روزرسانی مشتاقانه‌ی <bdi dir="ltr">cache</bdi> هست، چون ریسک حالت کهنه و ناسازگار رو کمتر می‌کنه.

برای مدل خواندن مایکروسرویس‌ها هم سرویس <bdi dir="ltr">A</bdi> رویدادهای <bdi dir="ltr">CDC</bdi> می‌ده و سرویس <bdi dir="ltr">B</bdi> یه نمای محلی بهینه‌شده می‌سازه. ولی هشدار مهم. اگه ساختار خام جدول پایگاه رو بین سرویس‌های مستقل به اشتراک بذارید، <bdi dir="ltr">encapsulation</bdi> می‌شکنه. مگر اینکه با قرارداد پایدار <bdi dir="ltr">outbox</bdi> این مرز رو مدیریت کنید. حالا می‌ریم سراغ ابزارهای رایج تولید.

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

<bdi dir="ltr">Debezium</bdi> روی <bdi dir="ltr">Kafka Connect</bdi> می‌شینه و لاگ پایگاه رو دنبال می‌کنه. تنظیماتی مثل <bdi dir="ltr">topic.prefix</bdi> فضای نام رو جدا می‌کنه، <bdi dir="ltr">table.include.list</bdi> فقط جدول‌های لازم رو سفید می‌کنه، <bdi dir="ltr">offset</bdi> مختصات <bdi dir="ltr">binlog</bdi> رو نگه می‌داره، و تاریخچه‌ی شما تغییرات مهاجرت جدول رو پیگیری می‌کنه.

جریان ساده‌ست. لاگ پایگاه به موتور <bdi dir="ltr">Debezium</bdi>، بعد <bdi dir="ltr">Avro</bdi> یا <bdi dir="ltr">JSON</bdi> به <bdi dir="ltr">topic</bdi>های <bdi dir="ltr">Kafka</bdi>. مهم اینه که <bdi dir="ltr">Kafka Connect</bdi> <bdi dir="ltr">offset</bdi> رو پایدار نگه می‌داره. پس اگه کانکتور ری‌استارت بشه، از جای درست ادامه می‌ده و مصرف‌کننده‌ها بدون از دست رفتن داده می‌تونن از سر بگیرن. حالا چالش‌های عملیاتی واقعی رو باز می‌کنیم.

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

دو تا گلوگاه عملیاتی مهم. اول، <bdi dir="ltr">initial snapshot</bdi>. وقتی می‌خواید جدول‌های عظیم تاریخی رو برای پایین‌دستی‌ها بذر اولیه بزنید، مثلاً صدها میلیون ردیف، باید مراقب حافظه‌ی پایگاه و قفل جدول باشید. اگه بی‌احتیاط <bdi dir="ltr">backfill</bdi> کنید، هم پایگاه و هم مصرف‌کننده‌های پایین‌دستی زیر فشار می‌ترکن.

دوم، پایش <bdi dir="ltr">replication lag</bdi>. فاصله‌ی کانکتور از موقعیت فعلی <bdi dir="ltr">WAL/binlog</bdi>، سن قدیمی‌ترین رویداد پردازش‌نشده، <bdi dir="ltr">consumer lag</bdi> روی <bdi dir="ltr">topic</bdi>های <bdi dir="ltr">Kafka</bdi>، نرخ خطای <bdi dir="ltr">sink</bdi>، و حجم <bdi dir="ltr">Dead-Letter Queue</bdi>. بدون این متریک‌ها، دیر می‌فهمید سیستم عقب افتاده. اسلاید بعد می‌ره سراغ نگهداری لاگ و خطر پر شدن دیسک.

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

یکی از فاجعه‌های رایج <bdi dir="ltr">PostgreSQL</bdi> اینه. یه <bdi dir="ltr">replication slot</bdi> یتیم یا غیرفعال مانع بازیافت <bdi dir="ltr">WAL</bdi> می‌شه. فایل‌های <bdi dir="ltr">WAL</bdi> روی دیسک جمع می‌شن تا فضا تموم بشه و خود پایگاه از کار بیفته. در حالی که <bdi dir="ltr">CDC</bdi> شاید حتی خاموش باشه.

تو <bdi dir="ltr">MySQL</bdi> باید دوره‌ی نگهداری <bdi dir="ltr">binlog</bdi> رو طوری تنظیم کنید که اگه کانکتور چند ساعت از دسترس خارج شد، هنوز بتونه از <bdi dir="ltr">offset</bdi> ذخیره‌شده بازیابی کنه. تعادل سخته. لاگ رو اون‌قدر نگه دارید که بازیابی ممکن باشه، ولی نه اون‌قدر که دیسک رو بترکونید. پایش فضای دیسک و سلامت <bdi dir="ltr">slot</bdi> این‌جا حیاتیه.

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

ترتیب <bdi dir="ltr">commit</bdi> تو پایگاه حفظ می‌شه، ولی پایین‌دست می‌تونه اون رو به هم بزنه. پارتیشن‌بندی روی کلید تو <bdi dir="ltr">Kafka</bdi> یا استخرهای همزمان <bdi dir="ltr">worker</bdi> ممکنه ترتیب رسیدن پیام‌ها رو عوض کنه. راه‌حل اینه که مصرف‌کننده‌ها با <bdi dir="ltr">LSN</bdi> یا <bdi dir="ltr">timestamp</bdi> <bdi dir="ltr">idempotent</bdi> باشن و ترتیب رو خودشون بررسی کنن.

برای حذف هم باید سیاست روشن داشته باشید. آیا پایین‌دست واقعاً <bdi dir="ltr">hard delete</bdi> می‌کنه؟ یا پرچم <bdi dir="ltr">soft-delete</bdi> می‌زنه؟ یا از <bdi dir="ltr">tombstone</bdi>های <bdi dir="ltr">Kafka</bdi> با <bdi dir="ltr">payload</bdi> تهی برای <bdi dir="ltr">log compaction</bdi> استفاده می‌کنید؟ بدون قرارداد صریح حذف، مدل‌های خواندن دیر یا زود منحرف می‌شن.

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

تغییر شما، اضافه، حذف یا تغییرنام ستون، روی همه‌ی مصرف‌کننده‌های پایین‌دست اثر می‌ذاره. بهتره تغییرات <bdi dir="ltr">backward-compatible</bdi> بدید و با <bdi dir="ltr">Schema Registry</bdi> نسخه‌بندی کنید تا شکست ناگهانی تو <bdi dir="ltr">sink</bdi> کمتر بشه.

از نظر امنیت و حریم خصوصی، <bdi dir="ltr">CDC</bdi> به‌صورت پیش‌فرض تقریباً همه‌چیز رو می‌گیره. اگه <bdi dir="ltr">masking</bdi> ستون نداشته باشید، ممکنه کارت اعتباری، رمز هش‌شده، یا داده‌ی خصوصی کاربر وارد جریان بشه. حداقل دسترسی پایگاه، حذف یا ماسک ستون‌های حساس، رمزنگاری تو مسیر، و قوانین نگهداری <bdi dir="ltr">GDPR/CCPA</bdi> روی جریان تغییرات الزامی‌ان. اختیاری نیستن.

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

چک‌لیست مهندسی رو یکی‌یکی مرور کنیم. برای <bdi dir="ltr">OLTP</bdi> پرترافیک، پیش‌فرض رو <bdi dir="ltr">log-based CDC</bdi> بذارید. برای رویدادهای سطح کسب‌وکار از <bdi dir="ltr">Transactional Outbox</bdi> استفاده کنید. مصرف‌کننده‌ها رو اکیداً <bdi dir="ltr">idempotent</bdi> طراحی کنید. فقط جدول‌های لازم رو سفید کنید و ستون‌های حساس رو ماسک کنید. <bdi dir="ltr">replication slot</bdi>، فضای دیسک <bdi dir="ltr">WAL</bdi> و <bdi dir="ltr">lag</bdi> کانکتور رو پایش کنید. قرارداد حذف و <bdi dir="ltr">tombstone</bdi> رو صریح بنویسید. و قبل از پروداکشن، ری‌استارت، <bdi dir="ltr">replay</bdi> و شکست <bdi dir="ltr">snapshot</bdi> رو تمرین کنید.

<bdi dir="ltr">CDC</bdi> الگوی قوی‌ایه، ولی بدون بهداشت عملیاتی بالغ، خودش به منبع ناپایداری تبدیل می‌شه. حالا جمع‌بندی نهایی.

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

جمع کنیم. <bdi dir="ltr">CDC</bdi> پایگاه ایستا رو به یه لاگ رویداد زنده تبدیل می‌کنه. باهاش می‌تونید <bdi dir="ltr">cache</bdi> رو باطل کنید، ایندکس جستجو رو تازه نگه دارید، و تحلیل لحظه‌ای بسازید. بدون <bdi dir="ltr">dual-write</bdi> خطرناک. <bdi dir="ltr">Outbox</bdi> فاصله‌ی بین جهش خام جدول و رویداد غنی دامنه رو پل می‌زنه. و موفقیت واقعی تو پروداکشن به بلوغ عملیاتی بستگی داره. <bdi dir="ltr">lag</bdi>، <bdi dir="ltr">slot</bdi>، نگهداری لاگ، شما، و حریم خصوصی.

ممنون که همراه بودید. اگه با <bdi dir="ltr">Debezium</bdi>، <bdi dir="ltr">Kafka Connect</bdi> یا <bdi dir="ltr">Outbox</bdi> تجربه دارید، تو کامنت‌ها بنویسید. کجا خوب کار کرد و کجا غافلگیرتون کرد. سؤال و بازخوردتون برای بهتر شدن جلسه‌های بعدی خیلی به درد می‌خوره. تا ویدیوی بعد مراقب سیستم‌هاتون باشید.

</div>
-->
