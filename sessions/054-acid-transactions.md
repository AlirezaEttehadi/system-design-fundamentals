---
theme: default
title: ACID Transactions
info: |
  ACID Transactions — System Design Fundamentals, Session 54.
  A Persian-narrated educational video covering why transactions exist,
  the ACID properties (Atomicity, Consistency, Isolation, Durability),
  concurrency anomalies (dirty read, non-repeatable read, phantom read,
  lost update), ANSI SQL isolation levels, pessimistic locking and deadlocks,
  MVCC, Write-Ahead Logging, ACID cost mitigations, distributed transactions
  with Two-Phase Commit and the Saga pattern, ACID vs BASE, and a workload
  decision matrix.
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
  ogTitle: ACID Transactions
  ogDescription: Foundations of Database Reliability and Concurrency Control
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 54</div>
<h1 style="font-size: 2.55rem; line-height: 1.05">ACID<br><span style="color:#99f6e4">Transactions</span></h1>
<div class="mt-3 text-base muted leading-snug">Foundations of Database Reliability and Concurrency Control</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip teal" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Atomicity</span>
<span class="sc-chip gold" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Consistency</span>
<span class="sc-chip" style="font-size: 0.68rem; padding: 0.12rem 0.5rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">Isolation</span>
<span class="sc-chip good" style="font-size: 0.68rem; padding: 0.12rem 0.5rem">Durability</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 280" class="sc-svg">
<g class="sc-in" style="--d:.06s">
<circle cx="70" cy="70" r="28" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="70" y="75" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800">Op 1</text>
<circle cx="150" cy="50" r="28" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="1.6" />
<text x="150" y="55" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">Op 2</text>
<circle cx="230" cy="70" r="28" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="1.6" />
<text x="230" y="75" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="800">Op 3</text>
</g>
<g class="sc-in" style="--d:.18s">
<ScArrow :x1="70" :y1="98" :x2="150" :y2="150" color="#5eead4" :width="1.6" dashed />
<ScArrow :x1="150" :y1="78" :x2="180" :y2="150" color="#5eead4" :width="1.6" dashed />
<ScArrow :x1="230" :y1="98" :x2="210" :y2="150" color="#5eead4" :width="1.6" dashed />
</g>
<g class="sc-in" style="--d:.28s">
<rect x="90" y="150" width="200" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
<text x="190" y="180" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">Atomic Commit</text>
<text x="190" y="202" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">single unit of work</text>
</g>
<g class="sc-in" style="--d:.4s">
<rect x="40" y="240" width="380" height="28" rx="8" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="230" y="258" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px" font-weight="600">Concurrent ops · one safe boundary</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام، خوش اومدید به جلسه‌ی پنجاه‌وچهارم. امروز ACID Transactions: پایه‌ی قابل اعتماد بودن دیتابیس و کنترل همزمانی.

روی اسلاید چند تا عملیات همزمان رو می‌بینید که توی یه مرز commit اتمیک جمع می‌شن. ایده‌ی اصلی اینه که چند تا خوندن و نوشتن رو یه واحد کار بدونیم، نه یه مشت دستور پراکنده. بدون این قرارداد، کرش وسط راه یا رقابت دو تا درخواست می‌تونه یکپارچگی داده رو خراب کنه.

حدود دوازده تا پانزده دقیقه وقت داریم. چهار ویژگی ACID، ناهنجاری‌های همزمانی، سطح‌های isolation، WAL، و الگوهای transaction توزیع‌شده رو مرور می‌کنیم تا بدونید کجا باید سخت‌گیری کنید.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Motivation</div>

# Why We Need Transactions: The Core Problems

<div class="sc-lead" style="font-size: 0.92rem">Partial failures and races destroy integrity without safety guarantees.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card bad" style="padding: 0.65rem 0.8rem">
<div class="sc-chip bad" style="font-size: 0.62rem; padding: 0.05rem 0.4rem">Crash Midway</div>
<div class="sc-card-title mt-2" style="font-size: 1rem; color:#fecaca">Lost money</div>
<svg viewBox="0 0 340 100" class="sc-svg mt-2">
<rect x="10" y="18" width="130" height="48" rx="8" fill="rgba(251,113,133,0.15)" stroke="#fb7185" />
<text x="75" y="40" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Alice −$100</text>
<text x="75" y="56" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">applied</text>
<rect x="200" y="18" width="130" height="48" rx="8" fill="rgba(148,163,184,0.12)" stroke="#64748b" stroke-dasharray="4 3" />
<text x="265" y="40" text-anchor="middle" fill="#94a3b8" style="font-size: 12px" font-weight="700">Bob +$100</text>
<text x="265" y="56" text-anchor="middle" fill="#64748b" style="font-size: 10px">never ran</text>
<ScArrow :x1="145" :y1="42" :x2="190" :y2="42" color="#f87171" :width="2" dashed />
<text x="170" y="90" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">Server crash</text>
</svg>
</div>
<div v-click class="sc-card bad" style="padding: 0.65rem 0.8rem">
<div class="sc-chip bad" style="font-size: 0.62rem; padding: 0.05rem 0.4rem">Race Condition</div>
<div class="sc-card-title mt-2" style="font-size: 1rem; color:#fecaca">Double spend</div>
<svg viewBox="0 0 340 100" class="sc-svg mt-2">
<rect x="90" y="8" width="160" height="28" rx="7" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="170" y="27" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">Alice balance = $100</text>
<rect x="10" y="50" width="145" height="36" rx="7" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="82" y="72" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">Req A: transfer $100</text>
<rect x="185" y="50" width="145" height="36" rx="7" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="257" y="72" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">Req B: transfer $100</text>
</svg>
</div>
</div>

<div v-click class="sc-card bad mt-2" style="padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.84rem; color:#fecaca; font-weight:600">Without safety guarantees, partial failures and concurrency destroy data integrity.</div>
</div>
<!--
<div dir="rtl" lang="fa">

قبل از تعریف transaction، دو تا شکست واقعی بانکداری رو ببینید. اول: سرور وسط انتقال کرش می‌کنه. صد دلار از حساب Alice کم شده ولی به Bob نرسیده. پول گم شده. دوم: دو تا درخواست همزمان موجودی Alice رو صد دلار می‌بینن و هر دو انتقال می‌زنن. عملاً دویست دلار خرج می‌شه، در حالی که فقط صد دلار موجود بود.

اینا همون دلیل‌های نیاز به تضمین‌های ایمنی‌ان. بدون مرز اتمیک و کنترل همزمانی، یکپارچگی داده توی بار واقعی از بین می‌ره. جلوتر می‌بینیم ACID دقیقاً همین دو کلاس مشکل رو هدف می‌گیره.

</div>
-->

---
layout: default
class: sc
section: Basics
---

<div class="sc-kicker">Definition</div>

# Defining a Transaction: Unit of Work

