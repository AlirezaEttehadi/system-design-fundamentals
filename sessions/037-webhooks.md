---
theme: default
title: Webhooks
info: |
  Webhooks: Event-Driven HTTP Callbacks —
  System Design Fundamentals, Session 37.
  A Persian-narrated educational video covering polling vs push,
  registration and delivery, retries and backoff, at-least-once delivery,
  idempotency, async acknowledgment, queue-based consumers, outbox patterns,
  out-of-order events, signature verification, observability, provider design,
  consumer isolation, and when webhooks fit.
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
duration: 10min
timer: countdown
defaults:
  layout: default
seoMeta:
  ogTitle: Webhooks
  ogDescription: Event-Driven HTTP Callbacks from Provider to Receiver
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Foundations · Session 37</div>
<h1 style="font-size: 2.45rem; line-height: 1.05">Webhooks:<br><span style="color:#99f6e4">The Polling Problem</span></h1>
<div class="mt-3 text-base muted leading-snug">Stop asking “did it succeed?” — let the provider notify you when the event happens.</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Provider</span>
<span class="sc-chip teal" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Receiver</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(216,180,254,0.5); color: #e9d5ff">Queue</span>
<span class="sc-chip bad" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">At-least-once</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 440 300" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<text x="110" y="28" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">Polling</text>
<rect x="18" y="42" width="90" height="56" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="63" y="68" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800">Backend</text>
<text x="63" y="86" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">asks again…</text>
<rect x="148" y="42" width="90" height="56" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="193" y="68" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">Provider</text>
<text x="193" y="86" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">payment API</text>
<path d="M108 62 H148" stroke="#fb7185" stroke-width="2" />
<polygon points="148,57 160,62 148,67" fill="#fb7185" />
<path d="M148 78 H108" stroke="#fb7185" stroke-width="2" stroke-dasharray="4 3" />
<polygon points="108,73 96,78 108,83" fill="#fb7185" />
<text x="128" y="52" text-anchor="middle" fill="#fda4af" style="font-size: 10px" font-weight="700">GET?</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="28" y="118" width="36" height="22" rx="5" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
<text x="46" y="133" text-anchor="middle" fill="#fecaca" style="font-size: 10px">∅</text>
<rect x="72" y="118" width="36" height="22" rx="5" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
<text x="90" y="133" text-anchor="middle" fill="#fecaca" style="font-size: 10px">∅</text>
<rect x="116" y="118" width="36" height="22" rx="5" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
<text x="134" y="133" text-anchor="middle" fill="#fecaca" style="font-size: 10px">∅</text>
<rect x="160" y="118" width="36" height="22" rx="5" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
<text x="178" y="133" text-anchor="middle" fill="#fecaca" style="font-size: 10px">∅</text>
<rect x="204" y="118" width="36" height="22" rx="5" fill="rgba(52,211,153,0.2)" stroke="#34d399" />
<text x="222" y="133" text-anchor="middle" fill="#a7f3d0" style="font-size: 10px">OK</text>
<text x="128" y="158" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">wasted checks · delayed notice</text>
</g>
<g class="sc-in" style="--d:.36s">
<line x1="20" y1="176" x2="420" y2="176" stroke="#2a3f5c" />
<text x="220" y="200" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Webhook alternative</text>
<rect x="40" y="216" width="100" height="56" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="90" y="242" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">Provider</text>
<text x="90" y="260" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">payment OK</text>
<path d="M140 244 H250" stroke="#5eead4" stroke-width="2.2" />
<polygon points="250,239 262,244 250,249" fill="#5eead4" />
<text x="196" y="232" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">POST</text>
<rect x="262" y="216" width="120" height="56" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.6" />
<text x="322" y="242" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">Your backend</text>
<text x="322" y="260" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">notified now</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl">

سلام و خوش اومدید به جلسه‌ی سی‌وهفتم از مجموعه‌ی ⁨System Design Foundations⁩. موضوع این ویدیو ⁨Webhooks⁩ است: وقتی یک سیستم دیگر رویدادی را تجربه می‌کند، چطور بدون پول مداوم از آن خبردار شوید.

تصور کنید پرداخت را به یک ⁨Provider⁩ سپرده‌اید و بک‌اندتان مدام می‌پرسد «پرداخت موفق شد؟». بیشتر پاسخ‌ها خالی‌اند؛ منابع هدر می‌رود؛ و تا وقتی بازه‌ی بعدی پول نرسد، از موفقیت خبر ندارید. ⁨Webhook⁩ همین را برعکس می‌کند: وقتی پرداخت موفق شد، خودِ ⁨Provider⁩ به بک‌اند شما خبر می‌دهد.

در حدود ده دقیقه‌ی آینده ثبت ⁨Endpoint⁩، محتوای تحویل، ⁨Retry⁩ و ⁨Backoff⁩، تحویل حداقل‌یک‌بار، ⁨Idempotency⁩، صف و ⁨Worker⁩، رویدادهای بی‌ترتیب، تأیید امضا، و طراحی سمت ⁨Provider⁩ را مرور می‌کنیم—با تمرکز روی مرزهایی که منبع درس مشخص کرده، نه تضمین‌های خیالی.

