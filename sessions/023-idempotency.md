---
theme: default
title: Idempotency
info: |
  Idempotency — System Design Fundamentals, Session 23.
  A Persian-narrated educational video covering safe retries, naturally
  idempotent operations, idempotency keys, server-side lifecycle,
  concurrency, retention, and consistency.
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
  ogTitle: Idempotency
  ogDescription: Safe retries for the same logical operation
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Foundations · Session 23</div>
<h1 style="font-size: 3.1rem; line-height: 1.02">Idempotency:<br>Safe Retries</h1>
<div class="mt-4 text-xl muted leading-snug">One logical operation. One intended effect.</div>
<div class="mt-5 text-base" style="color: #d5e0ee">What happens when the response is lost?</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 480 320" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="18" y="110" width="120" height="100" rx="16" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
<text x="78" y="155" text-anchor="middle" fill="#bae6fd" style="font-size: 16px" font-weight="800">Client</text>
<text x="78" y="180" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">retries?</text>
</g>
<g class="sc-in" style="--d:.18s">
<ScArrow :x1="148" :y1="145" :x2="210" :y2="145" color="#5eead4" :width="2.4" flow />
<text x="180" y="132" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">request</text>
</g>
<g class="sc-in" style="--d:.28s">
<rect x="230" y="110" width="110" height="100" rx="16" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="2" />
<text x="285" y="155" text-anchor="middle" fill="#c7d2fe" style="font-size: 16px" font-weight="800">API</text>
<text x="285" y="180" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">server</text>
</g>
<g class="sc-in" style="--d:.38s">
<ScArrow :x1="350" :y1="145" :x2="400" :y2="145" color="#34d399" :width="2.4" flow />
</g>
<g class="sc-in" style="--d:.48s">
<rect x="340" y="220" width="120" height="72" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.8" />
<text x="400" y="252" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Effect</text>
<text x="400" y="274" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">side effect done</text>
</g>
<g class="sc-in" style="--d:.6s">
<ScArrow :x1="230" :y1="175" :x2="148" :y2="175" color="#fb7185" :width="2.4" dashed />
<ScArrow :x1="175" :y1="160" :x2="205" :y2="190" color="#fb7185" :width="2.6" />
<ScArrow :x1="205" :y1="160" :x2="175" :y2="190" color="#fb7185" :width="2.6" />
<text x="190" y="210" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">response lost</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام، خوش اومدید به جلسه‌ی بیست‌وسوم از System Design Foundations. موضوع این ویدیو Idempotency هست: چطور یه عملیات منطقی رو طوری طراحی کنیم که Retry امن باشه.

توی سیستم‌های واقعی، کلاینت همیشه جواب قطعی نمی‌گیره. درخواست ممکنه به سرور برسه، اثر کسب‌وکار هم اعمال بشه، ولی جواب توی راه گم بشه، زمانش تموم بشه، یا اتصال قطع بشه. این‌ور کلاینت نمی‌دونه عملیات موفق شده یا نه. و اگه دوباره همون کار رو بفرسته، ممکنه یه اثر ناخواسته پیش بیاد. مثلاً کارت دو بار شارژ بشه.

سؤال راهنمای این جلسه همینه: وقتی جواب گم می‌شه، چطور مطمئن بشیم تکرار درخواست همون اثر موردنظر رو یه بار ایجاد می‌کنه، نه چند بار؟ از تعریف و مثال‌های طبیعی شروع می‌کنیم، بعد می‌ریم سراغ Idempotency Key، چرخه‌ی عمر سمت سرور، همزمانی، ماندگاری و ثبات.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Problem</div>

# The Lost-Response Problem

<div class="sc-lead">A missing response does not tell the client what the server already did.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.05s">
<rect x="40" y="40" width="150" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="115" y="72" text-anchor="middle" fill="#bae6fd" style="font-size: 16px" font-weight="800">Client</text>
<text x="115" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">payment app</text>
<rect x="360" y="40" width="200" height="70" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="460" y="72" text-anchor="middle" fill="#c7d2fe" style="font-size: 16px" font-weight="800">Payment API</text>
<text x="460" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">server</text>
</g>

<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="200" :y1="60" :x2="350" :y2="60" color="#5eead4" :width="2.2" flow />
<text x="275" y="48" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">1 · Charge $1,000</text>
</g>

<g v-click class="sc-in" style="--d:.08s">
<rect x="700" y="40" width="180" height="70" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.8" />
<text x="790" y="72" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">Charge succeeds</text>
<ScArrow :x1="570" :y1="60" :x2="690" :y2="60" color="#34d399" :width="2.2" flow />
</g>

<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="350" :y1="95" :x2="210" :y2="95" color="#fb7185" :width="2.2" dashed />
<ScArrow :x1="255" :y1="82" :x2="285" :y2="108" color="#fb7185" :width="2.4" />
<ScArrow :x1="285" :y1="82" :x2="255" :y2="108" color="#fb7185" :width="2.4" />
<text x="280" y="128" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="700">2 · Response lost</text>
</g>

<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="200" :y1="175" :x2="350" :y2="175" color="#f4c14a" :width="2.2" flow />
<text x="275" y="164" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">3 · Client retries</text>
</g>

<g v-click class="sc-in" style="--d:.08s">
<rect x="250" y="220" width="420" height="60" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.8" />
<text x="460" y="256" text-anchor="middle" fill="#fda4af" style="font-size: 18px" font-weight="800">Risk: charged twice</text>
</g>
</svg>

<!--
<div dir="rtl">

