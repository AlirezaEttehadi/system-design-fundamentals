---
theme: default
title: Dead Letter Queues
info: |
  Dead Letter Queues — System Design Fundamentals, Session 43.
  A Persian-narrated educational video covering poison messages, DLQ quarantine,
  broker dead-lettering (SQS, RabbitMQ, Kafka), transient vs permanent failures,
  delayed retries with backoff and jitter, metadata and security, observability,
  investigate-fix-replay recovery, safe replay prerequisites, pruning, ordering
  conflicts, and mitigation strategies.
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
duration: 11min
timer: countdown
defaults:
  layout: default
seoMeta:
  ogTitle: Dead Letter Queues
  ogDescription: Quarantine poison messages without silent data loss
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 44%">
<div class="sc-kicker">System Design Foundations · Session 43</div>
<h1 style="font-size: 2.2rem; line-height: 1.05">Dead Letter Queues:<br><span style="color:#fda4af">The Poison Message Dilemma</span></h1>
<div class="mt-3 text-base muted leading-snug">A bad product ID fails forever — keep retrying and you block healthy work; discard it and you risk silent business loss.</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Queue</span>
<span class="sc-chip good" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Worker</span>
<span class="sc-chip bad" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Poison msg</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(251,113,133,0.55); color: #fda4af">Redelivery loop</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 480 320" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="30" width="130" height="60" rx="12" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" />
<text x="85" y="55" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">Orders queue</text>
<text x="85" y="75" text-anchor="middle" fill="#fda4af" style="font-size: 11px">product_id=???</text>
<path d="M160 60 H220" stroke="#f4c14a" stroke-width="2.2" />
<polygon points="220,55 232,60 220,65" fill="#f4c14a" />
<rect x="240" y="30" width="140" height="60" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="310" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Consumer</text>
<text x="310" y="75" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">order processing</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<path d="M310 100 V130" stroke="#fb7185" stroke-width="2.2" />
<rect x="200" y="135" width="220" height="44" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
<text x="310" y="162" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Fail · leave unacked</text>
<path d="M200 157 H120" stroke="#fb7185" stroke-width="2" stroke-dasharray="6 4" />
<path d="M120 157 V90" stroke="#fb7185" stroke-width="2" stroke-dasharray="6 4" />
<polygon points="115,90 125,90 120,78" fill="#fb7185" />
<text x="155" y="120" fill="#fda4af" style="font-size: 11px" font-weight="700">redeliver</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<rect x="20" y="200" width="140" height="42" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="90" y="226" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Wasted compute</text>
<rect x="170" y="200" width="140" height="42" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="240" y="226" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Log noise</text>
<rect x="320" y="200" width="140" height="42" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="390" y="226" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">HOL blocking</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<rect x="40" y="260" width="400" height="42" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="240" y="286" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Silent discard = real customer data loss</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

سلام و خوش اومدید به جلسه‌ی چهل‌وسوم از مجموعه‌ی ⁨System Design Foundations⁩. موضوع این ویدیو ⁨Dead Letter Queues⁩ است: وقتی یک پیام معیوب مدام شکست می‌خورد، چه کنیم که نه جریان سالم گیر کند و نه داده بی‌صدا از دست برود.

فرض کنید مصرف‌کننده‌ی پردازش سفارش پیامی با ⁨product_id⁩ ناموجود می‌گیرد. پردازش شکست می‌خورد، پیام ⁨Acknowledge⁩ نمی‌شود، و صف بارها آن را دوباره تحویل می‌دهد. به چنین پیامی ⁨Poison Message⁩ می‌گویند.

سه پیامد مهم دارد: ظرفیت ⁨Worker⁩ها هدر می‌رود، نویز لاگ مشکلات واقعی را پنهان می‌کند، و در جریان‌های مرتب مثل پارتیشن ⁨Kafka⁩ یا گروه‌های ⁨SQS FIFO⁩ پیام معیوب جلوی بقیه‌ی پیام‌های همان کلید را می‌گیرد—⁨Head-of-Line Blocking⁩. اگر هم بی‌صدا دورش بیندازیم، ممکن است سفارش یا دادهٔ مشتری واقعاً از دست برود.

در حدود یازده دقیقه‌ی آینده تعریف ⁨DLQ⁩، تفاوت بروکرها، شکست‌های گذرا و دائمی، ⁨Retry⁩ با تأخیر، فراداده و امنیت، پایش، چرخه‌ی بازیابی، و تعارض ترتیب را مرور می‌کنیم—فقط در مرزهایی که منبع درس مشخص کرده است.

</div>
-->

---
layout: default
class: sc
section: Quarantine
---

<div class="sc-kicker">Quarantine · Without Data Loss</div>

# What Is a Dead Letter Queue?

