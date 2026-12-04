---
theme: default
title: Long Polling
info: |
  Long Polling: Near-Real-Time over Plain HTTP —
  System Design Fundamentals, Session 34.
  A Persian-narrated educational video covering short-polling trade-offs,
  held HTTP request chains, hold timeouts, async server concurrency,
  distributed wakeup via message brokers, event stores and cursors,
  timeout hierarchy, backoff with jitter, and ideal use cases.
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
  ogTitle: Long Polling
  ogDescription: Near-Real-Time Updates over Plain HTTP
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 50%">
<div class="sc-kicker">System Design Foundations · Session 34</div>
<h1 style="font-size: 2.45rem; line-height: 1.05">Long Polling:<br><span style="color:#99f6e4">Near-Real-Time over Plain HTTP</span></h1>
<div class="mt-3 text-base muted leading-snug">Regular Polling vs. Long Polling · Push-like behavior without a permanent connection</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip teal" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Held HTTP</span>
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Cursors</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">Brokers</span>
<span class="sc-chip good" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Timeouts</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 420 280" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="18" y="90" width="100" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="68" y="122" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Client</text>
<text x="68" y="142" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">GET ?after=</text>
</g>
<g class="sc-in" style="--d:.2s">
<path d="M128 125 H175" stroke="#5eead4" stroke-width="2.2" />
<polygon points="175,120 187,125 175,130" fill="#5eead4" />
<rect x="195" y="70" width="120" height="140" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="255" y="110" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">Server</text>
<rect x="210" y="128" width="90" height="52" rx="10" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="1.6" stroke-dasharray="5 3" />
<text x="255" y="152" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">Held</text>
<text x="255" y="170" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">waiting…</text>
</g>
<g class="sc-in" style="--d:.36s">
<path d="M325 125 H370" stroke="#f4c14a" stroke-width="2.2" stroke-dasharray="4 3" />
<polygon points="370,120 382,125 370,130" fill="#f4c14a" />
<text x="348" y="112" text-anchor="middle" fill="#fde68a" style="font-size: 10px" font-weight="700">later</text>
</g>
<g class="sc-in" style="--d:.48s">
<rect x="40" y="230" width="340" height="36" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.3" />
<text x="210" y="253" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px" font-weight="600">Push-like updates · no permanent socket</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام و خوش اومدید به جلسه‌ی سی‌وچهارم از مجموعه‌ی ⁨System Design Foundations⁩. موضوع این ویدیو ⁨Long Polling⁩ است: چطور نزدیکِ بلادرنگ بودن را روی ⁨HTTP⁩ معمولی به‌دست بیاوریم، بدون اینکه یک اتصال دائمی مثل ⁨WebSocket⁩ باز نگه داریم.

مشکل ساده به‌نظر می‌رسد ولی در مقیاس سخت می‌شود. کلاینت باید نوتیفیکیشن تازه بگیرد—پیام جدید، وضعیت جاب، یا آماده‌شدن یک گزارش. اگر هر چند ثانیه یک‌بار سرور را بزند، بیشتر پاسخ‌ها خالی‌اند و سرور زیر بار درخواست‌های بی‌فایده می‌ماند. اگر کمتر بپرسد، تأخیر به‌روزرسانی بالا می‌رود و حس زنده‌بودن سیستم از بین می‌رود.

⁨Long Polling⁩ راه میانی است: درخواست ⁨HTTP⁩ استاندارد می‌فرستید، و اگر داده‌ای نبود سرور همان درخواست را نگه می‌دارد تا رویداد برسد یا تایم‌اوت بخورد. حس پوش می‌گیرید، ولی زیرساخت همان درخواست-پاسخ آشناست. در حدود ۱۲ تا ۱۵ دقیقه‌ی آینده این الگو را از تعریف تا مقیاس‌پذیری توزیع‌شده، ⁨Cursor⁩، سلسله‌مراتب تایم‌اوت، و ⁨Backoff⁩ مرور می‌کنیم—با تمرکز روی چیزهایی که در پروداکشن واقعاً می‌شکنند.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Problem · Short Polling</div>

# The Dilemma of Short Polling

<div class="sc-lead">High server load versus high latency — regular polling forces an awkward choice.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.65rem">
<div class="sc-card bad sc-in" style="--d:.08s; padding: 0.7rem 0.85rem" v-click>
<div class="sc-chip bad" style="font-size: 0.68rem; padding: 0.06rem 0.45rem">Poll often · 5s</div>
<div class="sc-card-title mt-2" style="font-size: 1rem; color: #fecaca">100,000 clients → ~20,000 req/s</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Most responses empty when notifications are rare. Constant CPU and network waste.</div>
<svg viewBox="0 0 320 72" class="sc-svg mt-2">
<rect x="8" y="18" width="44" height="36" rx="7" fill="rgba(251,113,133,0.15)" stroke="#fb7185" stroke-width="1.2" />
<text x="30" y="41" text-anchor="middle" fill="#fecaca" style="font-size: 10px" font-weight="700">GET</text>
<rect x="62" y="18" width="44" height="36" rx="7" fill="rgba(251,113,133,0.15)" stroke="#fb7185" stroke-width="1.2" />
<text x="84" y="41" text-anchor="middle" fill="#fecaca" style="font-size: 10px" font-weight="700">∅</text>
<rect x="116" y="18" width="44" height="36" rx="7" fill="rgba(251,113,133,0.15)" stroke="#fb7185" stroke-width="1.2" />
<text x="138" y="41" text-anchor="middle" fill="#fecaca" style="font-size: 10px" font-weight="700">∅</text>
<rect x="170" y="18" width="44" height="36" rx="7" fill="rgba(251,113,133,0.15)" stroke="#fb7185" stroke-width="1.2" />
<text x="192" y="41" text-anchor="middle" fill="#fecaca" style="font-size: 10px" font-weight="700">∅</text>
<rect x="224" y="18" width="44" height="36" rx="7" fill="rgba(52,211,153,0.15)" stroke="#34d399" stroke-width="1.2" />
<text x="246" y="41" text-anchor="middle" fill="#a7f3d0" style="font-size: 10px" font-weight="700">OK</text>
<rect x="278" y="18" width="34" height="36" rx="7" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.2" stroke-dasharray="3 2" />
<text x="295" y="41" text-anchor="middle" fill="#fda4af" style="font-size: 10px">…</text>
</svg>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.7rem 0.85rem; border-color: rgba(244,193,74,0.45)" v-click>
<div class="sc-chip gold" style="font-size: 0.68rem; padding: 0.06rem 0.45rem">Poll slowly · 10s</div>
<div class="sc-card-title mt-2" style="font-size: 1rem; color: #fde68a">Updates delayed up to 10s</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Event sits on the server while the client is offline between polls.</div>
<svg viewBox="0 0 320 72" class="sc-svg mt-2">
<rect x="20" y="14" width="80" height="44" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.2" />
<text x="60" y="41" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="700">Client</text>
<rect x="130" y="14" width="160" height="44" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.2" />
<text x="210" y="34" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">Event ready</text>
<text x="210" y="50" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">waiting for next poll…</text>
</svg>
</div>
</div>

