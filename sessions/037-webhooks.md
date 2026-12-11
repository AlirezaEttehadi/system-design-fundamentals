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
<ScArrow :x1="108" :y1="62" :x2="148" :y2="62" color="#fb7185" :width="2" flow />
<ScArrow :x1="148" :y1="78" :x2="108" :y2="78" color="#fb7185" :width="2" dashed />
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
<ScArrow :x1="140" :y1="244" :x2="250" :y2="244" color="#5eead4" :width="2.2" flow />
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

سلام، خوش اومدید. جلسه‌ی سی‌وهفتم ⁨System Design Foundations⁩ه. امروز می‌ریم سراغ ⁨Webhooks⁩. وقتی یه سیستم دیگه رویدادی رو تجربه می‌کنه، چطور بدون پول مداوم ازش خبردار شید.

فرض کنید پرداخت رو به یه ⁨Provider⁩ سپردید و بک‌اندتون مدام می‌پرسه «پرداخت موفق شد؟». بیشتر جواب‌ها خالین. منبع هدر می‌ره. و تا وقتی بازه‌ی بعدی پول نرسه، از موفقیت خبر ندارید. ⁨Webhook⁩ همین رو برعکس می‌کنه. وقتی پرداخت موفق شد، خود ⁨Provider⁩ به بک‌اند شما خبر می‌ده.

تو حدود ده دقیقه‌ی آینده ثبت ⁨Endpoint⁩، محتوای تحویل، ⁨Retry⁩ و ⁨Backoff⁩، تحویل حداقل یک‌بار، ⁨Idempotency⁩، صف و ⁨Worker⁩، رویداد‌های بی‌ترتیب، تأیید امضا، و طراحی سمت ⁨Provider⁩ رو مرور می‌کنیم. تمرکز روی مرزهاییه که منبع درس مشخص کرده، نه تضمین‌های خیالی.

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
<ScArrow :x1="260" :y1="140" :x2="380" :y2="140" color="#5eead4" :width="2.6" flow />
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

⁨Webhook⁩ در اصل یه ⁨HTTP Callback⁩ه. ⁨Provider⁩ نقش فرستنده رو داره. سیستم شما نقش مصرف‌کننده یا گیرنده رو. گیرنده یه ⁨Endpoint⁩ عمومی، یا قابل دسترس برای ⁨Provider⁩، در اختیار می‌ذاره تا وقتی رویداد رخ داد، درخواست به همون آدرس برسه.

مثال آشنا: پرداخت موفق می‌شه و ⁨Provider⁩ به بک‌اند شما اطلاع می‌ده. نه این‌که شما دوباره بپرسید. پس تعریف ساده‌ست. رویداد اون‌جا رخ می‌ده. خبر این‌جا با یه فراخوانی ⁨HTTP⁩ می‌اد.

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
<ScArrow :x1="200" :y1="87" :x2="320" :y2="87" color="#f4c14a" :width="2.2" flow />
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
<ScArrow :x1="200" :y1="228" :x2="360" :y2="228" color="#5eead4" :width="2.4" flow />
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

جریان دو مرحله‌ایه. اول، مشترک یه ⁨Callback URL⁩ رو پیش ناشر ثبت می‌کنه. یعنی آدرسی که بعداً باید خبر رو بگیره. دوم، وقتی رویداد رخ داد، ناشر یه ⁨HTTP POST⁩ به همون آدرس می‌فرسته.

نکته‌ی مهم: این همون ⁨HTTP⁩ معمولیه. پروتکل جادویی جداگانه‌ای نیست. برای هر تلاش تحویل رویداد، معمولاً یه ⁨POST⁩ می‌ره. ثبت و تحویل رو از هم جدا کنید تا بعداً ⁨Retry⁩ و معماری صف روشن بمونه.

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

هر تحویل معمولاً توی بدنه‌ی درخواست چند چیز داره. نوع رویداد، یه شناسه‌ی یکتای رویداد، زمان، و ⁨Payload⁩ داده‌ها. شناسه‌ی رویداد بعداً برای ⁨Idempotency⁩ حیاتیه.

هدر‌ها نام ثابت جهانی ندارن، ولی نقش‌های رایجی دارن. نوع محتوا، نوع رویداد، شناسه‌ی تحویل، امضا، زمان، و ⁨User-Agent⁩. بعضی ⁨Provider⁩ها توی ⁨User-Agent⁩ نام‌هایی مثل ⁨GitHub⁩ یا ⁨Stripe⁩ می‌ذارن. پس قرارداد هر ⁨Provider⁩ رو جدا بخونید. فقط نقش هدر‌ها رو یادتون باشه، نه یه نام واحد برای همه.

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
<ScArrow :x1="160" :y1="70" :x2="240" :y2="70" color="#fb7185" :width="2.2" />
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