</div>
-->

---
layout: default
class: sc
section: Concept
---

<div class="sc-kicker">Concept · HTTP Callback</div>

# What Is a Webhook?

<div class="sc-lead">An HTTP callback: the provider sends; your system receives on an exposed endpoint.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="70" width="220" height="140" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="150" y="118" text-anchor="middle" fill="#fde68a" style="font-size: 18px" font-weight="800">Provider</text>
<text x="150" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 14px">Sender</text>
<text x="150" y="178" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">payment succeeds</text>
</g>
<g class="sc-in" style="--d:.2s">
<path d="M260 140 H380" stroke="#5eead4" stroke-width="2.6" />
<polygon points="380,135 392,140 380,145" fill="#5eead4" />
<text x="320" y="120" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="700">HTTP callback</text>
</g>
<g class="sc-in" style="--d:.32s">
<rect x="400" y="55" width="300" height="170" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.8" />
<text x="550" y="100" text-anchor="middle" fill="#99f6e4" style="font-size: 18px" font-weight="800">Consumer / Receiver</text>
<rect x="440" y="125" width="220" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="550" y="155" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Endpoint</text>
<text x="550" y="178" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-family="var(--slidev-font-mono)">POST /webhooks/…</text>
</g>
<g class="sc-in" style="--d:.46s">
<rect x="740" y="95" width="140" height="90" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="810" y="135" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="700">Your system</text>
<text x="810" y="158" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">exposes URL</text>
</g>
</svg>
<!--
<div dir="rtl">

⁨Webhook⁩ در اصل یک ⁨HTTP Callback⁩ است. ⁨Provider⁩ نقش فرستنده را دارد؛ سیستم شما نقش مصرف‌کننده یا گیرنده را. گیرنده یک ⁨Endpoint⁩ عمومی یا قابل‌دسترس برای ⁨Provider⁩ در اختیار می‌گذارد تا وقتی رویداد رخ داد، درخواست به همان آدرس برسد.

مثال آشنا: پرداخت موفق می‌شود و ⁨Provider⁩ به بک‌اند شما اطلاع می‌دهد—نه این‌که شما دوباره بپرسید. پس تعریف ساده است: رویداد آنجا رخ می‌دهد؛ خبر اینجا با یک فراخوانی ⁨HTTP⁩ می‌آید.

</div>
-->

---
layout: default
class: sc
section: Flow
---

<div class="sc-kicker">Flow · Two Stages</div>

# Register, Then Deliver

<div class="sc-lead">First register a callback URL. Later, plain HTTP — one POST per event delivery.</div>

<svg viewBox="0 0 920 310" class="sc-svg mt-1">
<g v-click class="sc-in" style="--d:.08s">
<text x="60" y="36" fill="#fde68a" style="font-size: 13px" font-weight="700">1 · Register</text>
<rect x="40" y="52" width="160" height="70" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.6" />
<text x="120" y="85" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Subscriber</text>
<text x="120" y="105" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">your system</text>
<path d="M200 87 H320" stroke="#f4c14a" stroke-width="2.2" />
<polygon points="320,82 332,87 320,92" fill="#f4c14a" />
<text x="260" y="74" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">callback URL</text>
<rect x="340" y="52" width="180" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="430" y="85" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Publisher</text>
<text x="430" y="105" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">stores subscription</text>
</g>
<g v-click class="sc-in" style="--d:.16s">
<text x="60" y="170" fill="#99f6e4" style="font-size: 13px" font-weight="700">2 · Deliver</text>
<rect x="40" y="188" width="160" height="80" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="120" y="220" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Publisher</text>
<text x="120" y="242" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">event occurs</text>
<path d="M200 228 H360" stroke="#5eead4" stroke-width="2.4" />
<polygon points="360,223 372,228 360,233" fill="#5eead4" />
<text x="280" y="214" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">HTTP POST</text>
<rect x="380" y="188" width="220" height="80" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="490" y="220" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">Registered endpoint</text>
<text x="490" y="244" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-family="var(--slidev-font-mono)">one POST per delivery</text>
</g>
<g v-click class="sc-in" style="--d:.24s">
<rect x="640" y="188" width="240" height="80" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="760" y="222" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="700">Plain HTTP</text>
<text x="760" y="248" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">no special protocol</text>
</g>
</svg>
<!--
<div dir="rtl">

جریان دو مرحله‌ای است. اول، مشترک یک ⁨Callback URL⁩ را نزد ناشر ثبت می‌کند—یعنی آدرسی که بعداً باید خبر را بگیرد. دوم، وقتی رویداد رخ داد، ناشر یک ⁨HTTP POST⁩ به همان آدرس می‌فرستد.

نکته‌ی مهم: این همان ⁨HTTP⁩ معمولی است؛ پروتکل جادویی جداگانه‌ای نیست. برای هر تلاش تحویل رویداد، معمولاً یک ⁨POST⁩ می‌رود. ثبت و تحویل را از هم جدا کنید تا بعداً ⁨Retry⁩ و معماری صف روشن بماند.

</div>
-->