<div class="sc-card bad sc-in mt-2" style="--d:.34s; padding: 0.55rem 0.85rem; text-align: center" v-click>
<div style="font-size: 0.88rem; color: #fecaca; font-weight: 600">The unavoidable trade-off: <span style="color:#fde68a">High server load</span> vs. <span style="color:#fde68a">High latency</span></div>
</div>

<!--
<div dir="rtl">

⁨Short Polling⁩ یا پولینگ کوتاه را با عدد ببینیم—چون اینجا شهود کافی نیست. فرض کنید صدهزار کلاینت هر پنج ثانیه یک‌بار می‌پرسند «چیزی جدید هست؟». این یعنی حدود بیست‌هزار درخواست در ثانیه—حتی وقتی نوتیفیکیشن‌ها کمیاب‌اند و بیشترِ پاسخ‌ها خالی برمی‌گردند. سرور برای هیچ، ⁨CPU⁩، شبکه، و ظرفیت ⁨Load Balancer⁩ را می‌سوزاند.

اگر فاصله را به ده ثانیه ببرید، بار کمتر می‌شود، ولی به‌روزرسانی ممکن است تا ده ثانیه دیر برسد؛ رویدادی که همین الان روی سرور آماده است، تا پول بعدی کلاینت معطل می‌ماند. کاربر حس می‌کند سیستم کند است، در حالی که داده از قبل آماده بوده.

این معامله‌ی اجباری است: یا بار بالا، یا تأخیر بالا. نمی‌توانید هم‌زمان فاصله را خیلی کوتاه و بار را خیلی پایین نگه دارید. دقیقاً همین دوراهی ما را به سمت ⁨Long Polling⁩ می‌کشاند—جایی که درخواست می‌ماند تا خبری باشد، نه اینکه کورکورانه تکرار شود.

</div>
-->

---
layout: default
class: sc
section: Concept
---

<div class="sc-kicker">Concept · Definition</div>

# What Is Long Polling?

<div class="sc-lead">A chain of standard HTTP requests — not one permanent connection.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.7rem; align-items: start">
<div>
<div class="sc-list" style="gap: 0.35rem">
<div class="item sc-in" style="--d:.08s; font-size: 0.86rem; padding: 0.4rem 0.55rem 0.4rem 1.75rem !important">Client asks: <code>GET /notifications?after=42</code></div>
<div class="item sc-in" style="--d:.16s; font-size: 0.86rem; padding: 0.4rem 0.55rem 0.4rem 1.75rem !important">If no data: server <span style="color:#fde68a">holds</span> the request</div>
<div class="item sc-in" style="--d:.24s; font-size: 0.86rem; padding: 0.4rem 0.55rem 0.4rem 1.75rem !important">Responds on: <span style="color:#99f6e4">new event</span> OR <span style="color:#c7d2fe">timeout</span></div>
<div class="item sc-in" style="--d:.32s; font-size: 0.86rem; padding: 0.4rem 0.55rem 0.4rem 1.75rem !important">Client immediately reconnects with latest cursor</div>
</div>
</div>
<svg viewBox="0 0 440 220" class="sc-svg sc-in" style="--d:.2s">
<text x="70" y="22" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">Client</text>
<text x="320" y="22" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">Server</text>
<line x1="70" y1="32" x2="70" y2="210" stroke="#2a3f5c" stroke-width="1.2" />
<line x1="320" y1="32" x2="320" y2="210" stroke="#2a3f5c" stroke-width="1.2" />
<path d="M80 55 H300" stroke="#5eead4" stroke-width="1.8" />
<polygon points="300,50 312,55 300,60" fill="#5eead4" />
<text x="190" y="48" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="600">GET ?after=42</text>
<rect x="280" y="70" width="80" height="70" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="1.4" stroke-dasharray="4 3" />
<text x="320" y="100" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">hold</text>
<text x="320" y="118" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">wait / timeout</text>
<path d="M300 155 H80" stroke="#f4c14a" stroke-width="1.8" />
<polygon points="80,150 68,155 80,160" fill="#f4c14a" />
<text x="190" y="148" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="600">events or empty</text>
<path d="M80 185 H300" stroke="#5eead4" stroke-width="1.8" stroke-dasharray="4 3" />
<polygon points="300,180 312,185 300,190" fill="#5eead4" />
<text x="190" y="178" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="600">GET ?after=43 · now</text>
</svg>
</div>

<!--
<div dir="rtl">

⁨Long Polling⁩ را دقیق تعریف کنیم، چون خیلی‌ها آن را با اتصال دائمی اشتباه می‌گیرند. این یک سوکت پایدار مثل ⁨WebSocket⁩ نیست. زنجیره‌ای از درخواست‌های معمولی ⁨HTTP⁩ است که هر کدام ممکن است قبل از پاسخ، مدتی باز بمانند و بعد بسته شوند.

کلاینت می‌گوید: ⁨GET /notifications?after=42⁩—یعنی «رویدادهای بعد از کرسر چهل‌ودو را بده». اگر چیزی نبود، سرور درخواست را نگه می‌دارد؛ وقتی رویداد جدید آمد یا تایم‌اوت زد، پاسخ می‌دهد—گاهی با داده، گاهی خالی. کلاینت بلافاصله با آخرین کرسر دوباره وصل می‌شود و حلقه ادامه پیدا می‌کند.

پس از بیرون شبیه پوش به نظر می‌رسد، ولی از درون همان ⁨HTTP⁩ استاندارد است: قابل‌عبور از پروکسی‌ها، قابل‌لاگ‌شدن مثل بقیه‌ی ⁨API⁩ها، و بدون ارتقای پروتکل. همین سادگی دلیل محبوبیت آن در سیستم‌هایی است که نمی‌خواهند هنوز سراغ استریم دوطرفه بروند.

</div>
-->

---
layout: default
class: sc
section: Lifecycle
---

<div class="sc-kicker">Lifecycle · Three Phases</div>

# The Three Phases of a Long Poll Request

<div class="sc-lead">Check storage → wait asynchronously → respond and reconnect. Never busy-loop.</div>