<div class="sc-lead">A DLQ is an isolated quarantine destination for messages that keep failing — so the main stream can move on.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="110" width="150" height="70" rx="14" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" stroke-width="1.8" />
<text x="105" y="140" text-anchor="middle" fill="#e9d5ff" style="font-size: 14px" font-weight="800">Main queue</text>
<text x="105" y="162" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">healthy + poison</text>
</g>
<g class="sc-in" style="--d:.12s">
<path d="M190 145 H260" stroke="#5eead4" stroke-width="2.2" />
<polygon points="260,140 272,145 260,150" fill="#5eead4" />
<rect x="280" y="100" width="170" height="90" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.8" />
<text x="365" y="140" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Worker</text>
<text x="365" y="162" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">process · decide</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<path d="M460 125 H540" stroke="#34d399" stroke-width="2.4" />
<polygon points="540,120 552,125 540,130" fill="#34d399" />
<rect x="560" y="40" width="320" height="70" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="1.8" />
<text x="720" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">Success path</text>
<text x="720" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">process · ACK · continue</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<path d="M460 165 H540" stroke="#fb7185" stroke-width="2.4" />
<polygon points="540,160 552,165 540,170" fill="#fb7185" />
<rect x="560" y="150" width="320" height="100" rx="14" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="1.8" />
<text x="720" y="185" text-anchor="middle" fill="#fda4af" style="font-size: 15px" font-weight="800">Quarantine · DLQ</text>
<text x="720" y="210" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">attempt threshold exhausted</text>
<text x="720" y="230" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">payload preserved for later</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<rect x="120" y="250" width="680" height="40" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
<text x="460" y="275" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Healthy messages keep flowing on the main queue</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

⁨Dead Letter Queue⁩ یا ⁨DLQ⁩ یک مقصد قرنطینه‌ی جدا برای پیام‌هایی است که بارها شکست خورده‌اند. هدفش این است که پیام معیوب را دور نریزیم، ولی جلوی کار سالم را هم نگیریم.

مسیر دو شاخه می‌شود: پیام‌های موفق پردازش می‌شوند و ⁨ACK⁩ می‌گیرند؛ پیام‌های شکست‌خورده بعد از رسیدن به آستانه‌ی تلاش، به ⁨DLQ⁩ می‌روند. از آن لحظه صف اصلی می‌تواند بدون مانع پیام‌های سالم را ادامه دهد، در حالی که پیام مشکل‌دار برای بررسی محفوظ می‌ماند. ⁨DLQ⁩ را مثل منطقه‌ی قرنطینه ببینید، نه سطل زباله.

</div>
-->

---
layout: default
class: sc
section: Brokers
---

<div class="sc-kicker">Brokers · Dead-Letter Paths</div>

# How Messages Reach a DLQ

<div class="sc-lead">Each broker dead-letters differently — SQS and RabbitMQ track failures; Kafka usually leaves it to the consumer.</div>

<table class="sc-table mt-2" style="font-size: 0.72rem">
<thead>
<tr>
<th style="width: 18%">Broker</th>
<th style="width: 42%">Dead-letter trigger</th>
<th style="width: 40%">What moves the message</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color:#fde68a; font-weight:700">Amazon SQS</td>
<td>Redrive policy on source queue</td>
<td>After <span style="color:#99f6e4">maxReceiveCount</span> un-deleted attempts</td>
</tr>
<tr>
<td style="color:#e9d5ff; font-weight:700">RabbitMQ</td>
<td>Dead letter exchange conditions</td>
<td>Reject w/o requeue · TTL · max length · quorum delivery limit</td>
</tr>
<tr>
<td style="color:#a7f3d0; font-weight:700">Kafka</td>
<td>No broker-side failure tracking</td>
<td>Consumer publishes to DLQ topic, then commits offset</td>
</tr>
</tbody>
</table>

<div class="sc-grid-3 mt-3" style="gap: 0.5rem">
<div v-click class="sc-card sc-in" style="--d:.1s; padding: 0.55rem 0.7rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.55rem">SQS</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Broker moves after receive count</div>
</div>
<div v-click class="sc-card sc-in" style="--d:.12s; padding: 0.55rem 0.7rem; border-color: rgba(216,180,254,0.45)">
<div class="sc-chip" style="font-size: 0.55rem; border-color: rgba(216,180,254,0.5); color: #e9d5ff">RabbitMQ</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">DLX on reject / TTL / overflow</div>
</div>
<div v-click class="sc-card sc-in" style="--d:.14s; padding: 0.55rem 0.7rem; border-color: rgba(52,211,153,0.45)">
<div class="sc-chip good" style="font-size: 0.55rem">Kafka</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">App → <code>orders.DLQ</code> · Connect sink exception</div>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

مسیر رسیدن به ⁨DLQ⁩ در بروکرها یکسان نیست. در ⁨Amazon SQS⁩ روی صف مبدأ یک ⁨Redrive Policy⁩ می‌گذارید؛ بعد از ⁨maxReceiveCount⁩ بار دریافت بدون حذف، پیام به ⁨DLQ⁩ منتقل می‌شود.

در ⁨RabbitMQ⁩ ⁨Dead Letter Exchange⁩ با چند شرط فعال می‌شود: ⁨Reject⁩ بدون ⁨Requeue⁩، انقضای ⁨TTL⁩ پیام، سرریز حداکثر طول صف، یا حد تحویل در ⁨Quorum Queue⁩.

در ⁨Kafka⁩ خود بروکر شکست پردازش را ردیابی نمی‌کند. معمولاً اپلیکیشن مصرف‌کننده شکست‌های مکرر را تشخیص می‌دهد، پیام را صریحاً به یک ⁨Topic⁩ مثل ⁨orders.DLQ⁩ می‌فرستد، و بعد ⁨Offset⁩ مبدأ را ⁨Commit⁩ می‌کند تا پیام معیوب جلوی پیشرفت را نگیرد. استثنا: ⁨Kafka Connect Sink Connector⁩ها می‌توانند ⁨DLQ⁩ سمت کانکتور داشته باشند.