---
layout: default
class: sc
section: Payload
---

<div class="sc-kicker">Payload · Body &amp; Headers</div>

# What a Delivery Contains

<div class="sc-lead">Event identity in the body; purpose-driven headers — names vary by provider.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.55rem 0.75rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.6rem">Body</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.45">
<div><span style="color:#fde68a; font-weight:700">Event type</span> — what happened</div>
<div class="mt-1"><span style="color:#fde68a; font-weight:700">Unique event ID</span> — identity for dedupe</div>
<div class="mt-1"><span style="color:#fde68a; font-weight:700">Timestamp</span> — when it occurred</div>
<div class="mt-1"><span style="color:#fde68a; font-weight:700">Payload</span> — event data</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.55rem 0.75rem; border-color: rgba(94,234,212,0.35)">
<div class="sc-chip teal" style="font-size: 0.6rem">Common header purposes</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">
Content type · Event type · Delivery ID<br>
Signature · Timestamp · User-Agent
</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem; color:#93a6bd">Exact header names differ by provider</div>
<div class="mt-2" style="font-size: 0.72rem; color:#c7d2fe">User-Agent may mention GitHub or Stripe</div>
</div>
</div>
<!--
<div dir="rtl">

هر تحویل معمولاً در بدنه‌ی درخواست چند چیز دارد: نوع رویداد، یک شناسه‌ی یکتای رویداد، زمان، و ⁨Payload⁩ داده‌ها. شناسه‌ی رویداد بعداً برای ⁨Idempotency⁩ حیاتی است.

هدرها نام ثابت جهانی ندارند، ولی نقش‌های رایجی دارند: نوع محتوا، نوع رویداد، شناسه‌ی تحویل، امضا، زمان، و ⁨User-Agent⁩. بعضی ⁨Provider⁩ها در ⁨User-Agent⁩ نام‌هایی مثل ⁨GitHub⁩ یا ⁨Stripe⁩ می‌گذارند. پس قرارداد هر ⁨Provider⁩ را جدا بخوانید؛ فقط نقش هدرها را به‌خاطر بسپارید، نه یک نام واحد برای همه.

</div>
-->

---
layout: default
class: sc
section: Retries
---

<div class="sc-kicker">Reliability · Retries</div>

# Retries and Backoff

<div class="sc-lead">Temporary failure → wait longer each time → then stop or park for replay.</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="30" y="40" width="130" height="60" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.5" />
<text x="95" y="68" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Provider</text>
<text x="95" y="88" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">delivery</text>
<path d="M160 70 H240" stroke="#fb7185" stroke-width="2.2" />
<polygon points="240,65 252,70 240,75" fill="#fb7185" />
<rect x="252" y="40" width="150" height="60" rx="12" fill="rgba(248,113,113,0.1)" stroke="#f87171" stroke-width="1.5" />
<text x="327" y="68" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">Receiver</text>
<text x="327" y="88" text-anchor="middle" fill="#fda4af" style="font-size: 11px">temporary fail</text>
</g>
<g v-click class="sc-in" style="--d:.12s">
<text x="60" y="140" fill="#93a6bd" style="font-size: 12px" font-weight="700">Retry delays (example)</text>
<rect x="40" y="155" width="70" height="44" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="75" y="182" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">1 min</text>
<rect x="130" y="155" width="70" height="44" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="165" y="182" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">2 min</text>
<rect x="220" y="155" width="70" height="44" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="255" y="182" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">4 min</text>
<rect x="310" y="155" width="70" height="44" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="345" y="182" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">8 min</text>
<text x="220" y="222" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="600">Exponential backoff + jitter</text>
</g>
<g v-click class="sc-in" style="--d:.2s">
<rect x="460" y="40" width="200" height="100" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="560" y="80" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">Max attempts</text>
<text x="560" y="108" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">or retry window limit</text>
<rect x="690" y="40" width="200" height="100" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.5" />
<text x="790" y="80" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="800">Failed queue</text>
<text x="790" y="108" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">manual replay</text>
</g>
<g v-click class="sc-in" style="--d:.28s">
<rect x="460" y="170" width="430" height="70" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="675" y="200" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="600">Schedules &amp; status-code rules vary by provider</text>
<text x="675" y="222" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Read each provider’s retry policy</text>
</g>
</svg>
<!--
<div dir="rtl">

اگر گیرنده موقتاً شکست بخورد، ⁨Provider⁩ معمولاً دوباره تلاش می‌کند. فاصله‌ها اغلب به‌صورت ⁨Exponential Backoff⁩ زیاد می‌شوند—مثلاً ۱، ۲، ۴ و ۸ دقیقه—و ⁨Jitter⁩ کمی تصادفی بودن اضافه می‌کند تا همه‌ی گیرندگان هم‌زمان به سرور نکوبند.

این ⁨Retry⁩ بی‌نهایت نیست: سقف تعداد تلاش یا پنجره‌ی زمانی دارد. بعد از آن، تحویل شکست‌خورده ممکن است به صف ناموفق برود تا بازپخش دستی ممکن شود. جدول زمان‌بندی و رفتار کد وضعیت بین ⁨Provider⁩ها فرق می‌کند؛ سیاست همان سرویس را بخوانید.