<svg viewBox="0 0 920 230" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="30" width="260" height="150" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.6" />
<text x="150" y="62" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">Phase 1 · Check</text>
<text x="150" y="95" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">Reliable storage</text>
<text x="150" y="118" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">events after cursor</text>
<text x="150" y="150" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">found? return now</text>
</g>
<path d="M290 105 H330" stroke="#93a6bd" stroke-width="2" class="sc-in" style="--d:.16s" />
<polygon points="330,100 342,105 330,110" fill="#93a6bd" class="sc-in" style="--d:.16s" />
<g class="sc-in" style="--d:.22s">
<rect x="350" y="30" width="260" height="150" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.6" />
<text x="480" y="62" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Phase 2 · Wait</text>
<text x="480" y="95" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">Async pause</text>
<text x="480" y="118" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">bus · DB notify · queue</text>
<text x="480" y="150" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="600">no busy loop</text>
</g>
<path d="M620 105 H660" stroke="#93a6bd" stroke-width="2" class="sc-in" style="--d:.3s" />
<polygon points="660,100 672,105 660,110" fill="#93a6bd" class="sc-in" style="--d:.3s" />
<g class="sc-in" style="--d:.36s">
<rect x="680" y="30" width="220" height="150" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="790" y="62" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Phase 3</text>
<text x="790" y="95" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">Respond</text>
<text x="790" y="118" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">events or empty</text>
<text x="790" y="150" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">client reconnects</text>
</g>
</svg>

<!--
<div dir="rtl">

داخل هندلر درخواست، سه فاز روشن داریم و ترتیبشان مهم است. فاز یک: ابتدا انبار قابل‌اعتماد را برای رویدادهای بعد از کرسر چک کنید. اگر چیزی بود، همان لحظه برگردانید—نیازی به نگه داشتن نیست. خیلی از پیاده‌سازی‌های ضعیف همین چک اولیه را جا می‌اندازند و بی‌خودی صبر می‌کنند.

فاز دو: اگر چیزی نبود، درخواست را به‌صورت ناهمگام نگه دارید. در یک حلقه‌ی شلوغ نچرخید و ⁨CPU⁩ را نسوزانید؛ ⁨Busy Loop⁩ دشمن مقیاس است. بیدار شدن باید از طریق باس رویداد، نوتیفیکیشن دیتابیس، صف، یا سیگنال درون‌پردازشی باشد، یا در نهایت تایم‌اوت.

فاز سه: وقتی رویداد آمد یا تایم‌اوت زد، پاسخ بدهید—با رویدادها یا پاسخ خالی تمیز—و کلاینت فوراً دوباره وصل شود. کل جادو همین چرخه‌ی چک، انتظار ناهمگام، و پاسخ است؛ نه اتصال جادویی جداگانه.

</div>
-->

---
layout: default
class: sc
section: Comparison
---

<div class="sc-kicker">Comparison · Side by Side</div>

# Short Polling vs. Long Polling

<div class="sc-lead">Same HTTP transport — very different operational metrics.</div>

<table class="sc-table mt-2" style="font-size: 0.86rem">
<thead>
<tr>
<th style="width: 24%">Metric</th>
<th class="up" style="width: 38%">Short Polling</th>
<th class="out" style="width: 38%">Long Polling</th>
</tr>
</thead>
<tbody>
<tr>
<td>Request pattern</td>
<td class="up">Fixed interval</td>
<td class="out">One pending held request</td>
</tr>
<tr>
<td>Empty responses</td>
<td class="up">Very common</td>
<td class="out">Occasional (timeout only)</td>
</tr>
<tr>
<td>Latency</td>
<td class="up">Up to interval length</td>
<td class="out">Near-immediate</td>
</tr>
<tr>
<td>Server work</td>
<td class="up">Constant CPU / network</td>
<td class="out">Tied to active events</td>
</tr>
</tbody>
</table>

<div class="sc-card sc-in mt-3" style="--d:.2s; padding: 0.55rem 0.9rem; text-align: center; border-color: rgba(94,234,212,0.4)">
<div style="font-size: 0.88rem; color: #99f6e4; font-weight: 600">Trade request churn for open-connection count — not free, but far less empty traffic</div>
</div>

<!--
<div dir="rtl">

حالا دو تکنیک را کنار هم بگذاریم تا متریک‌های عملیاتی روشن شود. در ⁨Short Polling⁩ الگوی درخواست فاصله‌ی ثابت است؛ پاسخ خالی خیلی رایج است؛ تأخیر تا طول همان فاصله بالا می‌رود؛ و سرور مدام ⁨CPU⁩ و شبکه را برای هیچ مصرف می‌کند—حتی در ساعات خلوت.

در ⁨Long Polling⁩ معمولاً یک درخواست باز و نگه داشته‌شده دارید. پاسخ خالی فقط وقتی تایم‌اوت می‌خورد گاه‌به‌گاه دیده می‌شود. تأخیر نزدیکِ بلادرنگ می‌شود، و کار سرور بیشتر به رویدادهای واقعی گره می‌خورد.

البته رایگان نیست: به‌جای نرخ بالای درخواست، تعداد اتصال باز بالا می‌رود. حافظه، سوکت، و ⁨File Descriptor⁩ را باید بودجه‌بندی کنید. ولی برای بسیاری از محصول‌ها، حذف ترافیک خالیِ مداوم ارزش این مبادله را دارد—مخصوصاً وقتی نوتیفیکیشن‌ها پراکنده و نامنظم‌اند.

</div>
-->

---
layout: default
class: sc
section: Timeout
---

<div class="sc-kicker">Configuration · Hold Timeout</div>

# Choosing the Hold Timeout

<div class="sc-lead">Typical range: <b>20–60 seconds</b> — a common sweet spot is <b>30s</b>.</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-2">
<defs>
<linearGradient id="holdScale" x1="0" y1="0" x2="1" y2="0">
<stop offset="0%" stop-color="#fb7185" />
<stop offset="35%" stop-color="#f4c14a" />
<stop offset="65%" stop-color="#34d399" />
<stop offset="100%" stop-color="#fb7185" />
</linearGradient>
</defs>
<rect x="60" y="70" width="800" height="28" rx="14" fill="url(#holdScale)" opacity="0.85" />
<text x="100" y="50" fill="#fda4af" style="font-size: 13px" font-weight="700">Too short</text>
<text x="460" y="50" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="700">Sweet spot · 20–60s</text>
<text x="820" y="50" text-anchor="end" fill="#fda4af" style="font-size: 13px" font-weight="700">Too long</text>
<line x1="200" y1="68" x2="200" y2="108" stroke="#eaf0f8" stroke-width="2" />
<line x1="720" y1="68" x2="720" y2="108" stroke="#eaf0f8" stroke-width="2" />
<circle cx="420" cy="84" r="10" fill="#0a141f" stroke="#fde68a" stroke-width="2.5" />
<text x="420" y="130" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">e.g. 30s</text>
<text x="100" y="165" fill="#93a6bd" style="font-size: 12px">frequent reconnects → high request volume</text>
<text x="820" y="165" text-anchor="end" fill="#93a6bd" style="font-size: 12px">proxy limits · slow dead detection</text>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div class="sc-card bad sc-in" style="--d:.2s; padding: 0.55rem 0.8rem">
<div class="sc-card-sub" style="font-size: 0.82rem"><span style="color:#fecaca; font-weight:700">Too short</span> → frequent reconnects, back toward high request volume</div>
</div>
<div class="sc-card bad sc-in" style="--d:.28s; padding: 0.55rem 0.8rem">
<div class="sc-card-sub" style="font-size: 0.82rem"><span style="color:#fecaca; font-weight:700">Too long</span> → hits infrastructure limits; dead connections stay undetected</div>
</div>
</div>