بذارید با مثال پرداخت شروع کنیم. کلاینت درخواست شارژ $1,000 رو می‌فرسته. سرور پرداخت رو انجام می‌ده و شارژ موفق می‌شه. ولی جواب توی شبکه گم می‌شه. از دید کلاینت، فقط یه قطعی یا Timeout دیده می‌شه. نه موفقیت، نه شکست قطعی.

کلاینت چیکار کنه؟ اگه دوباره همون پرداخت رو بفرسته و سرور هیچ حفاظتی نداشته باشه، ممکنه کارت دو بار شارژ بشه. مشکل اینجاست که نبودِ جواب، وضعیت سمت سرور رو روشن نمی‌کنه. اثر ممکنه قبلاً اتفاق افتاده باشه. دقیقاً برای همین به Idempotency نیاز داریم: تکرار امنِ یه عملیات منطقی. حالا تعریف رو با دو تا اثر خیلی متفاوت مقایسه می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Definition
---

<div class="sc-kicker">Definition</div>

# Same Effect, Even After Repetition

<div class="sc-lead">Idempotent = repeating has the same intended effect as doing it once.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.85rem">
<div class="sc-card good sc-in" style="--d:.1s; padding: 1rem 1.1rem">
<div class="sc-chip good" style="font-size: 0.75rem; padding: 0.1rem 0.55rem">Idempotent</div>
<div class="sc-card-title mt-2" style="font-size: 1.2rem">Set status = ACTIVE</div>
<div class="mt-3 flex flex-col gap-2">
<div class="sc-mono" style="font-size: 1.05rem; color: #a7f3d0">Once → ACTIVE</div>
<div class="sc-mono" style="font-size: 1.05rem; color: #a7f3d0">Twice → ACTIVE</div>
</div>
<div class="sc-card-sub mt-3">Final state stays the same</div>
</div>
<div class="sc-card bad sc-in" style="--d:.22s; padding: 1rem 1.1rem">
<div class="sc-chip bad" style="font-size: 0.75rem; padding: 0.1rem 0.55rem">Not idempotent</div>
<div class="sc-card-title mt-2" style="font-size: 1.2rem">Add $10</div>
<div class="mt-3 flex flex-col gap-2">
<div class="sc-mono" style="font-size: 1.05rem; color: #fda4af">Once → +$10</div>
<div class="sc-mono" style="font-size: 1.05rem; color: #fda4af">Twice → +$20</div>
</div>
<div class="sc-card-sub mt-3">Each repeat adds another effect</div>
</div>
</div>

<!--
<div dir="rtl">

یه عملیات وقتی Idempotent هست که تکرارش همون اثر موردنظر رو بده که یه بار انجام دادنش می‌ده. دقت کنید: حرف از اثر intentional سیستمِ، نه اینکه جواب‌ها بایت‌به‌بایت یکی باشن.

مثال اول طبیعیه: وضعیت رو بذارید روی ACTIVE. یه بار بذارید، وضعیت ACTIVE می‌شه. دو بار هم بذارید، باز همون ACTIVE هست. اثر نهایی عوض نمی‌شه. مثال دوم فرق داره: اضافه کردن $10 به موجودی. یه بار یعنی +$10. دو بار یعنی +$20. اینجا تکرار، اثر بیشتری می‌سازه.

پس معیار این نیست که درخواست قشنگ به نظر برسه. معیار اینه که اگه همون عملیات منطقی دوباره اجرا بشه، آیا اثر موردنظر تکرار می‌شه یا نه. اسلاید بعد چند تا عملیات رو می‌بینیم که ذاتاً به سمت همون حالت نهایی می‌رن.

</div>
-->

---
layout: default
class: sc
section: Natural
---

<div class="sc-kicker">Natural Idempotency</div>

# Naturally Idempotent Operations

<div class="sc-lead">Desired-state writes and deletes often converge to the same outcome.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.75rem; align-items: stretch">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.85rem 1rem">
<div class="sc-chip teal" style="font-size: 0.72rem; padding: 0.1rem 0.5rem">Desired state</div>
<div class="mt-3 flex flex-col gap-2.5">
<div style="color: #d5e0ee; font-size: 1.05rem">Set email to a specific value</div>
<div style="color: #d5e0ee; font-size: 1.05rem">Set order status to <span class="sc-mono" style="color: #fde68a">SHIPPED</span></div>
<div style="color: #d5e0ee; font-size: 1.05rem">Delete user <span class="sc-mono" style="color: #99f6e4">123</span></div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 0.85rem 1rem; border-color: rgba(52,211,153,0.35)">
<div class="sc-chip good" style="font-size: 0.72rem; padding: 0.1rem 0.5rem">After repeats</div>
<svg viewBox="0 0 420 160" class="sc-svg mt-2">
<rect x="20" y="20" width="110" height="50" rx="10" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.4" />
<text x="75" y="50" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">Request 1</text>
<rect x="20" y="90" width="110" height="50" rx="10" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.4" />
<text x="75" y="120" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">Request 2</text>
<ScArrow :x1="140" :y1="45" :x2="210" :y2="45" color="#5eead4" :width="2" />
<ScArrow :x1="140" :y1="115" :x2="210" :y2="115" color="#5eead4" :width="2" />
<ScArrow :x1="210" :y1="45" :x2="210" :y2="115" color="#5eead4" :width="2" flow />
<ScArrow :x1="210" :y1="80" :x2="250" :y2="80" color="#34d399" :width="2" />
<rect x="260" y="50" width="140" height="60" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.6" />
<text x="330" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Same state</text>
</svg>
</div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.28s; padding: 0.7rem 1rem; border-color: rgba(244,193,74,0.35)">
<div style="font-size: 1.05rem; color: #fde68a"><span class="sc-mono">PUT</span>, <span class="sc-mono">DELETE</span>: generally designed to be idempotent</div>
<div class="sc-card-sub mt-1">A design property of the method — not an automatic guarantee of every implementation.</div>
</div>