</div>
-->

---
layout: default
class: sc
section: Delivery
---

<div class="sc-kicker">Delivery · At-Least-Once</div>

# Why Duplicates Happen

<div class="sc-lead">Success at the receiver can still look like failure to the provider.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="50" width="140" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="110" y="82" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Provider</text>
<text x="110" y="102" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">sends event</text>
<path d="M180 85 H300" stroke="#5eead4" stroke-width="2.3" />
<polygon points="300,80 312,85 300,90" fill="#5eead4" />
<rect x="320" y="40" width="200" height="90" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.6" />
<text x="420" y="75" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Receiver</text>
<text x="420" y="100" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">processed OK</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<path d="M320 100 H180" stroke="#fb7185" stroke-width="2.3" stroke-dasharray="6 4" />
<line x1="220" y1="88" x2="250" y2="112" stroke="#fb7185" stroke-width="2.4" />
<line x1="250" y1="88" x2="220" y2="112" stroke="#fb7185" stroke-width="2.4" />
<text x="250" y="130" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">response lost</text>
</g>
<g v-click class="sc-in" style="--d:.22s">
<path d="M180 200 H300" stroke="#f4c14a" stroke-width="2.3" />
<polygon points="300,195 312,200 300,205" fill="#f4c14a" />
<text x="240" y="188" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">retry</text>
<rect x="320" y="170" width="200" height="80" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.6" />
<text x="420" y="205" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Same event again</text>
<text x="420" y="228" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">duplicate delivery</text>
</g>
<g v-click class="sc-in" style="--d:.3s">
<rect x="580" y="90" width="300" height="120" rx="16" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.7" />
<text x="730" y="140" text-anchor="middle" fill="#fda4af" style="font-size: 16px" font-weight="800">At-least-once</text>
<text x="730" y="170" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">May arrive more than once</text>
<text x="730" y="192" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">not exactly-once</text>
</g>
</svg>
<!--
<div dir="rtl">

چرا تکراری می‌آید؟ سناریوی کلاسیک: گیرنده رویداد را درست پردازش می‌کند، ولی پاسخ موفقیت قبل از رسیدن به ⁨Provider⁩ گم می‌شود. ⁨Provider⁩ فکر می‌کند شکست خورده و ⁨Retry⁩ می‌کند—پس همان رویداد دوباره می‌رسد.

این مدل ⁨At-Least-Once Delivery⁩ است: حداقل یک‌بار می‌رسد، و ممکن است بیشتر از یک‌بار هم برسد. این «دقیقاً یک‌بار» نیست. سیستم گیرنده باید با تکرار زندگی کند، نه این‌که فرض کند شبکه همیشه پاسخ را سالم برمی‌گرداند.

</div>
-->

---
layout: default
class: sc
section: Idempotency
---

<div class="sc-kicker">Safety · Idempotency</div>

# Idempotency

<div class="sc-lead">Check the event ID: new → process and record; known → ignore. Retries become safe — not exactly-once.</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="40" width="160" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="110" y="72" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">Incoming event</text>
<text x="110" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-family="var(--slidev-font-mono)">event_id</text>
<path d="M190 75 H260" stroke="#5eead4" stroke-width="2.2" />
<polygon points="260,70 272,75 260,80" fill="#5eead4" />
</g>
<g v-click class="sc-in" style="--d:.14s">
<rect x="280" y="30" width="200" height="90" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.5" />
<text x="380" y="65" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">New ID?</text>
<text x="380" y="92" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px">process + record</text>
</g>
<g v-click class="sc-in" style="--d:.2s">
<rect x="280" y="150" width="200" height="90" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.5" />
<text x="380" y="185" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Already seen?</text>
<text x="380" y="212" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">recognize · ignore</text>
</g>
<g v-click class="sc-in" style="--d:.26s">
<rect x="540" y="50" width="340" height="100" rx="14" fill="rgba(216,180,254,0.1)" stroke="#d8b4fe" stroke-width="1.5" />
<text x="710" y="90" text-anchor="middle" fill="#e9d5ff" style="font-size: 14px" font-weight="800">Durable store + unique constraint</text>
<text x="710" y="118" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">blocks concurrent duplicate processing</text>
</g>
<g v-click class="sc-in" style="--d:.32s">
<rect x="540" y="175" width="340" height="70" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.5" />
<text x="710" y="205" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="700">Safe retries ≠ exactly-once delivery</text>
<text x="710" y="228" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">idempotency makes repeats harmless</text>
</g>
</svg>
<!--
<div dir="rtl">

⁨Idempotency⁩ یعنی با شناسه‌ی رویداد تصمیم بگیرید: اگر جدید است، پردازش کنید و ثبت کنید؛ اگر قبلاً دیده شده، بشناسید و نادیده بگیرید. برای جلوگیری از پردازش هم‌زمانِ تکراری، ذخیره باید مطمئن باشد—مثلاً با ⁨Unique Constraint⁩ روی شناسه.