<!--
<div dir="rtl">

سرور نمی‌تواند درخواست را تا ابد نگه دارد—نه از نظر محصول و نه از نظر زیرساخت. بازه‌ی معمول نگه داشتن حدود بیست تا شصت ثانیه است؛ مثال رایج سی ثانیه است. اگر خیلی کوتاه باشد، کلاینت‌ها مدام قطع و وصل می‌شوند و دوباره به حجم بالای درخواست نزدیک می‌شوید؛ بخشی از مزیت ⁨Long Polling⁩ از بین می‌رود.

اگر خیلی طولانی باشد، به محدودیت پروکسی و ⁨Load Balancer⁩ می‌خورید، و تشخیص اتصال مرده دیر می‌شود—کلاینتی که تب را بسته یا شبکه را از دست داده، ممکن است هنوز به‌عنوان انتظارکننده در حافظه بماند. منابع یتیم جمع می‌شوند.

پس تایم‌اوت نگه داشتن یک دکمه‌ی تعادل است بین ⁨Churn⁩ اتصال و نامرئی ماندن اتصال‌های مرده. عدد جادویی واحدی نیست، ولی خارج از بازه‌ی بیست تا شصت معمولاً باید دلیل قوی داشته باشید—و تایم‌اوت لایه‌های بالاتر را هم هم‌تراز کنید، که بعداً می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Concurrency
---

<div class="sc-kicker">Servers · Concurrency Model</div>

# Server Concurrency: Threads vs. Event Loops

<div class="sc-lead">Long polling trades request rate for open connections — runtime model decides the cost.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.7rem">
<div class="sc-card bad sc-in" style="--d:.08s; padding: 0.75rem 0.9rem">
<div class="sc-chip bad" style="font-size: 0.68rem; padding: 0.06rem 0.45rem">Thread-per-request</div>
<div class="sc-card-title mt-2" style="font-size: 1rem; color: #fecaca">10,000 waiting = 10,000 blocked OS threads</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Memory waste and thread exhaustion while mostly idle.</div>
<svg viewBox="0 0 320 70" class="sc-svg mt-2">
<rect x="8" y="12" width="50" height="46" rx="6" fill="rgba(251,113,133,0.18)" stroke="#fb7185" />
<rect x="66" y="12" width="50" height="46" rx="6" fill="rgba(251,113,133,0.18)" stroke="#fb7185" />
<rect x="124" y="12" width="50" height="46" rx="6" fill="rgba(251,113,133,0.18)" stroke="#fb7185" />
<rect x="182" y="12" width="50" height="46" rx="6" fill="rgba(251,113,133,0.18)" stroke="#fb7185" />
<text x="260" y="42" fill="#fda4af" style="font-size: 18px" font-weight="800">…</text>
<text x="33" y="40" text-anchor="middle" fill="#fecaca" style="font-size: 10px" font-weight="700">T1</text>
<text x="91" y="40" text-anchor="middle" fill="#fecaca" style="font-size: 10px" font-weight="700">T2</text>
<text x="149" y="40" text-anchor="middle" fill="#fecaca" style="font-size: 10px" font-weight="700">T3</text>
<text x="207" y="40" text-anchor="middle" fill="#fecaca" style="font-size: 10px" font-weight="700">T4</text>
</svg>
</div>
<div class="sc-card good sc-in" style="--d:.2s; padding: 0.75rem 0.9rem">
<div class="sc-chip good" style="font-size: 0.68rem; padding: 0.06rem 0.45rem">Async / Event-driven</div>
<div class="sc-card-title mt-2" style="font-size: 1rem; color: #a7f3d0">Event loops hold 10,000 sockets cheaply</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Node.js · Go goroutines · async Python · reactive JVM · virtual threads · Nginx/OpenResty</div>
<svg viewBox="0 0 320 70" class="sc-svg mt-2">
<circle cx="50" cy="35" r="22" fill="rgba(52,211,153,0.16)" stroke="#34d399" stroke-width="1.6" />
<text x="50" y="40" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="800">Loop</text>
<path d="M80 35 H120" stroke="#5eead4" stroke-width="1.6" />
<rect x="125" y="14" width="170" height="42" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.3" />
<text x="210" y="40" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">many idle sockets</text>
</svg>
</div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.34s; padding: 0.5rem 0.85rem; text-align: center">
<div style="font-size: 0.84rem; color: #d5e0ee">Note: open sockets, memory, and file descriptors are <span style="color:#fde68a">still</span> consumed</div>
</div>

<!--
<div dir="rtl">

مدل همزمانی سرور اینجا حیاتی است؛ خیلی از شکست‌های مقیاس دقیقاً از همین‌جا شروع می‌شود. در سرورهای قدیمیِ یک‌ترد-به‌ازای-هر-درخواست، ده‌هزار کلاینت منتظر یعنی ده‌هزار ترد سیستم‌عامل بلاک‌شده—حافظه هدر می‌رود و به سقف ترد می‌خورید، در حالی که بیشتر وقت فقط منتظرند و کاری نمی‌کنند.

رانتایم‌های ناهمگام و رویدادمحور—⁨Node.js⁩، ⁨Goroutine⁩های ⁨Go⁩، ⁨Python⁩ ناهمگام، ⁨JVM⁩ واکنشی، ⁨Virtual Thread⁩ها، و ⁨Nginx/OpenResty⁩—می‌توانند هزاران درخواست باز را با حلقه‌ی رویداد و بدون قفل کردن ترد سیستم‌عامل نگه دارند. انتظار تبدیل می‌شود به ثبت یک ⁨Callback⁩ یا ⁨Future⁩، نه اشغال یک ترد کامل.