<!--
<div dir="rtl">

بعضی عملیات‌ها ذاتاً Idempotent هستن، چون به یه حالت مطلوب می‌رسن. ایمیل رو روی یه مقدار مشخص بذارید. سفارش رو SHIPPED کنید. کاربر 123 رو حذف کنید. اگه همون درخواست دوباره برسه، معمولاً اثر موردنظر جدیدی اضافه نمی‌شه: ایمیل همونه، وضعیت همون SHIPPED هست، و کاربر از قبل حذف شده.

برای همین متدهای PUT و DELETE عموماً طوری طراحی می‌شن که Idempotent باشن. ولی این یه ویژگی طراحیه، نه ضمانت خودکار هر پیاده‌سازی. اگه سرور توی DELETE یه کار جانبی غیرمرتبط رو هم تکرار کنه، ممکنه اثر ناخواسته بسازه. پس «طبیعی بودن» کمک می‌کنه، ولی جای طراحی دقیق رو نمی‌گیره. حالا ببینیم وقتی عملیات ذاتاً Idempotent نیست چی می‌شه.

</div>
-->

---
layout: default
class: sc
section: Non-Idempotent
---

<div class="sc-kicker">Non-Idempotent</div>

# When Repetition Creates More

<div class="sc-lead">Creation and charging need explicit retry protection.</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="30" width="160" height="60" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="110" y="66" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Attempt 1</text>
<ScArrow :x1="200" :y1="60" :x2="280" :y2="60" color="#5eead4" :width="2" flow />
<rect x="300" y="25" width="240" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="420" y="55" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">POST /orders</text>
<text x="420" y="76" text-anchor="middle" fill="#99f6e4" style="font-size: 13px">→ order 1001</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="30" y="140" width="160" height="60" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="110" y="176" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Retry</text>
<ScArrow :x1="200" :y1="170" :x2="280" :y2="170" color="#f4c14a" :width="2" flow />
<rect x="300" y="135" width="240" height="70" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.6" />
<text x="420" y="165" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">POST /orders</text>
<text x="420" y="186" text-anchor="middle" fill="#fda4af" style="font-size: 13px">→ order 1002</text>
</g>
<g class="sc-in" style="--d:.32s">
<ScArrow :x1="550" :y1="60" :x2="620" :y2="60" color="#34d399" :width="2" />
<ScArrow :x1="550" :y1="170" :x2="620" :y2="170" color="#fb7185" :width="2" />
<rect x="630" y="20" width="250" height="80" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="1.6" />
<text x="755" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">Order 1001</text>
<text x="755" y="78" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">created</text>
<rect x="630" y="130" width="250" height="80" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.6" />
<text x="755" y="165" text-anchor="middle" fill="#fda4af" style="font-size: 15px" font-weight="800">Order 1002</text>
<text x="755" y="188" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">duplicate creation</text>
</g>
<g class="sc-in" style="--d:.44s">
<rect x="200" y="230" width="520" height="42" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.4" />
<text x="460" y="257" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="700">Charge again → another charge</text>
</g>
</svg>

<!--
<div dir="rtl">

فرض کنید `POST /orders`. تلاش اول سفارش 1001 رو می‌سازه. اگه کلاینت به‌خاطر جواب گم‌شده همون POST رو تکرار کنه و سرور اون رو یه درخواست جدید بدونه، سفارش 1002 ساخته می‌شه. حالا دو تا منبع جدا دارید، در حالی که قصد کلاینت یه سفارش بوده.

شارژ کارت هم همین‌طوره: «دوباره شارژ کن» معمولاً یعنی یه شارژ دیگه، نه برگردوندن همون نتیجه‌ی قبلی. این عملیات‌ها ذاتاً Idempotent نیستن. برای Retry امن به حفاظت صریح نیاز دارن. ابزار رایج همین حفاظت، یه کلید برای هر عملیات منطقیه. اسلاید بعد می‌بینیم کلاینت چطور باید اون کلید رو بسازه و دوباره استفاده کنه.

</div>
-->

---
layout: default
class: sc
section: Key
---

<div class="sc-kicker">Client Key</div>

# One Key per Logical Operation

<div class="sc-lead">Create the key before the first attempt. Reuse it on every retry.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="30" width="280" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="180" y="60" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Idempotency-Key</text>
<text x="180" y="82" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-family="var(--slidev-font-mono)">payment:7842</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="40" y="130" width="200" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="140" y="163" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="700">First attempt</text>
<rect x="40" y="205" width="200" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="140" y="238" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="700">Retry</text>
</g>
<g class="sc-in" style="--d:.32s">
<ScArrow :x1="250" :y1="157" :x2="360" :y2="157" color="#5eead4" :width="2" />
<ScArrow :x1="250" :y1="232" :x2="360" :y2="232" color="#5eead4" :width="2" />
<ScArrow :x1="360" :y1="157" :x2="360" :y2="232" color="#5eead4" :width="2" flow />
<ScArrow :x1="360" :y1="195" :x2="430" :y2="195" color="#f4c14a" :width="2.2" flow />
</g>
<g class="sc-in" style="--d:.44s">
<rect x="450" y="145" width="420" height="100" rx="16" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="660" y="185" text-anchor="middle" fill="#c7d2fe" style="font-size: 16px" font-weight="800">One keyed payment</text>
<text x="660" y="212" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">same key · same logical operation</text>
</g>
<g class="sc-in" style="--d:.56s">
<text x="660" y="80" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="700">New logical operation → new key</text>
</g>
</svg>