این کار ⁨Retry⁩ را امن می‌کند، ولی مدل تحویل را به «دقیقاً یک‌بار» تبدیل نمی‌کند. رویداد ممکن است چند بار برسد؛ شما فقط اثر منطقی را یک‌بار اعمال می‌کنید. این تمایز را در طراحی و در صحبت با تیم قاطی نکنید.

</div>
-->

---
layout: default
class: sc
section: Handler
---

<div class="sc-kicker">Handler · Fast Ack</div>

# Acknowledge Quickly, Work Asynchronously

<div class="sc-lead">Validate → store durably → respond fast. Expensive work belongs to background workers.</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="80" width="130" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.5" />
<text x="95" y="112" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Provider</text>
<text x="95" y="132" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">POST event</text>
<path d="M160 115 H230" stroke="#5eead4" stroke-width="2.2" />
<polygon points="230,110 242,115 230,120" fill="#5eead4" />
</g>
<g v-click class="sc-in" style="--d:.14s">
<rect x="250" y="40" width="280" height="210" rx="16" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="390" y="75" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Receiver endpoint</text>
<rect x="275" y="95" width="230" height="36" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
<text x="390" y="118" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">1 · Validate request</text>
<rect x="275" y="145" width="230" height="36" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="390" y="168" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">2 · Durable store</text>
<rect x="275" y="195" width="230" height="36" rx="8" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
<text x="390" y="218" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">3 · Respond quickly</text>
</g>
<g v-click class="sc-in" style="--d:.22s">
<path d="M530 150 H600" stroke="#d8b4fe" stroke-width="2.2" />
<polygon points="600,145 612,150 600,155" fill="#d8b4fe" />
<rect x="620" y="70" width="260" height="90" rx="14" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="1.5" />
<text x="750" y="110" text-anchor="middle" fill="#e9d5ff" style="font-size: 14px" font-weight="800">Background workers</text>
<text x="750" y="138" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">expensive work later</text>
</g>
<g v-click class="sc-in" style="--d:.3s">
<rect x="620" y="185" width="260" height="55" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="750" y="218" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">Store before success response</text>
</g>
</svg>
<!--
<div dir="rtl">

⁨Endpoint⁩ باید سریع تأیید کند: درخواست را اعتبارسنجی کند، رویداد را بادوام ذخیره کند، و زود پاسخ بدهد. کار گران—فراخوانی سرویس‌های دیگر، منطق کسب‌وکار سنگین—مال ⁨Worker⁩ پس‌زمینه است.

ترتیب حیاتی است: ذخیره‌ی بادوام باید قبل از پاسخ موفقیت انجام شود. اگر اول ⁨200⁩ بدهید و بعد ذخیره شکست بخورد، ⁨Provider⁩ فکر می‌کند تحویل تمام شده در حالی که شما رویداد را از دست داده‌اید.

</div>
-->

---
layout: default
class: sc
section: Architecture
---

<div class="sc-kicker">Architecture · Consumer</div>

# Queue-Based Consumer Architecture

<div class="sc-lead">Buffer spikes, scale workers independently, retry on the worker side.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="20" y="110" width="110" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.5" />
<text x="75" y="142" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Provider</text>
<text x="75" y="162" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">POST</text>
</g>
<g class="sc-in" style="--d:.12s">
<path d="M130 145 H175" stroke="#5eead4" stroke-width="2" />
<polygon points="175,140 187,145 175,150" fill="#5eead4" />
<rect x="190" y="100" width="130" height="90" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="255" y="135" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="800">Receiver</text>
<text x="255" y="158" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="800">endpoint</text>
</g>
<g v-click class="sc-in" style="--d:.18s">
<path d="M320 145 H365" stroke="#d8b4fe" stroke-width="2" />
<polygon points="365,140 377,145 365,150" fill="#d8b4fe" />
<rect x="380" y="85" width="160" height="120" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="1.5" />
<text x="460" y="130" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="800">Durable store</text>
<text x="460" y="152" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="800">queue / outbox</text>
<text x="460" y="178" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">buffers spikes</text>
</g>
<g v-click class="sc-in" style="--d:.24s">
<path d="M540 145 H585" stroke="#34d399" stroke-width="2" />
<polygon points="585,140 597,145 585,150" fill="#34d399" />
<rect x="600" y="70" width="130" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.5" />
<text x="665" y="102" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Workers</text>
<text x="665" y="122" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">scale alone</text>
<path d="M730 105 H770" stroke="#7dd3fc" stroke-width="2" />
<polygon points="770,100 782,105 770,110" fill="#7dd3fc" />
<rect x="785" y="70" width="115" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="842" y="102" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800">Services</text>
<text x="842" y="122" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">side effects</text>
</g>
<g v-click class="sc-in" style="--d:.3s">
<path d="M460 205 V235" stroke="#fb7185" stroke-width="2" />
<rect x="390" y="235" width="140" height="50" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.5" />
<text x="460" y="265" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="800">Dead-letter queue</text>
</g>
</svg>
<!--
<div dir="rtl">