</div>
-->

---
layout: default
class: sc
section: Failures
---

<div class="sc-kicker">Failures · Classify Before Retry</div>

# Transient vs Permanent Failures

<div class="sc-lead">Retry what may heal. Quarantine early what never will.</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="360" y="10" width="200" height="48" rx="12" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" />
<text x="460" y="40" text-anchor="middle" fill="#e9d5ff" style="font-size: 14px" font-weight="800">Error evaluation</text>
<path d="M460 58 V78" stroke="#93a6bd" stroke-width="2" />
</g>
<g v-click class="sc-in" style="--d:.1s">
<path d="M460 78 L180 110" stroke="#f4c14a" stroke-width="2" />
<rect x="40" y="115" width="280" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="180" y="145" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Transient</text>
<text x="180" y="170" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">DB timeout · HTTP 503</text>
<text x="180" y="192" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">lock contention</text>
<path d="M180 215 V240" stroke="#f4c14a" stroke-width="2" />
<text x="180" y="262" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">→ delayed retry</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<path d="M460 78 L740 110" stroke="#fb7185" stroke-width="2" />
<rect x="600" y="115" width="280" height="100" rx="14" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
<text x="740" y="145" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="800">Permanent</text>
<text x="740" y="170" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">bad schema · invalid rules</text>
<text x="740" y="192" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">serialization errors</text>
<path d="M740 215 V240" stroke="#fb7185" stroke-width="2" />
<text x="740" y="262" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">→ DLQ immediately</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<rect x="330" y="115" width="260" height="100" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
<text x="460" y="150" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Unknown</text>
<text x="460" y="175" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">limited retries first</text>
<text x="460" y="197" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">then DLQ if still failing</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

قبل از ⁨Retry⁩ باید نوع شکست را تشخیص دهید. شکست‌های گذرا مثل ⁨Timeout⁩ پایگاه‌داده، ⁨HTTP 503⁩ سرویس پایین‌دستی، یا قفل لحظه‌ای معمولاً بعد از کمی تأخیر خوب می‌شوند—پس مسیرشان ⁨Delayed Retry⁩ است.

شکست‌های دائمی مثل ⁨JSON⁩ ناقص، فیلد اجباری گم‌شده، نقض قانون کسب‌وکار مثل قیمت منفی، یا خطای ⁨Serialization⁩ با تکرار درست نمی‌شوند؛ تکرار فقط منابع را می‌سوزاند. این‌ها را زود به ⁨DLQ⁩ بفرستید.

اگر نوع خطا نامشخص است، چند ⁨Retry⁩ محدود بکنید و اگر همچنان شکست خورد، به ⁨DLQ⁩ بروید. طبقه‌بندی زودهنگام جلوی چرخه‌های بی‌حاصل را می‌گیرد.

</div>
-->

---
layout: default
class: sc
section: Backoff
---

<div class="sc-kicker">Retry · Backoff &amp; Jitter</div>

# Retrying with Backoff and Jitter

<div class="sc-lead">Immediate retries amplify outages. Space attempts out — and randomize so workers do not stampede together.</div>

<svg viewBox="0 0 920 285" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<text x="460" y="28" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="700">Exponential backoff</text>
<rect x="60" y="50" width="70" height="36" rx="8" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" />
<text x="95" y="73" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">1s</text>
<path d="M140 68 H190" stroke="#93a6bd" stroke-width="1.8" />
<rect x="200" y="50" width="70" height="36" rx="8" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" />
<text x="235" y="73" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">2s</text>
<path d="M280 68 H330" stroke="#93a6bd" stroke-width="1.8" />
<rect x="340" y="50" width="70" height="36" rx="8" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" />
<text x="375" y="73" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">4s</text>
<path d="M420 68 H470" stroke="#93a6bd" stroke-width="1.8" />
<rect x="480" y="50" width="70" height="36" rx="8" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" />
<text x="515" y="73" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">8s</text>
<path d="M560 68 H640" stroke="#93a6bd" stroke-width="1.8" stroke-dasharray="5 4" />
<text x="700" y="73" fill="#93a6bd" style="font-size: 12px">… then DLQ</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<rect x="40" y="110" width="400" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="240" y="140" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">No jitter · thundering herd</text>
<text x="240" y="162" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">All workers retry at the same instant</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<rect x="480" y="110" width="400" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="680" y="140" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">With jitter · spread load</text>
<text x="680" y="162" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Randomized delays across the pool</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<rect x="80" y="210" width="760" height="55" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="460" y="242" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="700">Trade-off: delayed retries can break strict message ordering</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

⁨Retry⁩ فوری وقتی وابستگی‌ها ضعیف‌اند، قطعی را بدتر می‌کند؛ همه‌ی ⁨Worker⁩ها با هم به سرویس نیمه‌جان ضربه می‌زنند. به‌جایش ⁨Exponential Backoff⁩ بگذارید—مثلاً یک، دو، چهار، هشت ثانیه—تا فاصله‌ی تلاش‌ها بیشتر شود.