<!--
<div dir="rtl">

ایده‌ش ساده‌ست، ولی حیاتیه: برای هر عملیات منطقی، کلاینت یه Idempotency Key می‌سازه. مثلاً payment:7842. و اون رو قبل از اولین تلاش تولید می‌کنه. همون کلید باید روی هر Retry همون عملیات دوباره فرستاده بشه.

اگه کلاینت برای هر تلاش کلید جدید بسازه، سرور هر درخواست رو یه عملیات تازه می‌بینه و کل سازوکار از بین می‌ره. برعکس، وقتی عملیات منطقی واقعاً جدیده، مثلاً یه پرداخت دیگه، باید کلید جدید بگیرید. کلید هویتِ «همین کار» هست، نه یه برچسب تصادفی برای هر بسته‌ی شبکه. حالا ببینیم سرور با این کلید چه چرخه‌ای طی می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Lifecycle
---

<div class="sc-kicker">Server Lifecycle</div>

# Server-Side Key Lifecycle

<div class="sc-lead">Reserve → process → store result → replay on completed retry.</div>

<svg viewBox="0 0 920 120" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="25" width="200" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="140" y="66" text-anchor="middle" fill="#bae6fd" style="font-size: 18px" font-weight="800">NEW</text>
</g>
<ScArrow :x1="250" :y1="60" :x2="310" :y2="60" color="#5eead4" :width="2.2" flow />
<g class="sc-in" style="--d:.24s">
<rect x="330" y="25" width="220" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="440" y="66" text-anchor="middle" fill="#fde68a" style="font-size: 18px" font-weight="800">IN_PROGRESS</text>
</g>
<ScArrow :x1="560" :y1="60" :x2="620" :y2="60" color="#5eead4" :width="2.2" flow />
<g class="sc-in" style="--d:.4s">
<rect x="640" y="25" width="240" height="70" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.8" />
<text x="760" y="66" text-anchor="middle" fill="#a7f3d0" style="font-size: 18px" font-weight="800">COMPLETED</text>
</g>
</svg>

<div class="sc-card sc-in mt-2" style="--d:.5s; padding: 0.85rem 1.05rem; border-color: rgba(52,211,153,0.35)">
<div class="sc-chip good" style="font-size: 0.72rem; padding: 0.1rem 0.5rem">On completed retry</div>
<div class="mt-2" style="font-size: 1.1rem; color: #a7f3d0">Return stored result — do not repeat the side effect</div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.6s; padding: 0.75rem 1rem">
<div class="sc-mono" style="font-size: 0.95rem; color: #d5e0ee; line-height: 1.55">
payment:7842 &nbsp;|&nbsp; charge $1,000 &nbsp;|&nbsp; COMPLETED &nbsp;|&nbsp; 201 Created, pay_581
</div>
</div>

<!--
<div dir="rtl">

سمت سرور، کلید معمولاً این مسیر رو طی می‌کنه. اول NEW هست و رزرو می‌شه. بعد می‌ره توی IN_PROGRESS و اثر کسب‌وکار اجرا می‌شه. بعد با ذخیره‌ی نتیجه می‌رسه به COMPLETED. اگه درخواست تکراری وقتی برسه که کار تموم شده، سرور باید همون نتیجه‌ی ذخیره‌شده رو برگردونه، نه اینکه دوباره شارژ کنه یا منبع تازه بسازه.

رکورد نمونه رو ببینید: کلید payment:7842، درخواست شارژ $1,000، وضعیت COMPLETED، و نتیجه‌ای مثل 201 Created همراه با شناسه‌ی pay_581. فیلدهای رکورد، یعنی مالک، hash درخواست، وضعیت، منبع ساخته‌شده، و گاهی کل جواب، به سرور اجازه می‌دن تکرار رو از اجرای دوباره تشخیص بده. قدم بعد: کلید باید به همون درخواست منطقی گره بخوره، نه فقط به یه رشته‌ی متنی.

</div>
-->

---
layout: default
class: sc
section: Match
---

<div class="sc-kicker">Request Match</div>

# Same Key, Same Request

<div class="sc-lead">A key names one logical request. Different parameters must not silently reuse it.</div>

<div class="mt-2 flex flex-col gap-2">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.7rem 1rem; border-color: rgba(52,211,153,0.35)">
<div class="flex items-center justify-between gap-4">
<div class="sc-mono" style="font-size: 1.05rem; color: #d5e0ee">Key A + $1,000</div>
<div class="sc-chip good" style="font-size: 0.75rem; padding: 0.1rem 0.55rem">Process</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.7rem 1rem; border-color: rgba(94,234,212,0.35)">
<div class="flex items-center justify-between gap-4">
<div class="sc-mono" style="font-size: 1.05rem; color: #d5e0ee">Key A + $1,000</div>
<div class="sc-chip teal" style="font-size: 0.75rem; padding: 0.1rem 0.55rem">Return original result</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding: 0.7rem 1rem; border-color: rgba(251,113,133,0.4)">
<div class="flex items-center justify-between gap-4">
<div class="sc-mono" style="font-size: 1.05rem; color: #d5e0ee">Key A + $2,000 <span style="color:#fda4af">≠</span> stored</div>
<div class="sc-chip bad" style="font-size: 0.75rem; padding: 0.1rem 0.55rem">Reject</div>
</div>
</div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.36s; padding: 0.7rem 1rem; border-color: rgba(244,193,74,0.35)">
<div style="font-size: 1.05rem; color: #fde68a">Compare request hash or relevant fields</div>
</div>