<div class="sc-lead" style="font-size: 0.9rem"><span class="sc-mono">BEGIN</span> → statements → <span class="sc-mono">COMMIT</span> or <span class="sc-mono">ROLLBACK</span></div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem; align-items: start">
<svg viewBox="0 0 440 210" class="sc-svg">
<g class="sc-in" style="--d:.05s">
<rect x="20" y="20" width="100" height="40" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="70" y="45" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">BEGIN</text>
</g>
<ScArrow :x1="125" :y1="40" :x2="175" :y2="40" color="#94a3b8" :width="2" />
<g class="sc-in" style="--d:.12s">
<rect x="180" y="12" width="140" height="56" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="250" y="35" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800">Read / Write</text>
<text x="250" y="54" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">SQL statements</text>
</g>
<ScArrow :x1="325" :y1="40" :x2="370" :y2="40" color="#94a3b8" :width="2" />
<g class="sc-in" style="--d:.2s">
<circle cx="395" cy="40" r="16" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" />
<text x="395" y="45" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="800">?</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :points="[[395,60],[395,90],[285,90],[285,100]]" color="#34d399" :width="1.6" flow />
<ScArrow :points="[[395,60],[395,100]]" color="#f87171" :width="1.6" dashed />
<rect x="220" y="100" width="130" height="44" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="285" y="127" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">COMMIT</text>
<rect x="360" y="100" width="70" height="44" rx="10" fill="rgba(248,113,113,0.14)" stroke="#f87171" />
<text x="395" y="120" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="800">ROLL</text>
<text x="395" y="134" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="800">BACK</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<text x="285" y="170" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">permanent</text>
<text x="395" y="170" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">revert all</text>
<rect x="40" y="185" width="360" height="22" rx="7" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="220" y="200" text-anchor="middle" fill="#d5e0ee" style="font-size: 11px">ACID = Atomicity · Consistency · Isolation · Durability</text>
</g>
</svg>
<div v-click>
<pre class="sc-card" style="padding: 0.55rem 0.75rem; margin: 0; font-size: 0.68rem; line-height: 1.45; border-color: rgba(94,234,212,0.4); color:#99f6e4; overflow: hidden"><code class="sc-mono">BEGIN;
UPDATE accounts
  SET balance = balance - 100
  WHERE id = 'alice';
UPDATE accounts
  SET balance = balance + 100
  WHERE id = 'bob';
COMMIT;</code></pre>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

Transaction یه واحد کاره. با BEGIN شروع می‌شه، دستورهای خوندن و نوشتن اجرا می‌شن، و آخرش یا COMMIT همه‌چیز رو دائمی می‌کنه یا ROLLBACK همه‌ی تغییرها رو برمی‌گردونه. روی timeline این دوراهی رو با کلیک نشون بده.

بلوک SQL انتقال موجودی رو ببینید: دو تا UPDATE داخل یه transaction. اگه وسط کار خطا یا کرش پیش بیاد، موتور تضمین می‌کنه نیمه‌کاره نمونه. همین‌جا مخفف ACID رو معرفی کن. چهار تا قولی که توی اسلایدهای بعد جدا جدا باز می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Atomicity
---

<div class="sc-kicker">A · Atomicity</div>

# Atomicity: All or Nothing Execution

<div class="sc-lead" style="font-size: 0.9rem">Either every change sticks — or none of them do.</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="20" y="50" width="160" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="100" y="80" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Run Statements</text>
<text x="100" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">debit + credit</text>
</g>
<ScArrow :x1="185" :y1="85" :x2="235" :y2="85" color="#94a3b8" :width="2" />
<g class="sc-in" style="--d:.12s">
<rect x="240" y="50" width="140" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="310" y="80" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Committed?</text>
<text x="310" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">decision point</text>
</g>
<ScArrow :x1="385" :y1="70" :x2="430" :y2="70" color="#34d399" :width="2" />
<ScArrow :x1="385" :y1="100" :x2="430" :y2="100" color="#f87171" :width="2" />
<g v-click class="sc-in" style="--d:.08s">
<rect x="435" y="30" width="220" height="55" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="545" y="52" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Yes → All applied</text>
<text x="545" y="72" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">durable unit succeeds</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<rect x="435" y="100" width="220" height="55" rx="10" fill="rgba(248,113,113,0.14)" stroke="#f87171" />
<text x="545" y="122" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">No / Crash → None</text>
<text x="545" y="142" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">clean rollback</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<rect x="680" y="55" width="220" height="60" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="790" y="80" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Safe Retries Enabled</text>
<text x="790" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">no partial leftover</text>
</g>
</svg>

<div v-click class="sc-card good mt-2" style="padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.84rem; color:#a7f3d0; font-weight:600">Engine-managed rollback beats fragile manual undo in application code.</div>
</div>
<!--
<div dir="rtl" lang="fa">

Atomicity یعنی همه‌چیز یا هیچ‌چیز. اگه transaction commit بشه، تمام تغییرها اعمال شدن. اگه شکست یا کرش پیش بیاد، هیچ تغییری نمی‌مونه و rollback تمیز انجام می‌شه.

این رو با rollback دستی توی لایه‌ی اپ مقایسه کن. اونجا ممکنه یه UPDATE موفق بشه و دومی خطا بده و کد جبرانی ناقص بمونه. موتور دیتابیس این مرز رو تضمین می‌کنه. نتیجه‌ی عملی: retry امن می‌شه، چون نیمه‌کاره‌ای روی دیسک نمونده که اجرای دوباره خراب‌ترش کنه.

</div>
-->

---
layout: default
class: sc
section: Consistency
---

<div class="sc-kicker">C · Consistency</div>

# Consistency: State Invariants and Constraints

<div class="sc-lead" style="font-size: 0.88rem">Valid state in → valid state out. Shared contract: schema + app logic.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem; align-items: start">
<div>
<div v-click class="sc-card" style="padding: 0.55rem 0.75rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.58rem; padding: 0.04rem 0.35rem">Database-enforced</div>
<div class="sc-list mt-2" style="gap: 0.22rem">
<div class="item" style="padding: 0.3rem 0.5rem 0.3rem 1.6rem !important; font-size: 0.74rem"><span class="sc-mono">CHECK (balance &gt;= 0)</span></div>
<div class="item" style="padding: 0.3rem 0.5rem 0.3rem 1.6rem !important; font-size: 0.74rem"><span class="sc-mono">FOREIGN KEY</span></div>
<div class="item" style="padding: 0.3rem 0.5rem 0.3rem 1.6rem !important; font-size: 0.74rem"><span class="sc-mono">NOT NULL</span></div>
</div>
</div>
<div v-click class="sc-card mt-2" style="padding: 0.55rem 0.75rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem; padding: 0.04rem 0.35rem">Application-enforced</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.35">During a transfer, total money is conserved: <span class="sc-mono" style="color:#fde68a">A + B</span> stays constant.</div>
</div>
</div>
<div>
<pre v-click class="sc-card" style="padding: 0.5rem 0.7rem; margin: 0; font-size: 0.65rem; line-height: 1.4; border-color: rgba(125,211,252,0.4); color:#bae6fd; overflow: hidden"><code class="sc-mono">CREATE TABLE accounts (
  id      TEXT PRIMARY KEY,
  balance NUMERIC NOT NULL
            CHECK (balance >= 0),
  owner   TEXT NOT NULL
);</code></pre>
<div v-click class="sc-card bad mt-2" style="padding: 0.45rem 0.75rem; text-align: center">
<div style="font-size: 0.76rem; color:#fecaca; font-weight:600">Not the same as CAP “consistency” — ACID C is about invariants.</div>
</div>
</div>
</div>

<div v-click class="sc-card mt-2" style="padding: 0.45rem 0.85rem; text-align: center; border-color: rgba(94,234,212,0.4)">
<div style="font-size: 0.82rem; color:#99f6e4; font-weight:600">Consistency requires a shared contract between database schemas and application logic.</div>
</div>
<!--
<div dir="rtl" lang="fa">