⁨Jitter⁩ یعنی کمی تصادفی‌سازی روی همان تأخیرها تا ⁨Thundering Herd⁩ پیش نیاید و استخر ⁨Worker⁩ها هم‌زمان بیدار نشوند. ⁨Retry⁩ با تأخیر شانس زنده‌ماندن پیام را بالا می‌برد، ولی ⁨Retry⁩ خارج از مسیر اصلی می‌تواند ترتیب پیام‌ها را بشکند—بعداً به این تعارض برمی‌گردیم.

</div>
-->

---
layout: default
class: sc
section: Delayed retry
---

<div class="sc-kicker">Brokers · Delayed Retry Mechanisms</div>

# How Brokers Delay Retries

<div class="sc-lead">Visibility timeouts, TTL retry queues, and staged retry topics all buy time without immediate redelivery.</div>

<svg viewBox="0 0 920 295" class="sc-svg mt-1">
<g v-click class="sc-in" style="--d:.08s">
<rect x="20" y="20" width="280" height="250" rx="16" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" />
<text x="160" y="50" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Amazon SQS</text>
<rect x="45" y="75" width="230" height="50" rx="10" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
<text x="160" y="105" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Raise visibility timeout</text>
<text x="160" y="155" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">per failed attempt</text>
<text x="160" y="185" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">message stays hidden</text>
<text x="160" y="230" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">until timeout elapses</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<rect x="320" y="20" width="280" height="250" rx="16" fill="rgba(216,180,254,0.08)" stroke="#d8b4fe" />
<text x="460" y="50" text-anchor="middle" fill="#e9d5ff" style="font-size: 14px" font-weight="800">RabbitMQ</text>
<rect x="345" y="75" width="230" height="44" rx="10" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
<text x="460" y="102" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Retry queue + TTL</text>
<path d="M460 130 V155" stroke="#d8b4fe" stroke-width="2" />
<rect x="345" y="160" width="230" height="44" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="460" y="187" text-anchor="middle" fill="#fda4af" style="font-size: 12px">TTL expires → DLX</text>
<text x="460" y="235" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">back to main exchange</text>
</g>
<g v-click class="sc-in" style="--d:.16s">
<rect x="620" y="20" width="280" height="250" rx="16" fill="rgba(52,211,153,0.08)" stroke="#34d399" />
<text x="760" y="50" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Kafka</text>
<rect x="645" y="75" width="230" height="36" rx="8" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
<text x="760" y="98" text-anchor="middle" fill="#d5e0ee" style="font-size: 11px">orders.retry.1m</text>
<path d="M760 118 V138" stroke="#34d399" stroke-width="2" />
<rect x="645" y="140" width="230" height="36" rx="8" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
<text x="760" y="163" text-anchor="middle" fill="#d5e0ee" style="font-size: 11px">orders.retry.10m</text>
<path d="M760 183 V203" stroke="#fb7185" stroke-width="2" />
<rect x="645" y="205" width="230" height="40" rx="8" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
<text x="760" y="230" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">orders.DLQ</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

هر بروکر تأخیر ⁨Retry⁩ را جور دیگری پیاده می‌کند. در ⁨SQS⁩ روی هر تلاش ناموفق می‌توانید ⁨Visibility Timeout⁩ همان پیام را بالاتر ببرید تا تا مدت مشخص دیده نشود و دوباره تحویل داده نشود.

در ⁨RabbitMQ⁩ پیام شکست‌خورده را به صف‌های ⁨Retry⁩ با ⁨TTL⁩ می‌فرستید؛ وقتی ⁨TTL⁩ تمام شد، از مسیر ⁨Dead Letter Exchange⁩ به ⁨Exchange⁩ یا صف اصلی برمی‌گردد.

در ⁨Kafka⁩ معمولاً ⁨Topic⁩های مرحله‌ای مثل ⁨orders.retry.1m⁩، بعد ⁨orders.retry.10m⁩، و در نهایت ⁨orders.DLQ⁩ می‌سازند. ⁨Topic⁩ اصلی جلو می‌رود و ⁨Retry⁩های تأخیری جداگانه مصرف می‌شوند. این همان الگوی تأخیر مرحله‌ای است که منبع درس توصیف می‌کند.

</div>
-->

---
layout: default
class: sc
section: Metadata
---

<div class="sc-kicker">DLQ Message · Context</div>

# Contextual Metadata for DLQ Messages

<div class="sc-lead">Keep the original payload byte-for-byte. Attach debugging headers — a bare body is not enough.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div class="sc-card good sc-in" style="--d:.08s; padding: 0.7rem 0.85rem">
<div class="sc-chip good" style="font-size: 0.6rem">Payload fidelity</div>
<div class="sc-card-sub mt-2" style="font-size: 0.82rem; line-height: 1.5">Preserve the original payload completely unchanged for reproducible debugging and faithful replay</div>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.7rem 0.85rem; border-color: rgba(216,180,254,0.45)">
<div class="sc-chip" style="font-size: 0.6rem; border-color: rgba(216,180,254,0.5); color: #e9d5ff">Essential headers</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.55">
Source origin · attempt count · first/last failure time · error / stack summary · consumer version
</div>
</div>
</div>