<!--
<div dir="rtl">

کلید فقط یه برچسب آزاد نیست. هویت یه درخواست منطقی مشخصه. اگه با کلید A مبلغ $1,000 بیاد، سرور پردازش می‌کنه. اگه همون کلید و همون مبلغ دوباره برسه، باید نتیجه‌ی اصلی رو برگردونه. ولی اگه همون کلید با $2,000 بیاد، نباید بی‌صدا فرض کنه این همون عملیات قبلیه.

ساکت قبول کردن پارامترهای متفاوت خطرناکه. یا پول اشتباهی گرفته می‌شه، یا معنای کلید خراب می‌شه. راه رایج اینه که hash درخواست یا فیلدهای مهم ذخیره بشه و توی تکرارها مقایسه بشه. ناسازگاری باید Reject بشه. حالا می‌ریم سراغ حالت سخت‌تر: وقتی دو تا Retry تقریباً هم‌زمان می‌رسن.

</div>
-->

---
layout: default
class: sc
section: Concurrency
---

<div class="sc-kicker">Concurrency</div>

# Concurrent Retries Need Atomic Reservation

<div class="sc-lead">A separate check followed by an unprotected insert is not enough.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.75rem">
<div class="sc-card bad sc-in" style="--d:.1s; padding: 0.85rem 1rem">
<div class="sc-chip bad" style="font-size: 0.72rem; padding: 0.1rem 0.5rem">Race</div>
<div class="sc-card-title mt-2" style="font-size: 1.1rem">Check-then-insert</div>
<svg viewBox="0 0 400 150" class="sc-svg mt-2">
<text x="70" y="28" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">A</text>
<text x="200" y="28" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">B</text>
<text x="70" y="58" text-anchor="middle" fill="#fda4af" style="font-size: 12px">missing?</text>
<text x="200" y="58" text-anchor="middle" fill="#fda4af" style="font-size: 12px">missing?</text>
<text x="70" y="92" text-anchor="middle" fill="#fda4af" style="font-size: 12px">insert</text>
<text x="200" y="92" text-anchor="middle" fill="#fda4af" style="font-size: 12px">insert</text>
<rect x="40" y="110" width="250" height="32" rx="8" fill="rgba(251,113,133,0.15)" stroke="#fb7185" stroke-width="1.3" />
<text x="165" y="131" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">Both run the effect</text>
</svg>
</div>
<div class="sc-card good sc-in" style="--d:.22s; padding: 0.85rem 1rem">
<div class="sc-chip good" style="font-size: 0.72rem; padding: 0.1rem 0.5rem">Safe</div>
<div class="sc-card-title mt-2" style="font-size: 1.1rem">Atomic reservation</div>
<svg viewBox="0 0 400 150" class="sc-svg mt-2">
<text x="70" y="28" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">A</text>
<text x="200" y="28" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">B</text>
<text x="70" y="58" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px">reserve ✓</text>
<text x="200" y="58" text-anchor="middle" fill="#fda4af" style="font-size: 12px">blocked</text>
<text x="70" y="92" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px">winner</text>
<text x="200" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">duplicate</text>
<rect x="40" y="110" width="250" height="32" rx="8" fill="rgba(52,211,153,0.15)" stroke="#34d399" stroke-width="1.3" />
<text x="165" y="131" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">Only one executes</text>
</svg>
</div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.34s; padding: 0.65rem 1rem; border-color: rgba(244,193,74,0.35)">
<div style="font-size: 1.02rem; color: #fde68a">Example: unique key constraint in the database</div>
</div>

<!--
<div dir="rtl">

اگه دو تا درخواست هم‌زمان برسن و هر دو فقط «ببینن کلید نیست» و بعد جداگانه درج کنن، هر دو ممکنه اثر کسب‌وکار رو اجرا کنن. این همون Race کلاسیک Check-then-insert هست. نگاه کردن کافی نیست، چون بین چک و درج چیزها عوض می‌شن.

رزرو باید اتمی باشه تا فقط یه درخواست برنده‌ی اجرا بشه. مثال رایج، unique constraint روی کلید توی دیتابیسِ: یکی درج می‌شه، دومی به‌عنوان تکراری شناخته می‌شه و نباید اثر رو دوباره انجام بده. درخواست دوم ممکنه صبر کنه، Conflict بگیره، یا بعداً نتیجه‌ی ذخیره‌شده رو بخونه. ولی نباید کپی دوم عملیات رو شروع کنه. حالا اگه اولین درخواست هنوز در حال اجرا باشه چی؟

</div>
-->

---
layout: default
class: sc
section: In Progress
---

<div class="sc-kicker">In Progress</div>

# What If the First Request Is Still Running?

<div class="sc-lead">A retry must never start a second copy of the operation.</div>

<svg viewBox="0 0 920 145" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="35" width="200" height="75" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="140" y="70" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="800">IN_PROGRESS</text>
<text x="140" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">first request active</text>
</g>
<g class="sc-in" style="--d:.2s">
<ScArrow :x1="255" :y1="72" :x2="340" :y2="72" color="#7dd3fc" :width="2.2" dashed flow />
<rect x="360" y="35" width="200" height="75" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="460" y="70" text-anchor="middle" fill="#bae6fd" style="font-size: 16px" font-weight="800">Retry arrives</text>
<text x="460" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">same key</text>
</g>
<g class="sc-in" style="--d:.32s">
<ScArrow :x1="570" :y1="72" :x2="640" :y2="72" color="#a5b4fc" :width="2.2" flow />
<rect x="660" y="25" width="220" height="95" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="770" y="60" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">Do not re-run</text>
<text x="770" y="88" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">wait for completion</text>
<text x="770" y="108" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">then replay result</text>
</g>
</svg>