معماری رایج مصرف‌کننده این است: ⁨Provider⁩ به ⁨Endpoint⁩ می‌زند؛ رویداد در ذخیره‌ی بادوام—صف یا ⁨Outbox⁩—می‌نشیند؛ ⁨Worker⁩ها کار را انجام می‌دهند و سرویس‌های دیگر را صدا می‌زنند؛ و برای پردازش‌های شکست‌خورده‌ی پایدار، ⁨Dead-Letter Queue⁩ داریم.

صف اوج ترافیک را بافر می‌کند، مقیاس ⁨Worker⁩ از ⁨Endpoint⁩ جدا می‌شود، و ⁨Retry⁩ سمت ⁨Worker⁩ می‌تواند مستقل از سیاست ⁨Provider⁩ پیش برود. ⁨Endpoint⁩ سبک می‌ماند؛ منطق سنگین پشت صف می‌ماند.

</div>
-->

---
layout: default
class: sc
section: Consistency
---

<div class="sc-kicker">Consistency · Dual Write</div>

# Avoid the Database-to-Queue Gap

<div class="sc-lead">Two independent writes can diverge. Keep commit and handoff aligned.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card bad sc-in" style="--d:.08s; padding: 0.6rem 0.75rem" v-click>
<div class="sc-chip bad" style="font-size: 0.6rem">Risk</div>
<div class="sc-card-title mt-2" style="font-size: 0.95rem; color:#fecaca">DB write + separate queue publish</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Independent writes can leave an event saved but unpublished — or the reverse.</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.6rem 0.75rem; border-color: rgba(216,180,254,0.45)" v-click>
<div class="sc-chip" style="font-size: 0.6rem; border-color: rgba(216,180,254,0.5); color:#e9d5ff">Approach A</div>
<div class="sc-card-title mt-2" style="font-size: 0.95rem; color:#e9d5ff">Outbox table + relay</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Commit event and outbox row together; a relay publishes afterward.</div>
</div>
<div class="sc-card good sc-in" style="--d:.24s; padding: 0.6rem 0.75rem; grid-column: 1 / -1" v-click>
<div class="sc-chip good" style="font-size: 0.6rem">Approach B</div>
<div class="sc-card-title mt-2" style="font-size: 0.95rem; color:#a7f3d0">Workers read the events table directly</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Skip a separate publish step when workers can poll or stream from durable event storage.</div>
</div>
</div>
<!--
<div dir="rtl">

اگر ذخیره در پایگاه‌داده و انتشار به یک صف جدا دو نوشتن مستقل باشند، ممکن است یکی موفق شود و دیگری نه: رویداد ذخیره شده ولی به صف نرسیده، یا برعکس. این شکاف منبع باگ‌های سخت‌یاب است.

دو رویکردی که منبع درس پوشش می‌دهد: اول، جدول ⁨Outbox⁩ و ⁨Relay⁩—رویداد و ردیف ⁨Outbox⁩ با هم ⁨Commit⁩ شوند و بعداً ⁨Relay⁩ منتشر کند. دوم، ⁨Worker⁩ها مستقیم از جدول رویدادها بخوانند و مرحله‌ی انتشار جدا را حذف کنند. نمونه‌ی ⁨SQL⁩ اینجا بازسازی نمی‌کنیم؛ ایده همان هم‌ترازی ⁨Commit⁩ و تحویل است.

</div>
-->

---
layout: default
class: sc
section: Ordering
---

<div class="sc-kicker">Ordering · Stale Events</div>

# Events Can Arrive Out of Order

<div class="sc-lead">A retry can deliver an earlier event after a later one already landed.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<text x="200" y="36" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700">Intended order</text>
<rect x="40" y="50" width="150" height="50" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="115" y="80" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">order.created</text>
<path d="M190 75 H230" stroke="#2a3f5c" stroke-width="2" />
<rect x="230" y="50" width="160" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="310" y="80" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">order.cancelled</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<text x="660" y="36" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">Arrival after retry</text>
<rect x="500" y="50" width="160" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="580" y="80" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">order.cancelled</text>
<path d="M660 75 H700" stroke="#2a3f5c" stroke-width="2" />
<rect x="700" y="50" width="150" height="50" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="775" y="80" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="800">order.created</text>
<text x="700" y="120" text-anchor="middle" fill="#fda4af" style="font-size: 11px" font-weight="700">late retry</text>
</g>
<g v-click class="sc-in" style="--d:.22s">
<rect x="40" y="160" width="400" height="100" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="240" y="200" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">Sequence / version numbers</text>
<text x="240" y="228" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">ignore stale events</text>
</g>
<g v-click class="sc-in" style="--d:.3s">
<rect x="480" y="160" width="400" height="100" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="1.5" />
<text x="680" y="200" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Fetch current state</text>
<text x="680" y="228" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">ask the source system what is true now</text>
</g>
</svg>
<!--
<div dir="rtl">

رویدادها می‌توانند بی‌ترتیب برسند. مثال: ⁨order.created⁩ و بعد ⁨order.cancelled⁩. اگر ⁨created⁩ در اولین تلاش شکست بخورد و دیر ⁨Retry⁩ شود، ممکن است بعد از ⁨cancelled⁩ برسد و وضعیت را خراب کند.