ولی یادتان باشد: سوکت باز، حافظه، و ⁨File Descriptor⁩ هنوز مصرف می‌شوند. ⁨Long Polling⁩ نرخ درخواست را با تعداد اتصال باز عوض می‌کند، نه اینکه هزینه را صفر کند. ظرفیت را با متریک اتصال باز و حافظه پایش کنید، نه فقط با ⁨Requests Per Second⁩.

</div>
-->

---
layout: default
class: sc
section: Handler
---

<div class="sc-kicker">Implementation · Handler Checklist</div>

# Inside the Application Handler

<div class="sc-lead">Six steps that keep long polls correct — and leak-free on disconnect.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem 0.85rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.55rem 0.75rem; border-color: rgba(94,234,212,0.4)">
<div style="font-size: 0.9rem; color: #99f6e4; font-weight: 700">1 · Authenticate &amp; authorize</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.55rem 0.75rem; border-color: rgba(94,234,212,0.4)">
<div style="font-size: 0.9rem; color: #99f6e4; font-weight: 700">2 · Read events after cursor</div>
</div>
<div class="sc-card good sc-in" style="--d:.14s; padding: 0.55rem 0.75rem">
<div style="font-size: 0.9rem; color: #a7f3d0; font-weight: 700">3 · Events found? Return immediately</div>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 0.55rem 0.75rem; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.9rem; color: #fde68a; font-weight: 700">4 · None? Register waiter for user/topic</div>
</div>
<div class="sc-card sc-in" style="--d:.22s; padding: 0.55rem 0.75rem; border-color: rgba(165,180,252,0.45)">
<div style="font-size: 0.9rem; color: #c7d2fe; font-weight: 700">5 · Event or timeout → complete request</div>
</div>
<div class="sc-card bad sc-in" style="--d:.26s; padding: 0.55rem 0.75rem">
<div style="font-size: 0.9rem; color: #fecaca; font-weight: 700">6 · Disconnect? Clean up waiter</div>
</div>
</div>

<!--
<div dir="rtl">

در عمل، هندلر اپلیکیشن باید این شش قدم را تمیز اجرا کند—نه فقط در نمودار معماری. اول احراز هویت و مجوز؛ درخواست بلندمدت جای مناسبی برای دور زدن ⁨AuthZ⁩ نیست. بعد رویدادهای بعد از کرسر را بخوانید. اگر چیزی بود، فوراً برگردانید. اگر نبود، کلاینت را به‌عنوان انتظارکننده برای همان کاربر یا موضوع ثبت کنید.

وقتی رویداد رسید یا تایم‌اوت زد، درخواست را کامل کنید و پاسخ را ببندید. و اگر کلاینت وسط کار قطع شد—تب بسته شد، شبکه افتاد—انتظارکننده را پاک کنید تا نشت منبع نداشته باشید. بدون گام ششم، بعد از چند موج قطعی، حافظه و ساختارهای داخلی پر از ⁨Waiter⁩ یتیم می‌شوند و تدریجاً سرور را خفه می‌کنند. پاکسازی روی قطع اتصال بخشی از قرارداد درست ⁨Long Polling⁩ است، نه یک بهینه‌سازی اختیاری.

</div>
-->

---
layout: default
class: sc
section: Scaling
---

<div class="sc-kicker">Distributed · Routing Problem</div>

# Scaling Out: The Distributed Routing Problem

<div class="sc-lead">An event produced elsewhere does not know which app server holds the client request.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<ScGlyph kind="user" :x="70" :y="50" :scale="0.7" label="Clients" :labelSize="12" />
<ScArrow :x1="110" :y1="50" :x2="175" :y2="50" color="#5eead4" :width="2" />
<ScGlyph kind="lb" :x="220" :y="50" :scale="0.7" label="LB" :labelSize="12" />
</g>
<g class="sc-in" style="--d:.18s">
<ScArrow :x1="260" :y1="40" :x2="340" :y2="20" color="#93a6bd" :width="1.6" />
<ScArrow :x1="260" :y1="50" :x2="340" :y2="50" color="#93a6bd" :width="1.6" />
<ScArrow :x1="260" :y1="60" :x2="340" :y2="80" color="#f4c14a" :width="2.2" />
<rect x="350" y="5" width="90" height="36" rx="8" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
<text x="395" y="28" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">App 1</text>
<rect x="350" y="48" width="90" height="36" rx="8" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
<text x="395" y="71" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">App 2</text>
<rect x="350" y="91" width="90" height="36" rx="8" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="1.8" />
<text x="395" y="114" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">App 3 · held</text>
</g>
<g class="sc-in" style="--d:.3s">
<rect x="520" y="20" width="130" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.5" />
<text x="585" y="50" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Backend</text>
<text x="585" y="70" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">produces event</text>
<path d="M650 55 H700" stroke="#d8b4fe" stroke-width="2" />
<polygon points="700,50 712,55 700,60" fill="#d8b4fe" />
<ScGlyph kind="queue" :x="760" :y="55" :scale="0.72" label="Broker" :labelSize="12" />
</g>
<g class="sc-in" style="--d:.42s">
<path d="M760 95 C760 160, 480 160, 395 130" fill="none" stroke="#d8b4fe" stroke-width="1.8" stroke-dasharray="5 3" />
<text x="580" y="175" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="700">Redis Pub/Sub · Kafka broadcast → waking App 3</text>
<text x="580" y="210" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">How does the event reach the server holding the request?</text>
</g>
</svg>

<!--
<div dir="rtl">

وقتی چند سرور اپلیکیشن پشت ⁨Load Balancer⁩ دارید، مشکل مسیریابی توزیع‌شده ظاهر می‌شود—و این جایی است که پیاده‌سازی تک‌فرآیندی دیگر کافی نیست. کلاینت ممکن است درخواستش را روی ⁨App Server 3⁩ نگه داشته باشد، ولی رویداد در یک سرویس بک‌اند دیگر تولید شود. آن سرویس نمی‌داند کدام سرور درخواست باز این کلاینت را دارد؛ حافظه‌ی محلی ⁨Server 1⁩ از انتظارکننده‌ی ⁨Server 3⁩ خبر ندارد.

راه‌حل: یک ⁨Message Broker⁩ مثل ⁨Redis Pub/Sub⁩ یا ⁨Kafka⁩ رویداد را پخش یا منتشر می‌کند؛ سرورهای اپ مشترک می‌شوند؛ و همان سروری که درخواست را نگه داشته، آن را تحویل می‌دهد. بروکر تولیدکننده را از دارنده‌ی اتصال ⁨HTTP⁩ جدا می‌کند.