Consistency توی ACID یعنی اگه قبل از transaction حالت معتبر بوده، بعدش هم باید معتبر بمونه. بخشی از قاعده‌ها رو خود دیتابیس اجبار می‌کنه: CHECK برای موجودی غیرمنفی، FOREIGN KEY، NOT NULL. بخشی هم منطق دامنه است. مثلاً توی انتقال، مجموع پول حساب‌ها ثابت بمونه.

schema نمونه رو نشون بده و تأکید کن این consistency با معنای CAP consistency یکی نیست. اینجا داریم درباره‌ی invariantهای کسب‌وکار و محدودیت‌های schema حرف می‌زنیم، نه درباره‌ی یکسانی فوری replicaها موقع network partition.

</div>
-->

---
layout: default
class: sc
section: Isolation
---

<div class="sc-kicker">I · Isolation</div>

# Isolation: The Illusion of Serial Execution

<div class="sc-lead" style="font-size: 0.9rem">Many clients at once — results as if run one-by-one.</div>

<svg viewBox="0 0 920 155" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<circle cx="60" cy="40" r="16" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" />
<circle cx="100" cy="70" r="16" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" />
<circle cx="55" cy="100" r="16" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
<circle cx="110" cy="120" r="16" fill="rgba(168,85,247,0.2)" stroke="#c4b5fd" />
<text x="80" y="150" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">Clients</text>
</g>
<ScArrow :x1="130" :y1="70" :x2="220" :y2="70" color="#94a3b8" :width="1.8" />
<g class="sc-in" style="--d:.12s">
<rect x="225" y="35" width="200" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
<text x="325" y="75" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">DB Engine</text>
<text x="325" y="98" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">concurrency control</text>
</g>
<ScArrow :x1="430" :y1="70" :x2="510" :y2="70" color="#94a3b8" :width="1.8" />
<g v-click class="sc-in" style="--d:.08s">
<rect x="515" y="20" width="180" height="36" rx="8" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="605" y="43" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">Tx line 1</text>
<rect x="515" y="64" width="180" height="36" rx="8" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="605" y="87" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">Tx line 2</text>
<rect x="515" y="108" width="180" height="36" rx="8" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="605" y="131" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Tx line 3</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<rect x="720" y="45" width="180" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="810" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Serializable</text>
<text x="810" y="95" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">gold standard</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.5rem">
<div v-click class="sc-card good" style="padding: 0.5rem 0.75rem">
<div style="font-size: 0.8rem; color:#a7f3d0; font-weight:700">Serializable Isolation</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Results match some serial, one-by-one execution order.</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.75rem; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.8rem; color:#fde68a; font-weight:700">Trade-off</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Max protection vs throughput and lock contention.</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

Isolation می‌گه حتی اگه صدها client همزمان به موتور وصل باشن، اثر transactionها جوری دیده بشه که انگار یکی‌یکی و serial اجرا شدن. موتور با concurrency control این خط‌های مستقل رو مدیریت می‌کنه تا تداخل مخرب دیده نشه.

استاندارد طلایی serializable isolationه. خروجی معادل یه ترتیب serial معتبر. ولی حداکثر حفاظت معمولاً با کم شدن throughput و زیاد شدن lock contention همراهه. برای همین سطح‌های ضعیف‌تر isolation وجود دارن. توی اسلایدهای بعد ناهنجاری‌ها و ماتریس سطح‌ها رو می‌بینیم تا این trade-off ملموس بشه.

</div>
-->

---
layout: default
class: sc
section: Anomalies
---

<div class="sc-kicker">Anomaly 1</div>

# Isolation Anomalies: Dirty Read

<div class="sc-lead" style="font-size: 0.88rem">Reading uncommitted, temporary state.</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<text x="80" y="28" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700">Tx A</text>
<text x="80" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700">Tx B</text>
<line x1="140" y1="40" x2="880" y2="40" stroke="#2a3f5c" stroke-width="1.5" />
<line x1="140" y1="112" x2="880" y2="112" stroke="#2a3f5c" stroke-width="1.5" />
</g>
<g v-click class="sc-in" style="--d:.06s">
<rect x="180" y="18" width="200" height="44" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="280" y="45" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">UPDATE Alice → 0 (uncommitted)</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="420" y="90" width="220" height="44" rx="8" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
<text x="530" y="117" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">READ Alice = 0 → decides</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<rect x="680" y="18" width="160" height="44" rx="8" fill="rgba(248,113,113,0.16)" stroke="#f87171" />
<text x="760" y="45" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">ROLLBACK</text>
<rect x="680" y="90" width="200" height="44" rx="8" fill="rgba(148,163,184,0.12)" stroke="#64748b" />
<text x="780" y="117" text-anchor="middle" fill="#94a3b8" style="font-size: 12px" font-weight="700">acted on ghost data</text>
</g>
</svg>

<div v-click class="sc-card bad mt-2" style="padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.84rem; color:#fecaca; font-weight:600">Dirty Read: Tx B trusted a value that never became permanent.</div>
</div>
<!--
<div dir="rtl" lang="fa">

Dirty read یعنی خوندن حالت موقت و uncommitted. تراکنش A موجودی Alice رو صفر می‌کنه ولی هنوز commit نکرده. تراکنش B همون صفر رو می‌خونه و بر اساسش تصمیم کسب‌وکاری می‌گیره. بعد A rollback می‌کنه. پس B روی داده‌ی شبح عمل کرده.

این باگ توی production خطرناکه، چون منطق اپ فکر می‌کنه واقعیت دائمی رو دیده، در حالی که فقط پیش‌نویس یه transaction شکست‌خورده رو دیده. سطح‌های isolation مدرن معمولاً این رو مسدود می‌کنن، ولی فهمیدن مکانیزم برای تشخیص باگ لازمه.

</div>
-->

---
layout: default
class: sc
section: Anomalies
---

<div class="sc-kicker">Anomaly 2</div>

# Isolation Anomalies: Non-Repeatable Read

<div class="sc-lead" style="font-size: 0.88rem">Same query within one transaction returns mutated values.</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<text x="80" y="28" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700">Tx A</text>
<text x="80" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700">Tx B</text>
<line x1="140" y1="40" x2="880" y2="40" stroke="#2a3f5c" stroke-width="1.5" />
<line x1="140" y1="112" x2="880" y2="112" stroke="#2a3f5c" stroke-width="1.5" />
</g>
<g v-click class="sc-in" style="--d:.06s">
<rect x="170" y="18" width="200" height="44" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
<text x="270" y="45" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">READ Row X = 100</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="400" y="90" width="240" height="44" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="520" y="117" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">UPDATE X → 50 · COMMIT</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<rect x="680" y="18" width="200" height="44" rx="8" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
<text x="780" y="45" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">READ Row X = 50</text>
</g>
</svg>

<div v-click class="sc-card bad mt-2" style="padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.84rem; color:#fecaca; font-weight:600">Inside Tx A, the same row changed between two reads because Tx B committed.</div>
</div>
<!--
<div dir="rtl" lang="fa">

Non-repeatable read وقتی پیش میاد که همون query داخل یه transaction مقدارهای متفاوت برگردونه. A ردیف X رو با موجودی صد می‌خونه. B همون ردیف رو به پنجاه آپدیت می‌کنه و commit می‌کنه. A دوباره می‌خونه و پنجاه می‌بینه.