اگه گیرنده موقتاً شکست بخوره، ⁨Provider⁩ معمولاً دوباره تلاش می‌کنه. فاصله‌ها اغلب به‌صورت ⁨Exponential Backoff⁩ زیاد می‌شن. مثلاً ۱، ۲، ۴ و ۸ دقیقه. و ⁨Jitter⁩ کمی تصادفی بودن اضافه می‌کنه تا همه‌ی گیرنده‌ها هم‌زمان به سرور نکوبن.

این ⁨Retry⁩ بی‌نهایت نیست. سقف تعداد تلاش یا پنجره‌ی زمانی داره. بعد از اون، تحویل شکست‌خورده ممکنه بره توی صف ناموفق تا بازپخش دستی ممکن بشه. جدول زمان‌بندی و رفتار کد وضعیت بین ⁨Provider⁩ها فرق می‌کنه. سیاست همون سرویس رو بخونید.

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
<ScArrow :x1="180" :y1="85" :x2="300" :y2="85" color="#5eead4" :width="2.3" flow />
<rect x="320" y="40" width="200" height="90" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.6" />
<text x="420" y="75" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Receiver</text>
<text x="420" y="100" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">processed OK</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<ScArrow :x1="320" :y1="100" :x2="180" :y2="100" color="#fb7185" :width="2.3" dashed />
<ScArrow :x1="220" :y1="88" :x2="250" :y2="112" color="#fb7185" :width="2.4" />
<ScArrow :x1="250" :y1="88" :x2="220" :y2="112" color="#fb7185" :width="2.4" />
<text x="250" y="130" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">response lost</text>
</g>
<g v-click class="sc-in" style="--d:.22s">
<ScArrow :x1="180" :y1="200" :x2="300" :y2="200" color="#f4c14a" :width="2.3" flow />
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

چرا تکراری می‌اد؟ سناریوی کلاسیک: گیرنده رویداد رو درست پردازش می‌کنه، ولی پاسخ موفقیت قبل از رسیدن به ⁨Provider⁩ گم می‌شه. ⁨Provider⁩ فکر می‌کنه شکست خورده و ⁨Retry⁩ می‌کنه. پس همون رویداد دوباره می‌رسه.

این مدل ⁨At-Least-Once Delivery⁩ه. حداقل یک‌بار می‌رسه، و ممکنه بیشتر از یک‌بار هم برسه. این ⁨exactly-once⁩ نیست. سیستم گیرنده باید با تکرار زندگی کنه، نه این‌که فرض کنه شبکه همیشه پاسخ رو سالم برمیگردونه.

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
<ScArrow :x1="190" :y1="75" :x2="260" :y2="75" color="#5eead4" :width="2.2" flow />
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

⁨Idempotency⁩ یعنی با شناسه‌ی رویداد تصمیم بگیرید. اگه جدیده، پردازش کنید و ثبت کنید. اگه قبلاً دیده شده، بشناسید و نادیده بگیرید. برای جلوگیری از پردازش هم‌زمان تکراری، ذخیره باید مطمئن باشه. مثلاً با ⁨Unique Constraint⁩ روی شناسه.

این کار ⁨Retry⁩ رو امن می‌کنه، ولی مدل تحویل رو به ⁨exactly-once⁩ تبدیل نمی‌کنه. رویداد ممکنه چند بار برسه. شما فقط اثر منطقی رو یک‌بار اعمال می‌کنید. این تمایز رو توی طراحی و توی حرف زدن با تیم قاطی نکنید.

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
<ScArrow :x1="160" :y1="115" :x2="230" :y2="115" color="#5eead4" :width="2.2" flow />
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
<ScArrow :x1="530" :y1="150" :x2="600" :y2="150" color="#d8b4fe" :width="2.2" flow />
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

⁨Endpoint⁩ باید سریع تأیید کنه. درخواست رو اعتبارسنجی کنه، رویداد رو بادوام ذخیره کنه، و زود جواب بده. کار گرون، فراخوانی سرویس‌های دیگه، منطق کسب‌وکار سنگین، مال ⁨Worker⁩ پس‌زمینه‌ست.