<div class="sc-grid-3 mt-2" style="gap: 0.65rem">
<div class="sc-card sc-in" style="--d:.4s; padding: 0.75rem 0.9rem; border-color: rgba(94,234,212,0.35)">
<div class="sc-mono" style="font-size: 1.05rem; color: #99f6e4">202 Accepted</div>
<div class="sc-card-sub mt-1">Still working</div>
</div>
<div class="sc-card sc-in" style="--d:.48s; padding: 0.75rem 0.9rem; border-color: rgba(244,193,74,0.35)">
<div style="font-size: 1.05rem; color: #fde68a; font-weight: 700">Wait briefly</div>
<div class="sc-card-sub mt-1">Then return result</div>
</div>
<div class="sc-card sc-in" style="--d:.56s; padding: 0.75rem 0.9rem; border-color: rgba(251,113,133,0.35)">
<div class="sc-mono" style="font-size: 1.05rem; color: #fda4af">409 Conflict</div>
<div class="sc-card-sub mt-1">Ask client to retry later</div>
</div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.64s; padding: 0.55rem 0.9rem; border-color: rgba(251,113,133,0.35)">
<div style="text-align: center; font-size: 1.05rem; color: #fda4af; font-weight: 700">Never start a second copy</div>
</div>

<!--
<div dir="rtl">

اگه کلید توی وضعیت IN_PROGRESS باشه و Retry برسه، API چند تا رفتار ممکن داره. برگردوندن 202 Accepted. یه کم صبر کردن تا نتیجه آماده بشه. یا جواب 409 Conflict تا کلاینت بعداً دوباره تلاش کنه. اینا جایگزین‌های ممکنن، نه اینکه حتماً هر سه رو با هم پیاده کنید.

نکته‌ی مشترک مهم‌تر از فرق‌هاست: هیچ‌کدوم نباید کپی دوم عملیات رو شروع کنن. وقتی کار تموم شد و رکورد COMPLETED شد، Retryهای بعدی می‌تونن نتیجه‌ی ذخیره‌شده رو بگیرن. پس رفتار حین اجرا باید با همون اصل «یه اثر موردنظر» جور باشه. حالا ببینیم خودِ رکورد اصلاً چه چیزایی رو باید نگه داره.

</div>
-->

---
layout: default
class: sc
section: Storage
---

<div class="sc-kicker">Storage</div>

# Store What the Protection Needs

<div class="sc-lead">Durability must match the side effect you are protecting.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.75rem; align-items: stretch">
<div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.65rem 0.9rem"><div style="color:#d5e0ee">Owner + key</div></div>
<div class="sc-card sc-in mt-2" style="--d:.14s; padding: 0.65rem 0.9rem"><div style="color:#d5e0ee">Request hash</div></div>
<div class="sc-card sc-in mt-2" style="--d:.2s; padding: 0.65rem 0.9rem"><div style="color:#d5e0ee">Status</div></div>
<div class="sc-card sc-in mt-2" style="--d:.26s; padding: 0.65rem 0.9rem"><div style="color:#d5e0ee">Created resource</div></div>
<div class="sc-card sc-in mt-2" style="--d:.32s; padding: 0.65rem 0.9rem"><div style="color:#d5e0ee">Optional response</div></div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.9rem 1rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.72rem; padding: 0.1rem 0.5rem">Payment boundary</div>
<svg viewBox="0 0 400 220" class="sc-svg mt-2">
<rect x="30" y="20" width="340" height="80" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.6" />
<text x="200" y="55" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Idempotency record</text>
<text x="200" y="78" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">must survive retries</text>
<rect x="30" y="120" width="340" height="80" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="1.6" />
<text x="200" y="155" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">Business charge</text>
<text x="200" y="178" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">durable side effect</text>
</svg>
<div class="sc-card-sub mt-1">A lossy cache alone is unsuitable protection for a financial charge.</div>
</div>
</div>

<!--
<div dir="rtl">

رکورد حفاظت معمولاً مالک یا کلاینت رو همراه کلید نگه می‌داره تا کلیدها توی محدوده‌ی درست باشن. hash درخواست رو برای تشخیص ناسازگاری. وضعیت رو برای دونستن NEW، IN_PROGRESS یا COMPLETED. منبع ساخته‌شده رو. و گاهی کل جواب رو برای بازپخش دقیق.

ماندگاری باید با اثر محافظت‌شده جور باشه. برای شارژ مالی، اگه رکورد Idempotency ناپدید بشه ولی شارژ مونده باشه، Retry می‌تونه دوباره پول بگیره. دیتابیس مسیر رایجیِ. Redis هم توی بعضی سیستم‌ها استفاده می‌شه، ولی با trade-off دوام و سازگاری. رفتار همه‌ی استقرارهای Redis یکی نیست. یه Cache ازدست‌رفتنیِ صرف، برای حفاظت شارژ کافی نیست. بعد از ذخیره‌سازی، سؤال بعدی نگهداشت کلیدِ: چند وقت؟

</div>
-->

---
layout: default
class: sc
section: Retention
---