دو استراتژی پشتیبانی‌شده در منبع: استفاده از شماره‌ی توالی یا نسخه تا رویداد کهنه نادیده گرفته شود؛ یا به‌جای اعتماد کامل به ترتیب ورود، وضعیت فعلی را از سیستم مبدأ بگیرید. انتخاب به مدل داده و حساسیت ترتیب بستگی دارد.

</div>
-->

---
layout: default
class: sc
section: Security
---

<div class="sc-kicker">Security · Verify Sender</div>

# Verify the Sender

<div class="sc-lead">Shared secret + HMAC-style signature over the raw body — formats differ by provider.</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="50" width="180" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.5" />
<text x="120" y="90" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Provider</text>
<text x="120" y="118" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">shared secret</text>
<path d="M210 100 H290" stroke="#5eead4" stroke-width="2.2" />
<polygon points="290,95 302,100 290,105" fill="#5eead4" />
</g>
<g class="sc-in" style="--d:.16s">
<rect x="310" y="40" width="280" height="120" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="450" y="80" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">Signed request</text>
<text x="450" y="108" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">HMAC-style signature</text>
<text x="450" y="132" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">+ signed timestamp</text>
</g>
<g class="sc-in" style="--d:.24s">
<path d="M590 100 H660" stroke="#34d399" stroke-width="2.2" />
<polygon points="660,95 672,100 660,105" fill="#34d399" />
<rect x="680" y="40" width="210" height="120" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="1.5" />
<text x="785" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Receiver</text>
<text x="785" y="112" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">verify raw body</text>
<text x="785" y="136" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">check timestamp</text>
</g>
<g v-click class="sc-in" style="--d:.3s">
<rect x="120" y="200" width="680" height="60" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="460" y="235" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="600">Prefer the provider’s official library when available — formats are not identical</text>
</g>
</svg>
<!--
<div dir="rtl">

فرستنده را باید تأیید کنید. الگوی رایج: یک ⁨Shared Secret⁩ و امضای شبیه ⁨HMAC⁩ روی بدنه‌ی خام درخواست. زمان امضاشده هم کمک می‌کند خطر ⁨Replay⁩ کم شود—درخواست خیلی قدیمی را رد کنید.

تأیید را روی بدنه‌ی خام انجام دهید، نه روی نسخه‌ی دوباره‌ی سریال‌شده‌ای که ممکن است بایت‌ها را عوض کند. اگر ⁨Provider⁩ کتابخانه‌ی رسمی دارد، همان را ترجیح دهید. فرمت امضا بین سرویس‌ها یکسان نیست؛ فرض نکنید همه‌ی ⁨Provider⁩ها مثل هم امضا می‌کنند.

</div>
-->

---
layout: default
class: sc
section: Ops
---

<div class="sc-kicker">Ops · Responses &amp; Signals</div>

# Endpoint Responses and Observability

<div class="sc-lead">Status codes guide retries; metrics show health. Exact retry semantics depend on the provider.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.45rem 0.65rem">
<div style="font-size: 0.78rem; line-height: 1.45">
<div><span style="color:#a7f3d0; font-weight:700">200 / 204</span> <span class="muted">accepted or already handled</span></div>
<div class="mt-1"><span style="color:#fda4af; font-weight:700">400</span> <span class="muted">malformed / unsupported</span></div>
<div class="mt-1"><span style="color:#fda4af; font-weight:700">401 / 403</span> <span class="muted">auth failed</span></div>
<div class="mt-1"><span style="color:#fda4af; font-weight:700">404</span> <span class="muted">wrong endpoint</span></div>
<div class="mt-1"><span style="color:#fde68a; font-weight:700">429</span> <span class="muted">overloaded · commonly retryable</span></div>
<div class="mt-1"><span style="color:#fde68a; font-weight:700">500 / 503</span> <span class="muted">temporary failure</span></div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.45rem 0.65rem; border-color: rgba(94,234,212,0.35)">
<div class="sc-chip teal" style="font-size: 0.58rem">Monitor</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.45">
Delivery volume<br>
Failures and retries<br>
Processing latency<br>
Queue backlog
</div>
</div>
</div>
<!--
<div dir="rtl">

معنی رایج پاسخ‌ها را مرور کنیم: ⁨200⁩ یا ⁨204⁩ یعنی پذیرفته یا قبلاً رسیدگی شده؛ ⁨400⁩ بدشکل یا پشتیبانی‌نشده؛ ⁨401⁩ و ⁨403⁩ شکست احراز هویت؛ ⁨404⁩ ⁨Endpoint⁩ اشتباه؛ ⁨429⁩ اضافه‌بار و معمولاً قابل‌تلاش مجدد؛ ⁨500⁩ و ⁨503⁩ شکست موقت. این‌که ⁨Provider⁩ دقیقاً کدام کدها را ⁨Retry⁩ می‌کند به خودش بستگی دارد.

برای دیده‌بانی: حجم تحویل، شکست‌ها و ⁨Retry⁩ها، تأخیر پردازش، و پس‌ماند صف را دنبال کنید. بدون این سیگنال‌ها، صفِ در حال انفجار یا ⁨Endpoint⁩ خاموش دیر دیده می‌شود.