فرق با dirty read اینه که اینجا داده‌ی خونده‌شده‌ی دوم واقعاً committed است. مشکل اینه که ثبات دید داخل تراکنش A شکسته. اگه منطق A بین دو تا خوندن تصمیم بگیره، ممکنه با فرض قدیمی کار کنه و بعد با واقعیت جدید قاطی بشه.

</div>
-->

---
layout: default
class: sc
section: Anomalies
---

<div class="sc-kicker">Anomaly 3</div>

# Isolation Anomalies: Phantom Read

<div class="sc-lead" style="font-size: 0.88rem">New rows matching the predicate appear mid-transaction.</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<text x="80" y="28" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700">Tx A</text>
<text x="80" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700">Tx B</text>
<line x1="140" y1="40" x2="880" y2="40" stroke="#2a3f5c" stroke-width="1.5" />
<line x1="140" y1="112" x2="880" y2="112" stroke="#2a3f5c" stroke-width="1.5" />
</g>
<g v-click class="sc-in" style="--d:.06s">
<rect x="160" y="12" width="280" height="56" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
<text x="300" y="35" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="700">SELECT * FROM orders</text>
<text x="300" y="54" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">WHERE amount &gt; 500 → 2 rows</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="470" y="90" width="220" height="44" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="580" y="117" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">INSERT amount=750 · COMMIT</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<rect x="720" y="12" width="180" height="56" rx="8" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
<text x="810" y="35" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Same query</text>
<text x="810" y="54" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">→ 3 rows</text>
</g>
</svg>

<div v-click class="sc-card bad mt-2" style="padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.84rem; color:#fecaca; font-weight:600">Unlike row updates, phantoms are newly inserted rows that match the predicate.</div>
</div>
<!--
<div dir="rtl" lang="fa">

Phantom read شبیه non-repeatable است، ولی به‌جای تغییر یه ردیف موجود، ردیف‌های جدیدی ظاهر می‌شن که با شرط query جور درمیان. A سفارش‌های بالای پانصد رو می‌گیره و دو تا ردیف می‌بینه. B سفارشی با مبلغ هفتصد و پنجاه insert و commit می‌کنه. A همون query رو دوباره اجرا می‌کنه و سه تا ردیف می‌گیره.

تأکید کن: اینجا مشکل آپدیت ردیف نیست. phantom یعنی مجموعه‌ی نتیجه‌ها بر اساس predicate بزرگ‌تر شده. گزارش‌گیری، رزرو موجودی بر اساس شمارش، و منطق «اگه هنوز دو تا هست…» به این ناهنجاری حساس‌ان.

</div>
-->

---
layout: default
class: sc
section: Anomalies
---

<div class="sc-kicker">Anomaly 4</div>

# Isolation Anomalies: Lost Update

<div class="sc-lead" style="font-size: 0.88rem">Last writer wins — earlier update permanently obliterated.</div>

<svg viewBox="0 0 920 190" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<text x="80" y="28" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700">Tx A</text>
<text x="80" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700">Tx B</text>
<line x1="140" y1="40" x2="880" y2="40" stroke="#2a3f5c" stroke-width="1.5" />
<line x1="140" y1="112" x2="880" y2="112" stroke="#2a3f5c" stroke-width="1.5" />
</g>
<g v-click class="sc-in" style="--d:.05s">
<rect x="160" y="18" width="150" height="44" rx="8" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
<text x="235" y="45" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">READ bal=$100</text>
</g>
<g v-click class="sc-in" style="--d:.07s">
<rect x="330" y="90" width="150" height="44" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="405" y="117" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">READ bal=$100</text>
</g>
<g v-click class="sc-in" style="--d:.09s">
<rect x="510" y="18" width="150" height="44" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="585" y="45" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">WRITE bal=$50</text>
</g>
<g v-click class="sc-in" style="--d:.11s">
<rect x="690" y="90" width="190" height="44" rx="8" fill="rgba(251,113,133,0.16)" stroke="#fb7185" />
<text x="785" y="117" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">WRITE bal=$80 · wins</text>
</g>
</svg>

<div v-click class="sc-card bad mt-1" style="padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.84rem; color:#fecaca; font-weight:600">Tx A’s update is gone — classic concurrent check-and-update bug under load.</div>
</div>
<!--
<div dir="rtl" lang="fa">

Lost update همون باگ کلاسیک check-and-update همزمانه. A و B هر دو موجودی صد رو می‌خونن. A می‌نویسه پنجاه. بعد B بر اساس خوندن قدیمی‌ش هشتاد می‌نویسه و آپدیت A برای همیشه پاک می‌شه.

توی ترافیک بالا، سبد خرید، امتیاز، موجودی انبار، این ناهنجاری خیلی رایجه اگه سطح isolation ضعیف باشه، یا منطق «بخون، حساب کن، بنویس» بدون قفل یا آپدیت اتمیک انجام بشه. اسلایدهای بعدی نشون می‌دن قفل بدبینانه، MVCC، و یه UPDATE شرطی چطور جلوی این رو می‌گیرن.

</div>
-->

---
layout: default
class: sc
section: Isolation Levels
---

<div class="sc-kicker">ANSI SQL</div>

# Standard SQL Isolation Levels vs Anomalies

<div class="sc-lead" style="font-size: 0.82rem">Stronger levels block more anomalies — at a cost.</div>

<table class="sc-table mt-1" style="font-size: 0.78rem">
<thead>
<tr>
<th style="width:28%">Level</th>
<th class="sc-center">Dirty Read</th>
<th class="sc-center">Non-Repeatable</th>
<th class="sc-center">Phantom</th>
<th style="width:22%">Notes</th>
</tr>
</thead>
<tbody>
<tr v-click>
<td style="color:#fecaca">Read Uncommitted</td>
<td class="sc-center" style="color:#fecaca">Yes</td>
<td class="sc-center" style="color:#fecaca">Yes</td>
<td class="sc-center" style="color:#fecaca">Yes</td>
<td style="color:#93a6bd; font-size:0.72rem">Rare in practice</td>
</tr>
<tr v-click>
<td style="color:#fde68a">Read Committed</td>
<td class="sc-center" style="color:#a7f3d0">No</td>
<td class="sc-center" style="color:#fecaca">Yes</td>
<td class="sc-center" style="color:#fecaca">Yes</td>
<td style="color:#93a6bd; font-size:0.72rem">Default: Postgres, Oracle, SQL Server</td>
</tr>
<tr v-click>
<td style="color:#bae6fd">Repeatable Read</td>
<td class="sc-center" style="color:#a7f3d0">No</td>
<td class="sc-center" style="color:#a7f3d0">No</td>
<td class="sc-center" style="color:#fde68a">Yes*</td>
<td style="color:#93a6bd; font-size:0.72rem">Default: MySQL InnoDB</td>
</tr>
<tr v-click>
<td style="color:#99f6e4">Serializable</td>
<td class="sc-center" style="color:#a7f3d0">No</td>
<td class="sc-center" style="color:#a7f3d0">No</td>
<td class="sc-center" style="color:#a7f3d0">No</td>
<td style="color:#93a6bd; font-size:0.72rem">Strictest ANSI level</td>
</tr>
</tbody>
</table>