بدون این لایه، یا باید ⁨Sticky Session⁩ شکننده بسازید، یا رویداد را از دست بدهید تا کلاینت با پول بعدی از انبار بخواند—که تأخیر را بدتر می‌کند. پخش از طریق بروکر بیدارباش سریع می‌دهد؛ صحت را همچنان به انبار می‌سپاریم.

</div>
-->

---
layout: default
class: sc
section: Durability
---

<div class="sc-kicker">Architecture · Two Paths</div>

# Event Store vs. Message Broker

<div class="sc-lead">Broker wakes waiters fast. Store is the source of truth when a broadcast is missed.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.7rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.8rem 0.95rem; border-color: rgba(216,180,254,0.45)">
<div class="sc-chip" style="font-size: 0.68rem; padding: 0.06rem 0.45rem; border-color: rgba(216,180,254,0.55); color: #e9d5ff">Message Broker</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem; color: #e9d5ff">Redis Pub/Sub · Kafka</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.45">Fast wakeup · transient delivery · routes to waiting servers</div>
<svg viewBox="0 0 300 48" class="sc-svg mt-2">
<path d="M20 24 H260" stroke="#d8b4fe" stroke-width="2.2" stroke-dasharray="6 4" />
<text x="150" y="18" text-anchor="middle" fill="#e9d5ff" style="font-size: 11px" font-weight="700">notify now</text>
</svg>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.8rem 0.95rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.68rem; padding: 0.06rem 0.45rem">Reliable Event Store</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem; color: #fde68a">Database</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.45">Source of truth · durable persistence · historical replay</div>
<svg viewBox="0 0 300 48" class="sc-svg mt-2">
<rect x="70" y="8" width="160" height="32" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="150" y="29" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">query after cursor</text>
</svg>
</div>
</div>

<div class="sc-card good sc-in mt-2" style="--d:.34s; padding: 0.6rem 0.9rem; text-align: center">
<div style="font-size: 0.88rem; color: #a7f3d0; font-weight: 600">Core rule: do not rely only on pub/sub for correctness — storage recovers missed broadcasts</div>
</div>

<!--
<div dir="rtl">

مسئولیت‌ها را قاطی نکنید؛ این یکی از اشتباهات رایج معماری است. ⁨Message Broker⁩ برای بیدار کردن سریع انتظارکننده‌هاست؛ تحویلش ممکن است گذرا باشد و هدفش مسیریابی به سرورهای منتظر است. ⁨Event Store⁩ یا دیتابیس قابل‌اعتماد، منبع حقیقت است: ماندگار، قابل‌بازپخش، و مانع از دست رفتن رویداد.

قانون اصلی: فقط به ⁨Pub/Sub⁩ برای صحت تکیه نکنید. اگر یک پخش گم شد—مصرف‌کننده دیر ⁨Subscribe⁩ کرد، پیام دراپ شد، یا پارتیشن موقتاً در دسترس نبود—درخواست بعدی کلاینت از روی ذخیره بازیابی می‌کند، چون با کرسر دوباره انبار را می‌پرسد.

بروکر سرعت می‌دهد؛ انبار درستی را تضمین می‌کند. وقتی این دو نقش را یکی فرض کنید، یا سیستم کند می‌شود، یا گاهی رویداد گم می‌کند. مسیر سریع و مسیر مطمئن را جدا نگه دارید.

</div>
-->

---
layout: default
class: sc
section: Cursors
---

<div class="sc-kicker">Correctness · Reconnect Gap</div>

# The Reconnection Gap &amp; Cursors

<div class="sc-lead">Between response and next request the client is briefly offline — cursors close that race.</div>

<svg viewBox="0 0 920 235" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s" v-click>
<rect x="20" y="20" width="160" height="55" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
<text x="100" y="45" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="800">Event 43 received</text>
<text x="100" y="62" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">connection closes</text>
</g>
<g class="sc-in" style="--d:.16s" v-click>
<path d="M190 48 H250" stroke="#fb7185" stroke-width="2" stroke-dasharray="4 3" />
<rect x="255" y="20" width="150" height="55" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="330" y="45" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="800">Brief gap</text>
<text x="330" y="62" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">client offline</text>
</g>
<g class="sc-in" style="--d:.24s" v-click>
<path d="M415 48 H470" stroke="#f4c14a" stroke-width="2" />
<rect x="475" y="20" width="160" height="55" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="555" y="45" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">Event 44 arrives</text>
<text x="555" y="62" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">at server / store</text>
</g>
<g class="sc-in" style="--d:.32s" v-click>
<path d="M645 48 H700" stroke="#5eead4" stroke-width="2" />
<rect x="705" y="20" width="195" height="55" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="802" y="45" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">GET ?after=43</text>
<text x="802" y="62" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">finds 44 immediately</text>
</g>
<g class="sc-in" style="--d:.42s">
<rect x="120" y="110" width="680" height="100" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="460" y="145" text-anchor="middle" fill="#d5e0ee" style="font-size: 15px" font-weight="700">Prefer event ID / sequence over timestamps</text>
<text x="460" y="175" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Timestamps can collide or drift — sequential cursors make the gap recoverable</text>
</g>
</svg>

<!--
<div dir="rtl">

بین گرفتن پاسخ و فرستادن درخواست بعدی، کلاینت برای لحظه‌ای قطع است—حتی اگر کد کلاینت فوراً دوباره وصل شود. در همین شکاف ممکن است رویداد چهل‌وچهار روی سرور بنشیند. اگر فقط به «اتصال باز» تکیه کنید، رویداد از دست می‌رود و کاربر چیزی را که باید می‌دید نمی‌بیند.

کرسر—ترجیحاً شناسه‌ی رویداد یا شماره‌ی ترتیب، نه برچسب زمانی—این مسابقه را می‌بندد. کلاینت می‌گوید ⁨GET ?after=43⁩ و سرور از انبار رویداد چهل‌وچهار را فوراً پیدا می‌کند؛ حتی اگر در فاصله‌ی قطع تولید شده باشد.

چرا نه برچسب زمانی؟ چون ممکن است برخورد کند، از ساعت سرورها منحرف شود، یا وضوح کافی نداشته باشد. دنباله‌ی ترتیبی قرارداد روشن‌تری می‌سازد: «همه‌ی چیز بعد از این شناسه». با کرسر درست، شکاف اتصال مجدد یک باگ نیست—یک حالت قابل‌بازیابی است.

</div>
-->

---
layout: default
class: sc
section: Infra
---

<div class="sc-kicker">Infrastructure · Timeout Stack</div>

# Timeout Hierarchy Across the Infrastructure

<div class="sc-lead">Client timeout &gt; proxy / load balancer timeout &gt; server hold timeout.</div>