ترتیب حیاتیه. ذخیره‌ی بادوام باید قبل از پاسخ موفقیت انجام بشه. اگه اول ⁨200⁩ بدید و بعد ذخیره شکست بخوره، ⁨Provider⁩ فکر می‌کنه تحویل تموم شده، در حالی که شما رویداد رو از دست دادید.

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
<ScArrow :x1="130" :y1="145" :x2="175" :y2="145" color="#5eead4" :width="2" flow />
<rect x="190" y="100" width="130" height="90" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="255" y="135" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="800">Receiver</text>
<text x="255" y="158" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="800">endpoint</text>
</g>
<g v-click class="sc-in" style="--d:.18s">
<ScArrow :x1="320" :y1="145" :x2="365" :y2="145" color="#d8b4fe" :width="2" flow />
<rect x="380" y="85" width="160" height="120" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="1.5" />
<text x="460" y="130" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="800">Durable store</text>
<text x="460" y="152" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="800">queue / outbox</text>
<text x="460" y="178" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">buffers spikes</text>
</g>
<g v-click class="sc-in" style="--d:.24s">
<ScArrow :x1="540" :y1="145" :x2="585" :y2="145" color="#34d399" :width="2" flow />
<rect x="600" y="70" width="130" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.5" />
<text x="665" y="102" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Workers</text>
<text x="665" y="122" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">scale alone</text>
<ScArrow :x1="730" :y1="105" :x2="770" :y2="105" color="#7dd3fc" :width="2" flow />
<rect x="785" y="70" width="115" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="842" y="102" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800">Services</text>
<text x="842" y="122" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">side effects</text>
</g>
<g v-click class="sc-in" style="--d:.3s">
<ScArrow :x1="460" :y1="205" :x2="460" :y2="235" color="#fb7185" :width="2" />
<rect x="390" y="235" width="140" height="50" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.5" />
<text x="460" y="265" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="800">Dead-letter queue</text>
</g>
</svg>
<!--
<div dir="rtl">

معماری رایج مصرف‌کننده اینه. ⁨Provider⁩ به ⁨Endpoint⁩ می‌زنه. رویداد توی ذخیره‌ی بادوام، صف یا ⁨Outbox⁩، می‌شینه. ⁨Worker⁩ها کار رو انجام می‌دن و سرویس‌های دیگه رو صدا می‌زنن. و برای پردازش‌های شکست‌خورده‌ی پایدار، ⁨Dead-Letter Queue⁩ داریم.

صف اوج ترافیک رو بافر می‌کنه. مقیاس ⁨Worker⁩ از ⁨Endpoint⁩ جدا می‌شه. و ⁨Retry⁩ سمت ⁨Worker⁩ می‌تونه مستقل از سیاست ⁨Provider⁩ پیش بره. ⁨Endpoint⁩ سبک می‌مونه. منطق سنگین پشت صف می‌مونه.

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

اگه ذخیره توی پایگاه داده و انتشار به یه صف جدا دو نوشتن مستقل باشن، ممکنه یکی موفق بشه و اون یکی نه. رویداد ذخیره شده ولی به صف نرسیده، یا برعکس. این شکاف منبع باگ‌های سخت‌یابه.

دو رویکردی که منبع درس پوشش می‌ده. اول، جدول ⁨Outbox⁩ و ⁨Relay⁩. رویداد و ردیف ⁨Outbox⁩ با هم ⁨Commit⁩ بشن و بعداً ⁨Relay⁩ منتشر کنه. دوم، ⁨Worker⁩ها مستقیم از جدول رویداد‌ها بخونن و مرحله‌ی انتشار جدا حذف بشه. نمونه‌ی ⁨SQL⁩ رو این‌جا بازسازی نمی‌کنیم. ایده همون هم‌ترازی ⁨Commit⁩ و تحویله.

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
<ScArrow :x1="190" :y1="75" :x2="230" :y2="75" color="#2a3f5c" :width="2" />
<rect x="230" y="50" width="160" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="310" y="80" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">order.cancelled</text>
</g>
<g v-click class="sc-in" style="--d:.14s">
<text x="660" y="36" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">Arrival after retry</text>
<rect x="500" y="50" width="160" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="580" y="80" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">order.cancelled</text>
<ScArrow :x1="660" :y1="75" :x2="700" :y2="75" color="#2a3f5c" :width="2" />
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

رویداد‌ها می‌تونن بی‌ترتیب برسن. مثال: ⁨order.created⁩ و بعد ⁨order.cancelled⁩. اگه ⁨created⁩ توی تلاش اول شکست بخوره و دیر ⁨Retry⁩ بشه، ممکنه بعد از ⁨cancelled⁩ برسه و وضعیت رو خراب کنه.

دو استراتژی که منبع پشتیبانی می‌کنه. استفاده از شماره‌ی توالی یا نسخه تا رویداد کهنه نادیده گرفته بشه. یا به‌جای اعتماد کامل به ترتیب ورود، وضعیت فعلی رو از سیستم مبدأ بگیرید. انتخاب به مدل داده و حساسیت ترتیب بستگی داره.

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
<ScArrow :x1="210" :y1="100" :x2="290" :y2="100" color="#5eead4" :width="2.2" flow />
</g>
<g class="sc-in" style="--d:.16s">
<rect x="310" y="40" width="280" height="120" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="450" y="80" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">Signed request</text>
<text x="450" y="108" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">HMAC-style signature</text>
<text x="450" y="132" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">+ signed timestamp</text>
</g>
<g class="sc-in" style="--d:.24s">
<ScArrow :x1="590" :y1="100" :x2="660" :y2="100" color="#34d399" :width="2.2" flow />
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