<div v-click class="sc-card mt-2" style="padding: 0.45rem 0.85rem; text-align: center; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.8rem; color:#fde68a; font-weight:600">*Implementation caveat: Postgres Repeatable Read also prevents phantoms.</div>
</div>
<!--
<div dir="rtl" lang="fa">

ماتریس چهار سطح استاندارد SQL رو ردیف‌به‌ردیف باز کن. Read uncommitted تقریباً همه‌ی ناهنجاری‌ها رو اجازه می‌ده و توی عمل کم پیش میاد. Read committed پیش‌فرض Postgres، Oracle و SQL Serverه. dirty read نداره ولی non-repeatable و phantom ممکنه.

Repeatable read پیش‌فرض MySQL InnoDB است و خوندن تکراری رو ثابت نگه می‌داره. توی استاندارد، phantom هنوز ممکنه. ولی نکته‌ی پیاده‌سازی: توی Postgres همین سطح عملاً phantom رو هم جلوگیری می‌کنه. Serializable سخت‌گیرانه‌ترین سطح ANSI است. انتخاب سطح، تعادل بین correctness و performance است.

</div>
-->

---
layout: default
class: sc
section: Mechanisms
---

<div class="sc-kicker">Mechanism 1</div>

# Providing Isolation: Pessimistic Row Locking

<div class="sc-lead" style="font-size: 0.88rem">Hold exclusive locks during updates — watch for deadlocks.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem; align-items: start">
<div v-click class="sc-card" style="padding: 0.6rem 0.75rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.58rem">Exclusive locks</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.35">Rows stay locked while a transaction updates them so others cannot race on the same data.</div>
<svg viewBox="0 0 320 70" class="sc-svg mt-2">
<rect x="20" y="15" width="90" height="40" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="65" y="40" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Row 1 LOCK</text>
<rect x="130" y="15" width="90" height="40" rx="8" fill="rgba(148,163,184,0.1)" stroke="#64748b" />
<text x="175" y="40" text-anchor="middle" fill="#94a3b8" style="font-size: 12px" font-weight="700">Row 2</text>
<rect x="240" y="15" width="70" height="40" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="275" y="40" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">Tx A</text>
</svg>
</div>
<div>
<div v-click class="sc-card bad" style="padding: 0.55rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.58rem">Deadlock</div>
<svg viewBox="0 0 340 110" class="sc-svg mt-1">
<rect x="20" y="10" width="120" height="36" rx="8" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
<text x="80" y="33" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">Tx A holds R1</text>
<rect x="200" y="10" width="120" height="36" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="260" y="33" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">Tx B holds R2</text>
<text x="80" y="70" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">waits for R2</text>
<text x="260" y="70" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">waits for R1</text>
<ScArrow :x1="140" :y1="28" :x2="195" :y2="28" color="#f87171" :width="1.6" dashed />
<ScArrow :points="[[200,55],[140,55],[55,55]]" color="#f87171" :width="1.6" dashed />
<text x="170" y="100" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Cycle → abort one Tx</text>
</svg>
</div>
<div v-click class="sc-card good mt-2" style="padding: 0.45rem 0.7rem; text-align: center">
<div style="font-size: 0.76rem; color:#a7f3d0; font-weight:600">Engine detects the cycle and rolls back a victim transaction.</div>
</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

یکی از راه‌های تأمین isolation قفل بدبینانه در سطح ردیفه. وقتی transaction یه ردیف رو آپدیت می‌کنه، قفل انحصاری نگه می‌داره تا بقیه روی همون داده مسابقه نذارن. توی ترافیک بالا این قفل‌ها گلوگاه می‌شن. transactionهای طولانی contention رو بدتر می‌کنن.

Deadlock وقتی پیش میاد که A ردیف یک رو داره و منتظر ردیف دوئه، و B برعکس. موتور چرخه رو تشخیص می‌ده و یکی از transactionها رو قربانی می‌کنه و rollback می‌کنه تا سیستم قفل نمونه. اپ باید برای این abort آماده‌ی retry باشه.

</div>
-->

---
layout: default
class: sc
section: Mechanisms
---

<div class="sc-kicker">Mechanism 2</div>

# Providing Isolation: Multi-Version Concurrency Control (MVCC)

<div class="sc-lead" style="font-size: 0.88rem">Readers see a point-in-time snapshot; writers append versions.</div>

<svg viewBox="0 0 920 160" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="30" width="240" height="100" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
<text x="160" y="58" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Row versions</text>
<text x="160" y="82" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" class="sc-mono">v1 (Tx 100)</text>
<text x="160" y="104" text-anchor="middle" fill="#fde68a" style="font-size: 12px" class="sc-mono">v2 (Tx 105)</text>
</g>
<ScArrow :x1="290" :y1="80" :x2="350" :y2="80" color="#94a3b8" :width="2" />
<g v-click class="sc-in" style="--d:.08s">
<rect x="355" y="25" width="220" height="110" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="465" y="60" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Readers</text>
<text x="465" y="85" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">consistent snapshot</text>
<text x="465" y="108" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">point-in-time view</text>
</g>
<ScArrow :x1="585" :y1="80" :x2="645" :y2="80" color="#94a3b8" :width="2" />
<g v-click class="sc-in" style="--d:.1s">
<rect x="650" y="25" width="230" height="110" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="765" y="60" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Writers</text>
<text x="765" y="85" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">append new versions</text>
<text x="765" y="108" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">no block of active readers</text>
</g>
</svg>

<div v-click class="sc-card good mt-2" style="padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.86rem; color:#a7f3d0; font-weight:700">Key rule: Readers never block writers; writers never block readers.</div>
</div>
<!--
<div dir="rtl" lang="fa">

MVCC، یا multi-version concurrency control، توی PostgreSQL و MySQL InnoDB رایجه. به‌جای اینکه reader منتظر قفل writer بمونه، موتور چند نسخه از ردیف نگه می‌داره. مثلاً v1 از تراکنش صد و v2 از صد و پنج. readerها یه snapshot نقطه‌ای و سازگار می‌بینن. writerها نسخه‌ی جدید اضافه می‌کنن بدون اینکه readerهای فعال رو block کنن.

قانون طلایی رو برجسته کن: reader، writer رو block نمی‌کنه و برعکس. البته writerها روی یه ردیف هنوز با write lock هماهنگ می‌شن. MVCC بیشتر تداخل read و write رو کم می‌کنه، نه همه‌ی تعارض‌های write و write رو.

</div>
-->

---
layout: default
class: sc
section: Durability
---

<div class="sc-kicker">D · Durability</div>

# Durability: Surviving Catastrophic Crashes

<div class="sc-lead" style="font-size: 0.88rem">After COMMIT is acknowledged, data must survive power loss.</div>

<svg viewBox="0 0 920 145" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="30" y="35" width="180" height="70" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="120" y="65" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">COMMIT OK</text>
<text x="120" y="85" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">client confirmed</text>
</g>
<ScArrow :x1="220" :y1="70" :x2="280" :y2="70" color="#94a3b8" :width="2" />
<g v-click class="sc-in" style="--d:.08s">
<rect x="285" y="35" width="180" height="70" rx="12" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
<text x="375" y="65" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">Power crash</text>
<text x="375" y="85" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">immediate outage</text>
</g>
<ScArrow :x1="475" :y1="70" :x2="535" :y2="70" color="#94a3b8" :width="2" />
<g v-click class="sc-in" style="--d:.1s">
<rect x="540" y="35" width="340" height="70" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="710" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Restart · committed state intact</text>
<text x="710" y="85" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">on non-volatile disk storage</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.5rem">
<div v-click class="sc-card good" style="padding: 0.5rem 0.75rem">
<div style="font-size: 0.8rem; color:#a7f3d0; font-weight:700">Sync disk flush</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Safe — pays a latency penalty on every commit.</div>
</div>
<div v-click class="sc-card" style="padding: 0.5rem 0.75rem; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.8rem; color:#fde68a; font-weight:700">Relaxed durability</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Faster — vulnerability window before data hits disk.</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