<div v-click class="sc-card sc-in mt-3" style="--d:.12s; padding: 0.7rem 1rem">
<div style="display:flex; gap:0.75rem; flex-wrap:wrap; justify-content:center">
<span class="sc-chip gold" style="font-size: 0.62rem">queue / topic / partition / offset</span>
<span class="sc-chip" style="font-size: 0.62rem; border-color: rgba(244,193,74,0.45); color: #fde68a">attempts</span>
<span class="sc-chip bad" style="font-size: 0.62rem">error summary</span>
<span class="sc-chip teal" style="font-size: 0.62rem">deploy version</span>
<span class="sc-chip" style="font-size: 0.62rem; border-color: rgba(216,180,254,0.5); color: #e9d5ff">RabbitMQ x-death</span>
</div>
</div>
<!--
<div dir="rtl" lang="fa">

فقط بدنه‌ی پیام برای اشکال‌زدایی کافی نیست. قانون مهم: ⁨Payload⁩ اصلی را کاملاً بدون تغییر نگه دارید تا هم بازتولید باگ ممکن باشد و هم ⁨Replay⁩ وفادار بماند.

فراداده‌ی ضروری را در هدرها بچسبانید: مبدأ—صف، ⁨Topic⁩، ⁨Partition⁩، ⁨Offset⁩—تعداد کل تلاش‌ها، زمان اولین و آخرین شکست، خلاصه‌ی خطا یا ⁨Stack⁩، و نسخه‌ی استقرار مصرف‌کننده. در ⁨RabbitMQ⁩ هدر خودکار ⁨x-death⁩ بخشی از همین تاریخچه‌ی مرگ پیام را ثبت می‌کند و برای تشخیص مسیر مفید است.

</div>
-->

---
layout: default
class: sc
section: Security
---

<div class="sc-kicker">Security · Production Data</div>

# Security and Privacy in DLQs

<div class="sc-lead">A DLQ holds raw user, financial, and business payloads — treat it like any other production data store.</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="280" y="20" width="360" height="70" rx="14" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
<text x="460" y="50" text-anchor="middle" fill="#fda4af" style="font-size: 15px" font-weight="800">DLQ = production data store</text>
<text x="460" y="72" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">raw PII · payments · business events</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<rect x="40" y="120" width="260" height="130" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
<text x="170" y="160" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">RBAC</text>
<text x="170" y="190" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Strict read access</text>
<text x="170" y="215" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Strict replay rights</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<rect x="330" y="120" width="260" height="130" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
<text x="460" y="160" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Audit logging</text>
<text x="460" y="190" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Who inspected</text>
<text x="460" y="215" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">What was replayed</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<rect x="620" y="120" width="260" height="130" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="750" y="155" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="800">No raw dumps</text>
<text x="750" y="185" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Do not log full bodies</text>
<text x="750" y="210" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">unless policy allows</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

⁨DLQ⁩ را مثل یک فروشگاه داده‌ی پروداکشن ببینید: همان ⁨Payload⁩های خام کاربر، مالی، و کسب‌وکار آنجا نشسته‌اند. دسترسی خواندن و ⁨Replay⁩ باید با ⁨RBAC⁩ سخت‌گیرانه کنترل شود.

هر بازرسی و بازپخش باید در ⁨Audit Log⁩ ثبت شود. ریختن بدنه‌ی کامل پیام در لاگ‌های مشاهده‌پذیری رمزنشده ممنوع است، مگر سیاست حاکمیت داده صریحاً اجازه دهد. قرنطینه به‌معنای نادیده‌گرفتن حریم خصوصی نیست.

</div>
-->

---
layout: default
class: sc
section: Observability
---

<div class="sc-kicker">Ops · Metrics · Retention · Ownership</div>

# DLQ Observability Posture

<div class="sc-lead">Watch count, arrival rate, and oldest age — then fund retention and assign a clear owner.</div>

<svg viewBox="0 0 920 285" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="30" y="20" width="270" height="95" rx="14" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
<text x="165" y="55" text-anchor="middle" fill="#e9d5ff" style="font-size: 14px" font-weight="800">Message count</text>
<text x="165" y="82" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">How big is the backlog?</text>
</g>
<g class="sc-in" style="--d:.1s">
<rect x="325" y="20" width="270" height="95" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="460" y="55" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Arrival rate</text>
<text x="460" y="82" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Spikes → bad deploy / schema</text>
</g>
<g class="sc-in" style="--d:.14s">
<rect x="620" y="20" width="270" height="95" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="755" y="55" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="800">Oldest message age</text>
<text x="755" y="82" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Are we ignoring the DLQ?</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<rect x="30" y="140" width="420" height="120" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
<text x="240" y="175" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Retention gotcha</text>
<text x="240" y="205" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">DLQ retention &gt; source retention</text>
<text x="240" y="230" text-anchor="middle" fill="#fda4af" style="font-size: 12px">SQS keeps original enqueue time</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<rect x="480" y="140" width="410" height="120" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
<text x="685" y="180" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Clear ownership</text>
<text x="685" y="210" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">One team per DLQ</text>
<text x="685" y="235" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Pair each source queue with its DLQ</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

سه متریک کلیدی برای ⁨DLQ⁩: تعداد پیام، نرخ ورود—اوج ناگهانی اغلب یعنی استقرار خراب یا تغییر ⁨Schema⁩ بالادستی—و سن قدیمی‌ترین پیام که نشان می‌دهد آیا ⁨DLQ⁩ را فراموش کرده‌اید یا نه.