<div class="sc-kicker">Retention</div>

# Retention Is a Design Decision

<div class="sc-lead">Choose the window from expected retries and storage cost — 24 hours is an example.</div>

<svg viewBox="0 0 920 160" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<line x1="60" y1="80" x2="860" y2="80" stroke="#2a3f5c" stroke-width="3" />
<circle cx="120" y="80" r="10" fill="#5eead4" />
<text x="120" y="50" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Created</text>
<circle cx="520" y="80" r="12" fill="#f4c14a" />
<text x="520" y="50" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Expiry · e.g. 24h</text>
<circle cx="780" y="80" r="10" fill="#fb7185" />
<text x="780" y="50" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="700">Late retry</text>
<ScArrow :x1="120" :y1="80" :x2="520" :y2="80" color="#5eead4" :width="6" flow />
<ScArrow :x1="520" :y1="80" :x2="780" :y2="80" color="#fb7185" :width="4" dashed />
<text x="320" y="120" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Within window → replay original result</text>
<text x="650" y="120" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="700">After expiry → key may be new</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.75rem">
<div class="sc-card sc-in" style="--d:.2s; padding: 0.75rem 1rem; border-color: rgba(244,193,74,0.35)">
<div style="font-size: 1.05rem; color: #fde68a">Example retention: 24 hours</div>
<div class="sc-card-sub mt-1">Illustrative — not a universal rule</div>
</div>
<div class="sc-card sc-in" style="--d:.3s; padding: 0.75rem 1rem">
<div style="font-size: 1.05rem; color: #d5e0ee">Longer protection ↔ more storage</div>
</div>
</div>

<!--
<div dir="rtl">

کلیدها برای همیشه نگه داشته نمی‌شن. یه مثال رایج نگه‌داشت 24 hours هست، ولی این یه قاعده‌ی جهانی نیست. یه تصمیم طراحیه. داخل پنجره‌ی نگه‌داشت، Retry باید نتیجه‌ی اصلی رو دوباره بگیره. بعد از انقضا، همون کلید ممکنه مثل کلید جدید رفتار کنه.

پس باید پنجره رو نسبت به Retryهای مورد انتظار و هزینه‌ی ذخیره‌سازی انتخاب کنید. اگه Retryهای دیرهنگام محتملن، پنجره‌ی کوتاه خطر تکرار اثر رو بالا می‌بره. اگه خیلی طولانی باشه، هزینه و حجم رکوردها زیاد می‌شه. عدد 24 hours فقط برای ملموس شدنه. حالا به یه شکاف خطرناک دیگه می‌رسیم: وقتی اثر کسب‌وکار انجام شده ولی تکمیل رکورد ثبت نشده.

</div>
-->

---
layout: default
class: sc
section: Consistency
---

<div class="sc-kicker">Consistency</div>

# Keep the Effect and Record Consistent

<div class="sc-lead">Where possible, commit the business change and completed key together.</div>

<svg viewBox="0 0 920 130" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="25" width="160" height="55" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.6" />
<text x="100" y="58" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Order created</text>
<ScArrow :x1="190" :y1="52" :x2="250" :y2="52" color="#fb7185" :width="2.2" />
<rect x="260" y="25" width="140" height="55" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.6" />
<text x="330" y="58" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="800">Crash</text>
<ScArrow :x1="410" :y1="52" :x2="470" :y2="52" color="#fb7185" :width="2.2" dashed />
<rect x="480" y="25" width="220" height="55" rx="12" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="1.6" stroke-dasharray="5 4" />
<text x="590" y="58" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="800">Completion not recorded</text>
<ScArrow :x1="710" :y1="52" :x2="760" :y2="52" color="#f4c14a" :width="2.2" />
<rect x="770" y="25" width="130" height="55" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="835" y="58" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Retry?</text>
</g>
<text class="sc-in" style="--d:.2s; font-size: 14px" x="460" y="110" text-anchor="middle" fill="#fda4af" font-weight="700">Gap → retry may duplicate</text>
</svg>

<div class="sc-card good sc-in mt-2" style="--d:.32s; padding: 0.9rem 1.1rem">
<div class="sc-chip good" style="font-size: 0.72rem; padding: 0.1rem 0.55rem">Preferred</div>
<div class="mt-2" style="font-size: 1.15rem; color: #a7f3d0">One transaction for order + completed key</div>
<div class="sc-card-sub mt-1">Where the business change and idempotency record share a database.</div>
</div>

<!--
<div dir="rtl">

یه شکاف کلاسیک اینه: سفارش ساخته می‌شه، بعد سیستم قبل از ثبت تکمیل کلید از کار می‌افته. رکورد Idempotency کامل نشده، ولی اثر کسب‌وکار هست. Retry ممکنه فکر کنه کار انجام نشده و دوباره سفارش بسازه.

تا جایی که ممکنه، تغییر کسب‌وکار و تکمیل رکورد کلید رو توی یه Transaction دیتابیس با هم Commit کنید. اون‌وقت یا هر دو ثبت می‌شن، یا هیچ‌کدوم. شکاف وسط کمتر می‌شه. البته Transaction دیتابیس به‌طور جادویی سرویس‌های خارجی نامرتبط رو پوشش نمی‌ده. اگه شارژ بیرون از همون دیتابیس باشه، باید برای همون مرز هم یه سازوکار سازگاری جدا فکر کنید. تا اینجا اثر و رکورد رو هم‌تراز کردیم. یه نکته‌ی ظریف دیگه می‌مونه: اثر یکسان لزوماً جواب یکسان نیست.

</div>
-->