Durability یعنی وقتی client تأیید COMMIT رو گرفت، حتی اگه همون لحظه برق قطع بشه، بعد از restart همه‌ی تغییرهای committed روی ذخیره‌سازی non-volatile بمونن. timeline رو دنبال کنید: تأیید، کرش ناگهانی، بعد recovery سالم از دیسک.

trade-off رو روشن بگو. flush همزمان به دیسک امنه ولی latency می‌خره. durability شل‌تر سرعت می‌ده، ولی یه پنجره‌ی آسیب‌پذیری می‌مونه تا داده به دیسک برسه. انتخاب این سطح، تصمیم معماریه، نه فقط یه جزئیات اجرایی. اسلاید بعد WAL همین تعادل رو عملی می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Durability
---

<div class="sc-kicker">WAL</div>

# Write-Ahead Logging (WAL): Combining Speed &amp; Safety

<div class="sc-lead" style="font-size: 0.82rem">Log first, confirm, then lazily write data pages.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-list" style="gap: 0.28rem">
<div v-click class="item sc-card" style="padding: 0.35rem 0.6rem 0.35rem 1.7rem !important; font-size: 0.74rem">1 · Tx modifies in-memory state</div>
<div v-click class="item sc-card" style="padding: 0.35rem 0.6rem 0.35rem 1.7rem !important; font-size: 0.74rem">2 · Append sequential log record to WAL</div>
<div v-click class="item sc-card" style="padding: 0.35rem 0.6rem 0.35rem 1.7rem !important; font-size: 0.74rem">3 · Flush WAL to disk on COMMIT</div>
<div v-click class="item sc-card" style="padding: 0.35rem 0.6rem 0.35rem 1.7rem !important; font-size: 0.74rem">4 · Confirm commit to client</div>
<div v-click class="item sc-card" style="padding: 0.35rem 0.6rem 0.35rem 1.7rem !important; font-size: 0.74rem">5 · Lazy checkpoint writes dirty pages</div>
</div>
<div>
<svg viewBox="0 0 400 210" class="sc-svg">
<g class="sc-in" style="--d:.06s">
<rect x="40" y="20" width="140" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="110" y="50" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Memory</text>
<rect x="220" y="20" width="140" height="50" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="290" y="50" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">WAL log</text>
</g>
<ScArrow :points="[[110,70],[110,105],[200,105]]" color="#94a3b8" :width="1.6" dashed />
<ScArrow :points="[[290,70],[290,105],[200,105]]" color="#94a3b8" :width="1.6" dashed />
<g v-click class="sc-in" style="--d:.08s">
<rect x="40" y="105" width="320" height="40" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="200" y="130" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Flush WAL → confirm client</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<rect x="40" y="160" width="320" height="40" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="200" y="185" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">Replay committed · discard incomplete</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

Write-ahead logging، یا WAL، سرعت و ایمنی رو با هم میاره. transaction اول حافظه رو عوض می‌کنه، بعد رکورد رو به‌صورت ترتیبی به log اضافه می‌کنه. روی COMMIT فقط WAL به دیسک flush می‌شه و بعد به client تأیید می‌دیم. صفحه‌های داده‌ی dirty بعداً با checkpoint تنبل نوشته می‌شن.

recovery اینه: logهای committed رو دوباره پخش کنید و transactionهای ناتمام رو دور بریز. چون نوشتن log ترتیبیه، I/O دیسک کارآمدتر از نوشتن تصادفی صفحه‌هاست. WAL هم به atomicity کمک می‌کنه هم به durability.

</div>
-->

---
layout: default
class: sc
section: Performance
---

<div class="sc-kicker">Optimization</div>

# Mitigating ACID Overhead in High-Throughput Systems

<div class="sc-lead" style="font-size: 0.86rem">Keep transactions short, weak enough, and set-based when possible.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.45rem">
<div v-click class="sc-card" style="padding: 0.65rem 0.75rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.58rem">1 · Ultra-short</div>
<div class="sc-card-title mt-2" style="font-size: 0.95rem; color:#99f6e4">Never hold locks across HTTP/RPC</div>
<div class="sc-card-sub mt-2" style="font-size: 0.72rem; line-height: 1.35">Do external calls outside the transaction boundary.</div>
</div>
<div v-click class="sc-card" style="padding: 0.65rem 0.75rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.58rem">2 · Weakest OK</div>
<div class="sc-card-title mt-2" style="font-size: 0.95rem; color:#fde68a">Pick isolation per query</div>
<div class="sc-card-sub mt-2" style="font-size: 0.72rem; line-height: 1.35">Use the weakest acceptable level for that workload.</div>
</div>
<div v-click class="sc-card" style="padding: 0.65rem 0.75rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.58rem; border-color: rgba(125,211,252,0.5); color:#bae6fd">3 · Atomic SQL</div>
<div class="sc-card-title mt-2" style="font-size: 0.95rem; color:#bae6fd">Single-statement updates</div>
<div class="sc-card-sub mt-2" style="font-size: 0.7rem; line-height: 1.35"><span class="sc-mono" style="font-size:0.62rem; color:#99f6e4">UPDATE … SET balance = balance - 100 WHERE id = 1 AND balance &gt;= 100</span></div>
</div>
</div>

<div v-click class="sc-card mt-2" style="padding: 0.45rem 0.85rem; text-align: center; border-color: rgba(251,113,133,0.4)">
<div style="font-size: 0.8rem; color:#fecaca; font-weight:600">Long lock windows and over-strong isolation amplify contention under load.</div>
</div>
<!--
<div dir="rtl" lang="fa">

ACID رایگان نیست. قفل، log، و flush هزینه دارن. سه تا تکنیک عملی رو یکی‌یکی نشون بده. اول، transaction رو خیلی کوتاه نگه دارید و هیچ‌وقت قفل رو روی تماس شبکه‌ی HTTP یا RPC باز نگه ندارید. دوم، ضعیف‌ترین سطح isolation قابل قبول برای همون query رو انتخاب کنید. سوم، آپدیت رو توی یه SQL اتمیک بذارید تا check-and-update توی موتور انجام بشه.

جمله‌ی پایانی رو بگو. پنجره‌های قفل طولانی و isolation بیش از حد سخت، توی بار بالا contention رو منفجر می‌کنه. بهینه‌سازی یعنی correctness لازم رو بخرید، نه حداکثر نظری رو.

</div>
-->

---
layout: default
class: sc
section: Distributed
---

<div class="sc-kicker">Cross-node</div>

# Distributed Transactions: Sharding and Microservices