سیاست نگهداری باید از نگهداری صف مبدأ بیشتر باشد. نکته‌ی مهم ⁨SQS⁩: وقتی پیام به ⁨DLQ⁩ می‌رود، زمان ⁨Enqueue⁩ اصلی‌اش حفظ می‌شود؛ پس عمر باقی‌مانده کوتاه‌تر از چیزی است که فکر می‌کنید.

مالکیت را شفاف کنید: بهترین الگو این است که هر صف مبدأ ⁨DLQ⁩ اختصاصی خودش را داشته باشد و یک تیم مشخص مسئولش باشد.

</div>
-->

---
layout: default
class: sc
section: Recovery
---

<div class="sc-kicker">Recovery · Investigate · Fix · Replay</div>

# The Three-Step Recovery Lifecycle

<div class="sc-lead">Parked messages are not finished work — triage, repair the cause, then put them back carefully.</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="40" width="240" height="180" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="160" y="80" text-anchor="middle" fill="#fde68a" style="font-size: 28px" font-weight="800">1</text>
<text x="160" y="120" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="800">Investigate</text>
<text x="160" y="150" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Group by error class</text>
<text x="160" y="175" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">payload · refs · rules</text>
<text x="160" y="195" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">bugs · dependency outage</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<path d="M295 130 H345" stroke="#5eead4" stroke-width="2.4" />
<polygon points="345,125 357,130 345,135" fill="#5eead4" />
<rect x="365" y="40" width="240" height="180" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
<text x="485" y="80" text-anchor="middle" fill="#99f6e4" style="font-size: 28px" font-weight="800">2</text>
<text x="485" y="120" text-anchor="middle" fill="#99f6e4" style="font-size: 16px" font-weight="800">Fix</text>
<text x="485" y="155" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Consumer hotfix</text>
<text x="485" y="178" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Producer correction</text>
<text x="485" y="201" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Wait for dependency</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<path d="M620 130 H670" stroke="#34d399" stroke-width="2.4" />
<polygon points="670,125 682,130 670,135" fill="#34d399" />
<rect x="690" y="40" width="200" height="180" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="790" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size: 28px" font-weight="800">3</text>
<text x="790" y="125" text-anchor="middle" fill="#a7f3d0" style="font-size: 16px" font-weight="800">Replay</text>
<text x="790" y="160" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">SQS redrive</text>
<text x="790" y="185" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">or custom scripts</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

چرخه‌ی عملیاتی بازیابی سه گام دارد. اول ⁨Investigate⁩: خطاها را دسته‌بندی کنید—⁨Payload⁩ معیوب، رکورد ارجاعی گم‌شده، نقض قانون کسب‌وکار، باگ مصرف‌کننده، یا قطعی طولانی وابستگی.

دوم ⁨Fix⁩: علت اصلی را درست کنید—⁧Hotfix⁩ مصرف‌کننده، اصلاح ⁨Producer⁩ بالادستی، یا صبر تا سرویس خارجی برگردد.

سوم ⁨Replay⁩: پیام‌ها را به خط لوله‌ی اصلی برگردانید؛ مثلاً با قابلیت ⁨Redrive⁩ در ⁨SQS DLQ⁩ یا اسکریپت‌های بازپخش سفارشی برای بروکرهای دیگر. بدون این سه گام، ⁨DLQ⁩ فقط انبار فراموشی است.

</div>
-->

---
layout: default
class: sc
section: Safe replay
---

<div class="sc-kicker">Replay · Prerequisites</div>

# Prerequisites for Safe Replay

<div class="sc-lead">Fix first. Stay idempotent. Throttle the flood — or recovered systems collapse again.</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
<g v-click class="sc-in" style="--d:.08s">
<rect x="40" y="35" width="840" height="65" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="460" y="62" text-anchor="middle" fill="#fda4af" style="font-size: 15px" font-weight="800">1 · Never replay before the fix is deployed</text>
<text x="460" y="85" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Messages fail again and bounce straight back into the DLQ</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<rect x="40" y="120" width="840" height="65" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="460" y="147" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">2 · Consumers must be idempotent</text>
<text x="460" y="170" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Partial work before failure must not duplicate side effects on re-run</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<rect x="40" y="205" width="840" height="65" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="460" y="232" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">3 · Rate-limit and batch-throttle replay</text>
<text x="460" y="255" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Avoid flooding downstream services that just recovered</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

قواعد بازپخش امن سه‌تاست. اول: قبل از استقرار اصلاح، ⁨Replay⁩ نکنید؛ وگرنه پیام‌ها فوراً دوباره شکست می‌خورند و مستقیم به ⁨DLQ⁩ برمی‌گردند.

دوم: مصرف‌کننده‌ها باید ⁨Idempotent⁩ باشند. اگر قبل از شکست بخشی از کار انجام شده، اجرای دوباره نباید اثر جانبی تکراری بسازد—مثل شارژ دوباره یا ثبت دوبل سفارش.

سوم: ⁨Rate Limiting⁩ و محدودسازی دسته‌ای اعمال کنید تا موج پیام‌های بازپخش‌شده سرویس‌های تازه‌بهبودیافته را دوباره زمین نزند. ⁨Replay⁩ بدون ترمز خودش یک حمله‌ی ترافیکی داخلی است.