<svg viewBox="0 0 920 210" class="sc-svg mt-2">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="30" width="840" height="42" rx="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="60" y="56" fill="#bae6fd" style="font-size: 14px" font-weight="800">Client timeout · e.g. &gt;35s</text>
</g>
<g class="sc-in" style="--d:.18s">
<rect x="80" y="88" width="760" height="42" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="1.5" />
<text x="100" y="114" fill="#99f6e4" style="font-size: 14px" font-weight="800">LB / Reverse Proxy · Nginx · ALB · CDN · e.g. &gt;30s</text>
</g>
<g class="sc-in" style="--d:.28s">
<rect x="140" y="146" width="640" height="42" rx="10" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="1.5" />
<text x="160" y="172" fill="#fde68a" style="font-size: 14px" font-weight="800">Server hold timeout · e.g. 30s · closes first with clean empty response</text>
</g>
</svg>

<div class="sc-card bad sc-in mt-2" style="--d:.4s; padding: 0.55rem 0.9rem; text-align: center">
<div style="font-size: 0.86rem; color: #fecaca; font-weight: 600">Danger: if proxy timeout &lt; server hold → proxy kills the connection with <span style="color:#fde68a">504 Gateway Timeout</span></div>
</div>

<!--
<div dir="rtl">

تایم‌اوت لایه‌لایه است و باید هماهنگ باشد؛ این بخش را در چک‌لیست استقرار جدی بگیرید. مثال رایج: نگه داشتن سرور سی ثانیه، تایم‌اوت پروکسی و ⁨Load Balancer⁩ بیشتر از سی ثانیه، و تایم‌اوت کلاینت مثلاً حدود سی‌وپنج ثانیه یا بیشتر. لایه‌های ⁨Nginx⁩، ⁨ALB⁩، و ⁨CDN⁩ اگر زودتر قطع کنند، اتصال با خطای مصنوعی مثل ⁨504 Gateway Timeout⁩ می‌میرد—در حالی که از نظر اپلیکیشن هنوز منتظر پاسخ خالیِ تمیز بودید.

سرور باید اول با یک پاسخ خالیِ تمیز خودش ببندد—نه اینکه پروکسی وسط کار سیم را بکشد. اگر تایم‌اوت کلاینت یا پروکسی کوتاه‌تر از نگه داشتن سرور باشد، رفتار «خالیِ عادی» به خطای زیرساختی تبدیل می‌شود و منطق ⁨Retry⁩ کلاینت گیج می‌شود: ممکن است به‌جای وصل فوری، وارد ⁨Backoff⁩ خطا شود. همیشه از بیرون به داخل اندازه بگیرید: کلاینت بزرگ‌تر از پروکسی، پروکسی بزرگ‌تر از نگه داشتن سرور.

</div>
-->

---
layout: default
class: sc
section: Resilience
---

<div class="sc-kicker">Resilience · Client Retries</div>

<h1 style="font-size: 2.05rem; line-height: 1.1; margin-bottom: 0.25rem">Handling Failures: Backoff &amp; Jitter</h1>

<div class="sc-lead" style="font-size: 0.95rem">Empty timeouts reconnect now. Real errors wait — with backoff and jitter.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem; align-items: stretch">
<div class="sc-list" style="gap: 0.22rem">
<div class="item sc-in" style="--d:.08s; font-size: 0.78rem; padding: 0.28rem 0.45rem 0.28rem 1.55rem !important"><span style="color:#a7f3d0">Timeout (empty)</span> → reconnect immediately</div>
<div class="item sc-in" style="--d:.12s; font-size: 0.78rem; padding: 0.28rem 0.45rem 0.28rem 1.55rem !important"><span style="color:#fecaca">Network / server error</span> → do not retry instantly</div>
<div class="item sc-in" style="--d:.16s; font-size: 0.78rem; padding: 0.28rem 0.45rem 0.28rem 1.55rem !important">Backoff: 1s → 2s → 4s → 8s (cap ~30s)</div>
<div class="item sc-in" style="--d:.2s; font-size: 0.78rem; padding: 0.28rem 0.45rem 0.28rem 1.55rem !important">Jitter: randomness prevents reconnect storms</div>
<div class="item sc-in" style="--d:.24s; font-size: 0.78rem; padding: 0.28rem 0.45rem 0.28rem 1.55rem !important">Cursor → resume on <span style="color:#99f6e4">any</span> server</div>
</div>
<svg viewBox="0 0 400 168" class="sc-svg sc-in" style="--d:.2s; max-height: 11.5rem">
<text x="16" y="18" fill="#93a6bd" style="font-size: 11px" font-weight="700">Without jitter · synchronized spikes</text>
<path d="M16 42 L46 42 L46 22 L76 22 L76 42 L106 42 L106 22 L136 22 L136 42 L166 42" fill="none" stroke="#fb7185" stroke-width="2" />
<text x="16" y="88" fill="#93a6bd" style="font-size: 11px" font-weight="700">Backoff + jitter · spread the load</text>
<path d="M16 140 L50 122 L88 136 L128 110 L170 128 L214 102 L258 118 L302 96 L346 112" fill="none" stroke="#34d399" stroke-width="2.2" />
<text x="346" y="152" text-anchor="end" fill="#a7f3d0" style="font-size: 11px" font-weight="600">spread the spike</text>
</svg>
</div>

<!--
<div dir="rtl">

پاسخ خالیِ ناشی از تایم‌اوت خطا نیست—کلاینت فوراً دوباره وصل می‌شود. این تمایز را در کد کلاینت صریح نگه دارید. اما خطای شبکه یا سرور را نباید همان لحظه با تمام نیرو تکرار کرد. از ⁨Exponential Backoff⁩ استفاده کنید: مثلاً از یک ثانیه شروع کنید، دو برابر کنید تا به سقفی مثل سی ثانیه برسید، و ⁨Jitter⁩ یا تصادفی‌سازی اضافه کنید تا همه با هم به سرور هجوم نیاورند.

⁨Reconnect Storm⁩ وقتی رخ می‌دهد که خوشه‌ای ری‌استارت می‌شود، یا یک قطعی کوتاه شبکه هم‌زمان روی همه اثر می‌گذارد، و هزاران کلاینت در یک لحظه دوباره وصل می‌شوند. بدون فاصله‌گذاری، خودِ بازیابی تبدیل به حمله‌ی ترافیکی می‌شود. ⁨Backoff⁩ به‌علاوه‌ی ⁨Jitter⁩ آن موج را پخش می‌کند.