<div class="sc-lead" style="font-size: 0.86rem">Alice on Shard A, Bob on Shard B — one transfer, two databases.</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="300" y="10" width="320" height="48" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="460" y="40" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Application · transfer $100</text>
</g>
<ScArrow :x1="460" :y1="58" :x2="380" :y2="85" color="#94a3b8" :width="1.8" flow />
<ScArrow :x1="460" :y1="58" :x2="540" :y2="85" color="#94a3b8" :width="1.8" flow />

<g class="sc-in" style="--d:.12s">
<rect x="120" y="90" width="260" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="250" y="120" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Shard A · Alice</text>
<text x="250" y="142" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">local commit only</text>
<rect x="540" y="90" width="260" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="670" y="120" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Shard B · Bob</text>
<text x="670" y="142" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">local commit only</text>
</g>
</svg>

<div v-click class="sc-card bad mt-2" style="padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.84rem; color:#fecaca; font-weight:600">Independent databases commit locally — how do we guarantee global atomicity without split-brain states?</div>
</div>
<!--
<div dir="rtl" lang="fa">

وقتی داده روی چند node فیزیکی یا چند microservice پخشه، یه انتقال ساده پیچیده می‌شه. Alice روی shard A است و Bob روی shard B. اپ باید هر دو رو هماهنگ کنه، ولی هر دیتابیس فقط commit محلی رو می‌شناسه.

سؤال کلیدی اسلاید رو با کلیک بخون. بدون هماهنگی سراسری، ممکنه یه shard موفق بشه و اون یکی شکست بخوره. حالت split-brain برای پول. دو تا جواب رایج توی منبع ما two-phase commit و saga pattern هستن که جلوتر مقایسه می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Distributed
---

<div class="sc-kicker">2PC</div>

# Distributed Atomicity: Two-Phase Commit (2PC)

<div class="sc-lead" style="font-size: 0.84rem">Prepare, then commit — blocking coordination across shards.</div>

<svg viewBox="0 0 920 165" class="sc-svg mt-1">
<g class="sc-in" style="--d:.04s">
<rect x="360" y="8" width="200" height="36" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
<text x="460" y="31" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Coordinator</text>
<rect x="80" y="120" width="160" height="36" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="160" y="143" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">Shard A</text>
<rect x="680" y="120" width="160" height="36" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="760" y="143" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">Shard B</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="400" :y1="44" :x2="200" :y2="120" color="#5eead4" :width="1.6" flow />
<ScArrow :x1="520" :y1="44" :x2="720" :y2="120" color="#5eead4" :width="1.6" flow />
<text x="460" y="75" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Phase 1 · Prepare? → Yes (locks held)</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<ScArrow :x1="420" :y1="44" :x2="220" :y2="120" color="#34d399" :width="1.6" dashed />
<ScArrow :x1="500" :y1="44" :x2="700" :y2="120" color="#34d399" :width="1.6" dashed />
<text x="460" y="98" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">Phase 2 · Log decision · broadcast Commit</text>
</g>
</svg>

<div class="sc-grid-3 mt-1" style="gap: 0.4rem">
<div v-click class="sc-card bad" style="padding: 0.4rem 0.55rem; text-align: center">
<div style="font-size: 0.74rem; color:#fecaca; font-weight:700">Blocking protocol</div>
</div>
<div v-click class="sc-card" style="padding: 0.4rem 0.55rem; text-align: center; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.74rem; color:#fde68a; font-weight:700">High network latency</div>
</div>
<div v-click class="sc-card bad" style="padding: 0.4rem 0.55rem; text-align: center">
<div style="font-size: 0.74rem; color:#fecaca; font-weight:700">Coordinator SPOF risk</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

Two-phase commit، یا 2PC، اتمی بودن سراسری رو این‌طور می‌سازه. فاز یک: هماهنگ‌کننده از shardها می‌پرسه آماده‌ی commit هستید؟ اگه بله بگن، قفل‌ها رو نگه می‌دارن. فاز دو: هماهنگ‌کننده تصمیم رو log می‌کنه و commit رو پخش می‌کنه. shardها اعمال می‌کنن و قفل رو ول می‌کنن.

چرا اتمیکه؟ یا همه commit می‌کنن، یا اگه یکی توی فاز یک رد کنه یا آماده نباشه، همه abort می‌شن. هزینه: پروتکل blocking است، latency شبکه بالاست، و ریسک single point of failure روی هماهنگ‌کننده هست. توی microserviceهای پرترافیک اغلب یه جایگزین نرم‌تر می‌خوان.

</div>
-->

---
layout: default
class: sc
section: Distributed
---

<div class="sc-kicker">Saga</div>

# Distributed Workflows: The Saga Pattern

<div class="sc-lead" style="font-size: 0.86rem">Local commits + compensating transactions — no distributed locks.</div>

<svg viewBox="0 0 920 150" class="sc-svg mt-1">
<g v-click class="sc-in" style="--d:.06s">
<rect x="30" y="35" width="220" height="70" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="140" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">1 · Debit Alice</text>
<text x="140" y="85" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">local Tx · success</text>
</g>
<ScArrow :x1="255" :y1="70" :x2="305" :y2="70" color="#94a3b8" :width="2" />
<g v-click class="sc-in" style="--d:.08s">
<rect x="310" y="35" width="220" height="70" rx="12" fill="rgba(248,113,113,0.14)" stroke="#f87171" />
<text x="420" y="65" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">2 · Credit Bob</text>
<text x="420" y="85" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">local Tx · fails</text>
</g>
<ScArrow :x1="535" :y1="70" :x2="585" :y2="70" color="#f87171" :width="2" />
<g v-click class="sc-in" style="--d:.1s">
<rect x="590" y="35" width="300" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="740" y="65" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Compensate · Refund Alice</text>
<text x="740" y="85" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">undo prior local success</text>
</g>
</svg>

<div v-click class="sc-card mt-2" style="padding: 0.5rem 0.85rem; text-align: center; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.84rem; color:#fde68a; font-weight:600">No distributed locks held — intermediate states may be visible to outside observers.</div>
</div>
<!--
<div dir="rtl" lang="fa">

Saga pattern برای workflow توزیع‌شده توی microserviceهاست. هر قدم یه transaction محلیه. debit کردن Alice موفق می‌شه، credit کردن Bob شکست می‌خوره، بعد transaction جبرانی Alice رو refund می‌کنه.

فرق کلیدی با 2PC: قفل توزیع‌شده نگه داشته نمی‌شه و حالت‌های میانی ممکنه برای ناظر بیرونی دیده بشن. یعنی isolation سراسری ضعیف‌تره و consistency بیشتر eventual است. در عوض، availability و scalability معمولاً بهتره. انتخاب بین 2PC و saga، انتخاب بین اتمی سخت و هماهنگی نرمه.

</div>
-->

---
layout: default
class: sc
section: Models
---

<div class="sc-kicker">Spectrum</div>

# ACID vs BASE: Spectrum of Guarantees