</div>
-->

---
layout: default
class: sc
section: Prune
---

<div class="sc-kicker">Prune · Not Everything Replays</div>

# Pruning Obsolete DLQ Messages

<div class="sc-lead">Business reality may expire while a message sits in quarantine — validate relevance before replay.</div>

<svg viewBox="0 0 920 285" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="60" y="40" width="200" height="90" rx="14" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
<text x="160" y="80" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="800">DLQ message</text>
<text x="160" y="105" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">order still pending?</text>
</g>
<g class="sc-in" style="--d:.1s">
<path d="M280 85 H340" stroke="#93a6bd" stroke-width="2" />
<polygon points="340,80 352,85 340,90" fill="#93a6bd" />
<rect x="360" y="30" width="220" height="110" rx="14" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
<text x="470" y="70" text-anchor="middle" fill="#e9d5ff" style="font-size: 14px" font-weight="800">Validate relevance</text>
<text x="470" y="98" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">cancelled? stock gone?</text>
<text x="470" y="120" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">window expired?</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<path d="M590 70 H650" stroke="#34d399" stroke-width="2" />
<polygon points="650,65 662,70 650,75" fill="#34d399" />
<rect x="670" y="25" width="210" height="55" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="775" y="58" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Replay if still valid</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<path d="M590 115 H650" stroke="#fb7185" stroke-width="2" />
<polygon points="650,110 662,115 650,120" fill="#fb7185" />
<rect x="670" y="100" width="210" height="55" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="775" y="133" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="800">Discard if obsolete</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<rect x="100" y="185" width="720" height="75" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="460" y="215" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Audit every discard</text>
<text x="460" y="240" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">message ID · origin · drop reason · authorizing operator</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

همه‌ی پیام‌های ⁨DLQ⁩ نباید بازپخش شوند. در مدت قرنطینه ممکن است شرایط کسب‌وکار منقضی شده باشد—مثلاً سفارش لغو شده یا موجودی از دست رفته است.

قبل از ⁨Replay⁩ مرتبط‌بودن پیام را اعتبارسنجی کنید. اگر منسوخ است، انتخابی دور بیندازید و برای هر دورریختن ⁨Audit Log⁩ بنویسید: شناسه‌ی پیام، مبدأ، دلیل حذف، و اپراتور مجاز. دورریختن بدون ردپا همان از‌دست‌رفتن خاموشی است که می‌خواستیم از آن فرار کنیم.

</div>
-->

---
layout: default
class: sc
section: Ordering
---

<div class="sc-kicker">Ordering · Head-of-Line Conflict</div>

# The Message Ordering Conflict

<div class="sc-lead">Quarantining one event can let later events for the same entity race ahead — and break state.</div>

<svg viewBox="0 0 920 295" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<text x="200" y="30" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="700">Intended FIFO</text>
<rect x="40" y="50" width="150" height="44" rx="10" fill="rgba(216,180,254,0.2)" stroke="#d8b4fe" />
<text x="115" y="77" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">OrderCreated</text>
<path d="M200 72 H240" stroke="#93a6bd" stroke-width="2" />
<rect x="250" y="50" width="150" height="44" rx="10" fill="rgba(216,180,254,0.2)" stroke="#d8b4fe" />
<text x="325" y="77" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">OrderPaid</text>
</g>
<g v-click class="sc-in" style="--d:.1s">
<path d="M115 105 V140" stroke="#fb7185" stroke-width="2" />
<rect x="30" y="145" width="170" height="55" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
<text x="115" y="170" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="800">Fails → DLQ</text>
<text x="115" y="188" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">quarantined</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<path d="M325 105 V140" stroke="#34d399" stroke-width="2" />
<rect x="250" y="145" width="170" height="55" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="335" y="170" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="800">Succeeds</text>
<text x="335" y="188" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">main stream</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<rect x="480" y="50" width="400" height="200" rx="16" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="680" y="100" text-anchor="middle" fill="#fda4af" style="font-size: 15px" font-weight="800">State inconsistency</text>
<text x="680" y="140" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">Payment recorded</text>
<text x="680" y="168" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">for an order that was</text>
<text x="680" y="196" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">never created in state</text>
<text x="680" y="230" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">Strict FIFO ↔ out-of-band quarantine</text>
</g>
</svg>
<!--
<div dir="rtl" lang="fa">

تعارض ترتیب این‌جاست: ⁨OrderCreated⁩ شکست می‌خورد و به ⁨DLQ⁩ می‌رود؛ بعد ⁨OrderPaid⁩ روی جریان اصلی موفق می‌شود. سیستم پرداخت سفارشی را ثبت می‌کند که هرگز به‌عنوان ایجادشده در وضعیت ذخیره نشده—ناسازگاری شدید حالت.

این همان تعارض معماری بین خطوط لوله‌ی سخت‌گیرانه‌ی ⁨FIFO⁩ و قرنطینه‌ی خارج‌ازباند است. ⁨DLQ⁩ جریان را باز می‌کند، ولی ترتیب منطقی موجودیت را می‌شکند مگر صریحاً برایش طراحی کنید.

</div>
-->

---
layout: default
class: sc
section: Mitigate
---