و چون حالت کلاینت در انبار قابل‌اعتماد با کرسر زندگی می‌کند، می‌تواند به هر سروری وصل شود—سرورها بدون حالت نشسته‌ی اجباری می‌مانند و ⁨Load Balancer⁩ آزادانه توزیع می‌کند. صحت در کرسر است، نه در چسبیدن به یک گره خاص.

</div>
-->

---
layout: default
class: sc
section: Use Cases
---

<div class="sc-kicker">When to Use · Fit</div>

# Ideal Use Cases for Long Polling

<div class="sc-lead">Near-real-time updates inside simple HTTP infrastructure — without full-duplex sockets.</div>

<div class="sc-grid-3 mt-2" style="gap: 0.7rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.85rem 0.9rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.65rem; padding: 0.05rem 0.4rem; border-color: rgba(125,211,252,0.55); color: #bae6fd">Inbox</div>
<div class="sc-card-title mt-3" style="font-size: 1.05rem; color: #bae6fd">User notifications</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Alerts and inbox updates over plain GET</div>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 0.85rem 0.9rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Jobs</div>
<div class="sc-card-title mt-3" style="font-size: 1.05rem; color: #fde68a">Background job status</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Progress while work runs on workers</div>
</div>
<div class="sc-card sc-in" style="--d:.28s; padding: 0.85rem 0.9rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Async results</div>
<div class="sc-card-title mt-3" style="font-size: 1.05rem; color: #99f6e4">Task completion</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Video render · report export ready</div>
</div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.4s; padding: 0.6rem 0.95rem; text-align: center; border-color: rgba(165,180,252,0.4)">
<div style="font-size: 0.88rem; color: #c7d2fe; font-weight: 600">Pick long polling when you need timely updates without adopting full-duplex streaming</div>
</div>

<!--
<div dir="rtl">

⁨Long Polling⁩ کجا می‌درخشد؟ نوتیفیکیشن کاربر و اینباکس، وضعیت جاب پس‌زمینه، و نتیجه‌ی کارهای ناهمگام مثل رندر ویدیو یا خروجی گزارش. سناریوی مشترک این است: کار را شروع می‌کنید، شناسه می‌گیرید، و می‌خواهید به‌محض آماده‌شدن نتیجه باخبر شوید—بدون اینکه هر ثانیه سرور را بمباران کنید.

وقتی زیرساخت شما همان ⁨HTTP⁩ ساده است و نزدیکِ بلادرنگ بودن کافی است—نه لزوماً استریم دوطرفه‌ی کامل—این الگو انتخاب تمیزی است. در مقایسه با سیستم‌های تمام‌دوطرفه مثل ⁨WebSocket⁩، سادگی عملیاتی بیشتری می‌دهد: همان پروکسی‌ها، همان لاگ‌ها، همان مدل درخواست-پاسخ، و عبور آسان‌تر از فایروال‌ها و ⁨CDN⁩ها.

اگر کلاینت هم باید مدام پیام بفرستد و مکالمه‌ی دوطرفه‌ی فشرده لازم است، سراغ کانال پایدار بروید. ولی اگر فقط سرور باید گاه‌به‌گاه خبر تازه بدهد، اغلب ⁨Long Polling⁩ قبل از پیچیده‌کردن استک با سوکت پایدار، همان نیاز را حل می‌کند.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Closing · Takeaways</div>

# Architecture Summary &amp; Key Takeaways

<div class="sc-lead">Held HTTP chains · cursors · async servers · brokers · timeout hierarchy · backoff</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.5rem 0.75rem; border-color: rgba(94,234,212,0.35)">
<div class="sc-card-sub" style="font-size: 0.8rem">Chain of HTTP requests held until data or timeout</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.5rem 0.75rem; border-color: rgba(94,234,212,0.35)">
<div class="sc-card-sub" style="font-size: 0.8rem">Cursors eliminate lost events during reconnection</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.5rem 0.75rem; border-color: rgba(94,234,212,0.35)">
<div class="sc-card-sub" style="font-size: 0.8rem">Async event-driven servers manage open connections</div>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 0.5rem 0.75rem; border-color: rgba(94,234,212,0.35)">
<div class="sc-card-sub" style="font-size: 0.8rem">Message brokers route events across multiple servers</div>
</div>
<div class="sc-card sc-in" style="--d:.22s; padding: 0.5rem 0.75rem; border-color: rgba(94,234,212,0.35)">
<div class="sc-card-sub" style="font-size: 0.8rem">Timeout hierarchy: Client &gt; Proxy &gt; Server hold</div>
</div>
<div class="sc-card sc-in" style="--d:.26s; padding: 0.5rem 0.75rem; border-color: rgba(94,234,212,0.35)">
<div class="sc-card-sub" style="font-size: 0.8rem">Retry with exponential backoff and jitter</div>
</div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.36s; padding: 0.75rem 1rem; border-color: rgba(244,193,74,0.5); text-align: center">
<div style="font-size: 0.95rem; color: #fde68a; font-weight: 700; line-height: 1.45">
Does your system need full duplex streaming, or would long polling solve it over plain HTTP?
</div>
</div>

<!--
<div dir="rtl">

جمع‌بندی فصل را کوتاه و کاربردی نگه داریم. ⁨Long Polling⁩ زنجیره‌ای از درخواست‌های ⁨HTTP⁩ است که تا رسیدن داده یا تایم‌اوت باز می‌مانند—نه یک سوکت جادویی. کرسر جلوی از دست رفتن رویداد در شکاف وصل مجدد را می‌گیرد. سرورهای رویدادمحور اتصال‌های باز را ارزان‌تر نگه می‌دارند، هرچند سوکت و حافظه همچنان هزینه دارند. بروکر پیام رویداد را بین چند سرور اپ پخش می‌کند، و انبار رویداد منبع حقیقت می‌ماند تا اگر پخش گم شد، پول بعدی بازیابی کند.

سلسله‌مراتب تایم‌اوت را جدی بگیرید: کلاینت بزرگ‌تر از پروکسی، پروکسی بزرگ‌تر از نگه داشتن سرور. برای خطاها ⁨Exponential Backoff⁩ و ⁨Jitter⁩؛ برای تایم‌اوت خالی، وصل فوری. سرورها را بی‌حالت نگه دارید و صحت را در کرسر بگذارید.

سؤال پایانی برای فکر کردن: آیا سیستم شما واقعاً به استریم تمام‌دوطرفه نیاز دارد، یا ⁨Long Polling⁩ روی ⁨HTTP⁩ ساده همان نیاز نزدیکِ بلادرنگ را حل می‌کند؟ اگر دومی کافی است، پیچیدگی کمتری به استک اضافه می‌کنید. ممنون که تا پایان همراه بودید.

</div>
-->