---
layout: default
class: sc
section: Responses
---

<div class="sc-kicker">Responses</div>

# Same Effect ≠ Same Response

<div class="sc-lead">Idempotency is about intended effect — responses may still differ.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.75rem">
<div class="sc-card sc-in" style="--d:.1s; padding: 0.9rem 1rem">
<div class="sc-mono" style="font-size: 1.1rem; color: #99f6e4">DELETE /users/123</div>
<div class="mt-3 flex flex-col gap-2">
<div style="color: #a7f3d0; font-size: 1.05rem">First: <span class="sc-mono">200 OK</span> → deleted</div>
<div style="color: #fde68a; font-size: 1.05rem">Second: <span class="sc-mono">404 Not Found</span> → still deleted</div>
</div>
<div class="sc-card-sub mt-3">Final resource state is the same both times</div>
</div>
<div class="sc-card sc-in" style="--d:.22s; padding: 0.9rem 1rem; border-color: rgba(165,180,252,0.4)">
<div class="sc-chip" style="font-size: 0.72rem; padding: 0.1rem 0.5rem">Keyed APIs</div>
<div class="sc-card-title mt-2" style="font-size: 1.15rem">Often replay the original response</div>
<div class="sc-card-sub mt-2">Same key → return the first result bytes when practical</div>
<svg viewBox="0 0 360 90" class="sc-svg mt-3">
<rect x="20" y="15" width="140" height="55" rx="10" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.4" />
<text x="90" y="48" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">Retry</text>
<ScArrow :x1="170" :y1="42" :x2="210" :y2="42" color="#a5b4fc" :width="2" />
<rect x="220" y="15" width="120" height="55" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.4" />
<text x="280" y="48" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="700">Original</text>
</svg>
</div>
</div>

<!--
<div dir="rtl">

Idempotency درباره‌ی اثر موردنظرِ، نه تساوی بایت‌به‌بایت جواب. `DELETE /users/123` رو در نظر بگیرید. بار اول ممکنه 200 OK برگرده و کاربر حذف بشه. بار دوم ممکنه 404 Not Found باشه، چون دیگه وجود نداره. توی هر دو حالت، وضعیت نهایی منبع «حذف‌شده» است. اثر intentional تکرار نشده.

در مقابل، APIهایی که کلید صریح دارن اغلب ترجیح می‌دن جواب اصلی رو عیناً بازپخش کنن تا کلاینت تجربه‌ی پایدارتری ببینه. این یه انتخاب رایج طراحیه، نه خودِ تعریف Idempotency. طبیعی بودن اثر، و بازپخش جواب با کلید، دو لایه‌ی مرتبطن ولی از هم جدا هستن. حالا همه‌ی اینا رو توی یه چک‌لیست جمع می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Checklist
---

<div class="sc-kicker">Checklist</div>

# A Safe Retry Checklist

<div class="sc-lead">From an ambiguous failure to a protected logical operation.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.6rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.7rem 0.85rem">
<div class="sc-chip teal" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">1</div>
<div class="sc-card-title mt-2" style="font-size: 1rem">Reuse one key per operation</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.7rem 0.85rem">
<div class="sc-chip teal" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">2</div>
<div class="sc-card-title mt-2" style="font-size: 1rem">Match the request</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.7rem 0.85rem">
<div class="sc-chip teal" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">3</div>
<div class="sc-card-title mt-2" style="font-size: 1rem">Reserve atomically</div>
</div>
<div class="sc-card sc-in" style="--d:.26s; padding: 0.7rem 0.85rem">
<div class="sc-chip gold" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">4</div>
<div class="sc-card-title mt-2" style="font-size: 1rem">Handle IN_PROGRESS</div>
</div>
<div class="sc-card sc-in" style="--d:.32s; padding: 0.7rem 0.85rem">
<div class="sc-chip gold" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">5</div>
<div class="sc-card-title mt-2" style="font-size: 1rem">Persist and retain appropriately</div>
</div>
<div class="sc-card sc-in" style="--d:.38s; padding: 0.7rem 0.85rem">
<div class="sc-chip gold" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">6</div>
<div class="sc-card-title mt-2" style="font-size: 1rem">Keep effect and record consistent</div>
</div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.5s; padding: 0.85rem 1.1rem; border-color: rgba(244,193,74,0.45)">
<div style="text-align: center; font-size: 1.2rem; color: #fde68a; font-weight: 700">Where could a retry duplicate a side effect in your API?</div>
</div>

<!--
<div dir="rtl">

جمع‌بندی مسیر از شکست مبهم تا Retry امن اینه: برای هر عملیات منطقی یه کلید بسازید و توی تکرارها همون رو دوباره بفرستید. درخواست رو با hash یا فیلدهای مهم تطبیق بدید. رزرو کلید رو اتمی کنید. وضعیت IN_PROGRESS رو طوری مدیریت کنید که کپی دوم اجرا نشه. رکورد رو با دوام و نگه‌داشت متناسب ذخیره کنید. و تا جایی که ممکنه اثر کسب‌وکار و تکمیل رکورد رو هم‌تراز نگه دارید.

اگه جواب گم بشه ولی این حلقه برقرار باشه، تکرار نباید شارژ دوباره، سفارش اضافه، یا اثر ناخواسته‌ی دیگه‌ای بسازه. سؤال پایانی برای طراحی یا بازبینی API خودتون اینه: کجا یه Retry می‌تونه اثر جانبی رو توی سیستمتون تکرار کنه؟ همون نقطه، جای شروع حفاظت Idempotency هست.

</div>
-->