<div class="sc-lead" style="font-size: 0.86rem">Strong immediate correctness vs availability and scale.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(94,234,212,0.5)">
<div class="sc-chip teal" style="font-size: 0.62rem">ACID</div>
<div class="sc-list mt-2" style="gap: 0.25rem">
<div class="item" style="padding: 0.32rem 0.55rem 0.32rem 1.65rem !important; font-size: 0.76rem">Atomicity</div>
<div class="item" style="padding: 0.32rem 0.55rem 0.32rem 1.65rem !important; font-size: 0.76rem">Consistency</div>
<div class="item" style="padding: 0.32rem 0.55rem 0.32rem 1.65rem !important; font-size: 0.76rem">Isolation</div>
<div class="item" style="padding: 0.32rem 0.55rem 0.32rem 1.65rem !important; font-size: 0.76rem">Durability</div>
</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem">Strong immediate consistency · structured correctness</div>
</div>
<div v-click class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(168,85,247,0.5)">
<div class="sc-chip" style="font-size: 0.62rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">BASE</div>
<div class="sc-list mt-2" style="gap: 0.25rem">
<div class="item" style="padding: 0.32rem 0.55rem 0.32rem 1.65rem !important; font-size: 0.76rem">Basically Available</div>
<div class="item" style="padding: 0.32rem 0.55rem 0.32rem 1.65rem !important; font-size: 0.76rem">Soft State</div>
<div class="item" style="padding: 0.32rem 0.55rem 0.32rem 1.65rem !important; font-size: 0.76rem">Eventual Consistency</div>
</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem">High throughput · horizontal scale · acceptable lag</div>
</div>
</div>

<div v-click class="sc-card good mt-2" style="padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.82rem; color:#a7f3d0; font-weight:600">Modern convergence: Spanner &amp; CockroachDB bring distributed ACID to scale.</div>
</div>
<!--
<div dir="rtl" lang="fa">

دوگانه‌ی ACID و BASE رو مطلق نبین. یه طیف تضمینه. ACID صحت فوری و ساخت‌یافته می‌خواد. BASE روی basic availability، soft state، و eventual consistency تمرکز داره تا throughput و مقیاس افقی بالا بره، با پذیرش اینکه همگرایی یه کم طول بکشه و این تأخیر قابل قبول باشه.

کلیک آخر همگرایی مدرن رو نشون بده. موتورهایی مثل Spanner و CockroachDB سعی می‌کنن ACID توزیع‌شده رو توی مقیاس بیارن. پیام جلسه اینه که مدل رو بر اساس نیاز کسب‌وکار و هزینه‌ی انحراف موقت انتخاب کنید، نه بر اساس شعار یه اردوگاه.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Workload Matrix</div>

# When Do You Truly Need ACID?

<div class="sc-lead" style="font-size: 0.86rem">Match guarantee strength to business harm if you drift.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div v-click class="sc-card good" style="padding: 0.65rem 0.8rem">
<div class="sc-chip good" style="font-size: 0.6rem">Strict ACID Required</div>
<div class="sc-list mt-2" style="gap: 0.22rem">
<div class="item" style="padding: 0.3rem 0.5rem 0.3rem 1.55rem !important; font-size: 0.76rem">Payments</div>
<div class="item" style="padding: 0.3rem 0.5rem 0.3rem 1.55rem !important; font-size: 0.76rem">Bank transfers</div>
<div class="item" style="padding: 0.3rem 0.5rem 0.3rem 1.55rem !important; font-size: 0.76rem">Account balances</div>
<div class="item" style="padding: 0.3rem 0.5rem 0.3rem 1.55rem !important; font-size: 0.76rem">Inventory reservation</div>
<div class="item" style="padding: 0.3rem 0.5rem 0.3rem 1.55rem !important; font-size: 0.76rem">Seat booking</div>
</div>
</div>
<div v-click class="sc-card" style="padding: 0.65rem 0.8rem; border-color: rgba(168,85,247,0.45)">
<div class="sc-chip" style="font-size: 0.6rem; border-color: rgba(168,85,247,0.5); color:#e9d5ff">Weaker / BASE Tolerated</div>
<div class="sc-list mt-2" style="gap: 0.22rem">
<div class="item" style="padding: 0.3rem 0.5rem 0.3rem 1.55rem !important; font-size: 0.76rem">Analytics events</div>
<div class="item" style="padding: 0.3rem 0.5rem 0.3rem 1.55rem !important; font-size: 0.76rem">System logs</div>
<div class="item" style="padding: 0.3rem 0.5rem 0.3rem 1.55rem !important; font-size: 0.76rem">Activity counters</div>
<div class="item" style="padding: 0.3rem 0.5rem 0.3rem 1.55rem !important; font-size: 0.76rem">View counts</div>
<div class="item" style="padding: 0.3rem 0.5rem 0.3rem 1.55rem !important; font-size: 0.76rem">User presence</div>
</div>
</div>
</div>

<div v-click class="sc-card mt-2" style="padding: 0.5rem 0.85rem; text-align: center; border-color: rgba(94,234,212,0.4)">
<div style="font-size: 0.82rem; color:#99f6e4; font-weight:600">Use strict transactions where financial or business correctness is paramount; relax where temporary drift is harmless.</div>
</div>
<!--
<div dir="rtl" lang="fa">

ماتریس تصمیم به مهندس کمک می‌کنه ویژگی‌ها رو بر اساس نیاز consistency دسته‌بندی کنه. این‌ور جایی است که ACID سخت لازمه: پرداخت، انتقال بانکی، موجودی حساب، رزرو انبار، رزرو صندلی. خطای موقت یعنی ضرر واقعی.

اون‌ور جایی است که BASE یا تضمین ضعیف‌تر قابل تحمله: رویدادهای تحلیلی، log، شمارنده‌ی فعالیت، تعداد بازدید، حضور کاربر. قانون راهنما رو بخون. جایی که صحت مالی یا کسب‌وکار حیاتیه سخت‌گیر باشید. جایی که انحراف موقت بی‌ضرره، نرم‌تر عمل کنید.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Takeaway</div>

# Summary: Engineering Reliable State

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(94,234,212,0.45)">
<div style="font-size: 0.9rem; color:#99f6e4; font-weight:800">A · Atomicity</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">All-or-nothing units; safe retries</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.9rem; color:#fde68a; font-weight:800">C · Consistency</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Invariants via schema + domain rules</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(125,211,252,0.45)">
<div style="font-size: 0.9rem; color:#bae6fd; font-weight:800">I · Isolation</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Anomalies, levels, locks, MVCC</div>
</div>
<div v-click class="sc-card" style="padding: 0.55rem 0.7rem; border-color: rgba(52,211,153,0.45)">
<div style="font-size: 0.9rem; color:#a7f3d0; font-weight:800">D · Durability</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">WAL + flush survive crashes</div>
</div>
</div>

<div v-click class="sc-card good mt-2" style="padding: 0.55rem 0.85rem; text-align: center">
<div style="font-size: 0.88rem; color:#a7f3d0; font-weight:700">Transactions eliminate manual error handling; pick your isolation level and consistency model deliberately.</div>
</div>
<!--
<div dir="rtl" lang="fa">

جمع‌بندی معماری: چهار ربع ACID رو مرور کن. Atomicity واحد همه‌یا‌هیچ و retry امن می‌سازه. Consistency، invariantها رو با schema و منطق دامنه نگه می‌داره. Isolation با ناهنجاری‌ها، سطح‌ها، قفل و MVCC همزمانی رو مدیریت می‌کنه. Durability با WAL و flush از کرش جون سالم به در می‌بره.

شعار مرکزی رو بگو. transactionها مدیریت خطای دستی رو حذف می‌کنن. سطح isolation و مدل consistency رو آگاهانه انتخاب کنید. بین ایمنی و performance تعادل بساز. نه حداکثر نظری، نه شل‌کاری بی‌فکر. تا ویدیوی بعد موفق باشید.

</div>
-->