فرستنده رو باید تأیید کنید. الگوی رایج: یه ⁨Shared Secret⁩ و امضای شبیه ⁨HMAC⁩ روی بدنه‌ی خام درخواست. زمان امضا‌شده هم کمک می‌کنه خطر ⁨Replay⁩ کم بشه. درخواست خیلی قدیمی رو رد کنید.

تأیید رو روی بدنه‌ی خام انجام بدید، نه روی نسخه‌ی دوباره سریال‌شده‌ای که ممکنه بایت‌ها رو عوض کنه. اگه ⁨Provider⁩ کتابخانه‌ی رسمی داره، همون رو ترجیح بدید. فرمت امضا بین سرویس‌ها یکسان نیست. فرض نکنید همه‌ی ⁨Provider⁩ها مثل هم امضا می‌کنن.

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

معنی رایج پاسخ‌ها رو مرور کنیم. ⁨200⁩ یا ⁨204⁩ یعنی پذیرفته یا قبلاً رسیدگی شده. ⁨400⁩ بدشکل یا پشتیبانی‌نشده. ⁨401⁩ و ⁨403⁩ شکست احراز هویت. ⁨404⁩ یعنی ⁨Endpoint⁩ اشتباه. ⁨429⁩ اضافه‌بار و معمولاً قابل تلاش مجدده. ⁨500⁩ و ⁨503⁩ شکست موقت. این‌که ⁨Provider⁩ دقیقاً کدوم کد‌ها رو ⁨Retry⁩ می‌کنه به خودش بستگی داره.

برای دیده‌بانی: حجم تحویل، شکست‌ها و ⁨Retry⁩ها، تأخیر پردازش، و پس‌ماند صف رو دنبال کنید. بدون این سیگنال‌ها، صف در حال انفجار یا ⁨Endpoint⁩ خاموش دیر دیده می‌شه.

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
<ScArrow :x1="150" :y1="130" :x2="195" :y2="130" color="#d8b4fe" :width="2" flow />
<rect x="210" y="80" width="150" height="100" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="1.5" />
<text x="285" y="118" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="800">Durable queue /</text>
<text x="285" y="140" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="800">event stream</text>
</g>
<g class="sc-in" style="--d:.18s">
<ScArrow :x1="360" :y1="130" :x2="405" :y2="130" color="#f4c14a" :width="2" flow />
<rect x="420" y="70" width="170" height="120" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.5" />
<text x="505" y="110" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">Webhook delivery</text>
<text x="505" y="132" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">service</text>
<text x="505" y="158" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">attempts · logs</text>
</g>
<g class="sc-in" style="--d:.24s">
<ScArrow :x1="590" :y1="110" :x2="635" :y2="110" color="#5eead4" :width="2" flow />
<ScArrow :x1="590" :y1="150" :x2="635" :y2="150" color="#5eead4" :width="2" flow />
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

سمت ⁨Provider⁩ هم معماری داره. سرویس تولیدکننده‌ی رویداد به یه صف یا جریان بادوام می‌نویسه. سرویس تحویل ⁨Webhook⁩ از اون می‌خونه و به ⁨Endpoint⁩های مشترکین می‌زنه. اشتراک‌ها، لاگ تلاش‌ها، و ⁨Dead-Letter Queue⁩ بخشی از همین صفحه‌ان.

برای هر تلاش، پاسخ، تعداد ⁨Retry⁩، و زمان تلاش بعدی رو ثبت کنید. تولید رویداد نباید پشت سرور مشتری‌ها معطل بمونه. تحویل ناهمگامه تا کندی یه مشترک کل سیستم رویداد رو نخوابونه.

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

مصرف‌کننده‌ها رو از هم جدا کنید. برای هر ⁨Endpoint⁩ وضعیت ⁨Retry⁩، محدودیت نرخ، تایم‌اوت، و در صورت نیاز سقف هم‌زمانی جدا باشه تا یه مقصد کند یا خراب بقیه رو نخوابونه. بازپخش پس‌ماند رو هم با سرعت کنترل‌شده انجام بدید.

⁨Webhook⁩ کجا می‌شینه؟ پرداخت، کنترل منبع، به‌روزرسانی سفارش، تحویل ایمیل، سامانه‌های هویت، پایپ‌لاین ⁨CI⁩، و یکپارچه‌سازی با سرویس‌های ثالث. نکته‌ی پایانی منبع درس اینه. ⁨Webhook⁩ برای اطلاع‌رسانی رویداد‌های گسسته مناسبه. بدون اتصال دائمی. مرسی که تا آخر همراه بودید.

</div>
-->