<div class="sc-kicker">Ordering · Mitigation Strategies</div>

# Mitigating Ordered-Stream Failures

<div class="sc-lead">Pick the trade-off your consistency needs: isolate the key, tolerate disorder, or pause the partition.</div>

<div class="sc-grid-3 mt-2" style="gap: 0.55rem">
<div v-click class="sc-card sc-in" style="--d:.08s; padding: 0.75rem 0.8rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.6rem">Key-level blocking</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.5">Park later events for the failing key/entity aside; let independent keys keep flowing</div>
</div>
<div v-click class="sc-card sc-in" style="--d:.12s; padding: 0.75rem 0.8rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.6rem">Consumer tolerance</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.5">State checks or version constraints reject or buffer out-of-sequence events</div>
</div>
<div v-click class="sc-card sc-in" style="--d:.16s; padding: 0.75rem 0.8rem; border-color: rgba(251,113,133,0.45)">
<div class="sc-chip bad" style="font-size: 0.6rem">Stop / pause partition</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.5">When correctness beats availability: halt consumption and alert on-call</div>
</div>
</div>

<div v-click class="sc-card sc-in mt-3" style="--d:.14s; padding: 0.65rem 1rem; text-align: center; border-color: rgba(216,180,254,0.4)">
<div style="font-size: 0.88rem; color: #e9d5ff; font-weight: 700">Design the ordering trade-off explicitly — DLQ alone does not preserve FIFO semantics</div>
</div>
<!--
<div dir="rtl" lang="fa">

سه معماری اصلی برای آشتی ترتیب با قرنطینه‌ی ⁨DLQ⁩ وجود دارد. ⁨Key-level Blocking⁩: رویدادهای بعدی همان کلید یا موجودیت را به یک صف کناری بفرستید، ولی کلیدهای مستقل را آزاد بگذارید تا ادامه دهند.

⁨Consumer Tolerance⁩: در مصرف‌کننده بررسی وضعیت یا قید نسخه بگذارید تا رویداد خارج‌ازترتیب را رد یا بافر کند.

و وقتی صحت از دسترس‌پذیری مهم‌تر است: مصرف پارتیشن را متوقف کنید و به ⁨On-call⁩ هشدار دهید. ⁨DLQ⁩ به‌تنهایی معنای ⁨FIFO⁩ را حفظ نمی‌کند؛ مبادله‌ی ترتیب را باید صریح طراحی کنید.

</div>
-->

---
layout: default
class: sc
section: Checklist
---

<div class="sc-kicker">Close · Design Checklist</div>

# DLQ Design Checklist

<div class="sc-lead">Classify · preserve · monitor · replay carefully · decide ordering up front.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.45rem 0.7rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.52rem">Classify errors</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Backoff transient · shunt permanent to DLQ immediately</div>
</div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.45rem 0.7rem; border-color: rgba(216,180,254,0.45)">
<div class="sc-chip" style="font-size: 0.52rem; border-color: rgba(216,180,254,0.5); color: #e9d5ff">Payload + metadata</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Unchanged body · rich error headers for debugging</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.45rem 0.7rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.52rem">Observe &amp; own</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Count · arrival spikes · oldest age · generous retention · team owner</div>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.45rem 0.7rem; border-color: rgba(52,211,153,0.45)">
<div class="sc-chip good" style="font-size: 0.52rem">Replay with care</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Fix first · idempotency · rate-limit · audit discards</div>
</div>
</div>

<div v-click class="sc-card sc-in mt-2" style="--d:.14s; padding: 0.55rem 0.85rem; text-align: center; border-color: rgba(251,113,133,0.4)">
<div style="font-size: 0.85rem; color: #fda4af; font-weight: 700">Ordering is a deliberate trade-off — isolate keys, tolerate disorder, or pause for correctness</div>
</div>

<div v-click class="sc-card good sc-in mt-2" style="--d:.16s; padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.82rem; color: #a7f3d0">DLQ = quarantine without silent loss — not a trash can, not an infinite retry loop</div>
</div>
<!--
<div dir="rtl" lang="fa">

چک‌لیست پایانی معماری ⁨DLQ⁩ را جمع کنیم: خطاها را طبقه‌بندی کنید—گذرا را با ⁨Backoff⁩ تکرار کنید، دائمی را فوری به ⁨DLQ⁩ بفرستید. یکپارچگی ⁨Payload⁩ را با هدرهای خطای زمینه‌دار حفظ کنید.

اوج نرخ ورود را پایش کنید، نگهداری سخاوتمند بگذارید، و مالکیت سخت‌گیرانه برای هر صف داشته باشید. ⁨Replay⁩ را با احتیاط انجام دهید: اول اصلاح، بعد اطمینان از ⁨Idempotency⁩، محدودسازی نرخ، و ثبت دورریختن‌ها.

و صریحاً برای مبادله‌ی ترتیب طراحی کنید—بسته به نیاز سازگاری، کلید را ایزوله کنید، بی‌ترتیبی را تحمل کنید، یا پارتیشن را متوقف کنید. ⁨DLQ⁩ قرنطینه بدون از‌دست‌رفتن خاموش است؛ نه سطل زباله، نه حلقه‌ی بی‌نهایت ⁨Retry⁩. ممنون که تا پایان همراه بودید.

</div>
-->