</div>
-->

---
layout: default
class: sc
section: Provider
---

<div class="sc-kicker">Provider · Delivery Plane</div>

# Designing the Provider Side

<div class="sc-lead">Produce events fast; deliver asynchronously. Track every attempt.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="20" y="90" width="130" height="80" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="85" y="122" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800">Event-producing</text>
<text x="85" y="144" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800">service</text>
</g>
<g class="sc-in" style="--d:.12s">
<path d="M150 130 H195" stroke="#d8b4fe" stroke-width="2" />
<polygon points="195,125 207,130 195,135" fill="#d8b4fe" />
<rect x="210" y="80" width="150" height="100" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="1.5" />
<text x="285" y="118" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="800">Durable queue /</text>
<text x="285" y="140" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="800">event stream</text>
</g>
<g class="sc-in" style="--d:.18s">
<path d="M360 130 H405" stroke="#f4c14a" stroke-width="2" />
<polygon points="405,125 417,130 405,135" fill="#f4c14a" />
<rect x="420" y="70" width="170" height="120" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.5" />
<text x="505" y="110" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">Webhook delivery</text>
<text x="505" y="132" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">service</text>
<text x="505" y="158" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">attempts · logs</text>
</g>
<g class="sc-in" style="--d:.24s">
<path d="M590 110 H635" stroke="#5eead4" stroke-width="2" />
<polygon points="635,105 647,110 635,115" fill="#5eead4" />
<path d="M590 150 H635" stroke="#5eead4" stroke-width="2" />
<polygon points="635,145 647,150 635,155" fill="#5eead4" />
<rect x="650" y="40" width="120" height="55" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="710" y="72" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="800">Customer A</text>
<rect x="650" y="110" width="120" height="55" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="710" y="142" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="800">Customer B</text>
<rect x="650" y="180" width="120" height="55" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
<text x="710" y="212" text-anchor="middle" fill="#fda4af" style="font-size: 11px" font-weight="800">Dead-letter</text>
</g>
<g v-click class="sc-in" style="--d:.3s">
<rect x="20" y="240" width="750" height="45" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="395" y="268" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px" font-weight="600">Track attempts, responses, retry count, next retry — generation does not wait on customers</text>
</g>
</svg>
<!--
<div dir="rtl">

سمت ⁨Provider⁩ هم معماری دارد: سرویس تولیدکننده‌ی رویداد به یک صف یا جریان بادوام می‌نویسد؛ سرویس تحویل ⁨Webhook⁩ از آن می‌خواند و به ⁨Endpoint⁩های مشترکین می‌زند. اشتراک‌ها، لاگ تلاش‌ها، و ⁨Dead-Letter Queue⁩ بخشی از همین صفحه هستند.

برای هر تلاش، پاسخ، تعداد ⁨Retry⁩، و زمان تلاش بعدی را ثبت کنید. تولید رویداد نباید پشت سرور مشتری‌ها معطل بماند—تحویل ناهمگام است تا کندی یک مشترک کل سیستم رویداد را نخواباند.

</div>
-->

---
layout: default
class: sc
section: Isolation
---

<div class="sc-kicker">Isolation · When to Use</div>

# Isolate Consumers; When to Use Webhooks

<div class="sc-lead">One slow destination must not stall the others. Webhooks fit discrete event notifications.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.5rem 0.7rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.58rem">Per-endpoint isolation</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.4">
Own retry state · rate limits · timeouts<br>
Optional concurrency limits<br>
Pace backlog replay carefully
</div>
</div>
<div class="sc-card good sc-in" style="--d:.16s; padding: 0.5rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.58rem">Fit</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem; line-height: 1.35">
Payments · source control · order updates<br>
Email delivery · identity systems<br>
CI pipelines · third-party integrations
</div>
</div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.26s; padding: 0.55rem 0.85rem; border-color: rgba(94,234,212,0.45); text-align: center">
<div style="font-size: 0.88rem; color: #99f6e4; font-weight: 700; line-height: 1.4">
Key takeaway: webhooks fit discrete event notifications without a permanent connection
</div>
</div>
<!--
<div dir="rtl">

مصرف‌کننده‌ها را از هم جدا کنید: برای هر ⁨Endpoint⁩ وضعیت ⁨Retry⁩، محدودیت نرخ، تایم‌اوت، و در صورت نیاز سقف هم‌زمانی جدا باشد تا یک مقصد کند یا خراب بقیه را نخواباند. بازپخش پس‌ماند را هم با سرعت کنترل‌شده انجام دهید.

⁨Webhook⁩ کجا می‌نشیند؟ پرداخت، کنترل منبع، به‌روزرسانی سفارش، تحویل ایمیل، سامانه‌های هویت، پایپ‌لاین ⁨CI⁩، و یکپارچه‌سازی با سرویس‌های ثالث. نکته‌ی پایانی منبع درس این است: ⁨Webhook⁩ برای اطلاع‌رسانی رویدادهای گسسته مناسب است—بدون اتصال دائمی. ممنون که تا پایان همراه بودید.

</div>
-->
