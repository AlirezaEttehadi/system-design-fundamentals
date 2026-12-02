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
<path d="M148 145 H210" stroke="#5eead4" stroke-width="2.4" />
<polygon points="210,140 222,145 210,150" fill="#5eead4" />
<text x="180" y="132" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">request</text>
</g>
<g class="sc-in" style="--d:.28s">
<rect x="230" y="110" width="110" height="100" rx="16" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="2" />
<text x="285" y="155" text-anchor="middle" fill="#c7d2fe" style="font-size: 16px" font-weight="800">API</text>
<text x="285" y="180" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">server</text>
</g>
<g class="sc-in" style="--d:.38s">
<path d="M350 145 H400" stroke="#34d399" stroke-width="2.4" />
<polygon points="400,140 412,145 400,150" fill="#34d399" />
</g>
<g class="sc-in" style="--d:.48s">
<rect x="340" y="220" width="120" height="72" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.8" />
<text x="400" y="252" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Effect</text>
<text x="400" y="274" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">side effect done</text>
</g>
<g class="sc-in" style="--d:.6s">
<path d="M230 175 H148" stroke="#fb7185" stroke-width="2.4" stroke-dasharray="7 5" />
<line x1="175" y1="160" x2="205" y2="190" stroke="#fb7185" stroke-width="2.6" />
<line x1="205" y1="160" x2="175" y2="190" stroke="#fb7185" stroke-width="2.6" />
<text x="190" y="210" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">response lost</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام و خوش اومدید به جلسه‌ی بیست‌وسوم از مجموعه‌ی ⁨System Design Foundations⁩. موضوع این ویدیو ⁨Idempotency⁩ است: چطور یک عملیات منطقی را طوری طراحی کنیم که ⁨Retry⁩ امن باشد.

در سیستم‌های واقعی، کلاینت همیشه جواب قطعی نمی‌گیرد. درخواست ممکن است به سرور برسد، اثر کسب‌وکار هم اعمال شود، ولی پاسخ در راه گم شود، زمانش تمام شود، یا اتصال قطع شود. در این حالت کلاینت نمی‌داند عملیات موفق شده یا نه؛ و اگر دوباره همان کار را بفرستد، ممکن است اثر ناخواسته‌ای مثل شارژ دوباره‌ی کارت رخ بدهد.

سؤال راهنمای این جلسه همین است: وقتی پاسخ گم می‌شود، چطور مطمئن شویم تکرار درخواست همان اثر موردنظر را یک‌بار ایجاد کند، نه چندبار؟ در ادامه از تعریف و مثال‌های طبیعی شروع می‌کنیم، بعد به ⁨Idempotency Key⁩، چرخه‌ی عمر سمت سرور، همزمانی، ماندگاری و ثبات می‌رسیم.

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
<path d="M200 60 H350" stroke="#5eead4" stroke-width="2.2" />
<polygon points="350,55 362,60 350,65" fill="#5eead4" />
<text x="275" y="48" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">1 · Charge ₹1,000</text>
</g>

<g v-click class="sc-in" style="--d:.08s">
<rect x="700" y="40" width="180" height="70" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.8" />
<text x="790" y="72" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">Charge succeeds</text>
<path d="M570 60 H690" stroke="#34d399" stroke-width="2.2" />
<polygon points="690,55 702,60 690,65" fill="#34d399" />
</g>

<g v-click class="sc-in" style="--d:.08s">
<path d="M350 95 H210" stroke="#fb7185" stroke-width="2.2" stroke-dasharray="7 5" />
<line x1="255" y1="82" x2="285" y2="108" stroke="#fb7185" stroke-width="2.4" />
<line x1="285" y1="82" x2="255" y2="108" stroke="#fb7185" stroke-width="2.4" />
<text x="280" y="128" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="700">2 · Response lost</text>
</g>

<g v-click class="sc-in" style="--d:.08s">
<path d="M200 175 H350" stroke="#f4c14a" stroke-width="2.2" />
<polygon points="350,170 362,175 350,180" fill="#f4c14a" />
<text x="275" y="164" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">3 · Client retries</text>
</g>

<g v-click class="sc-in" style="--d:.08s">
<rect x="250" y="220" width="420" height="60" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.8" />
<text x="460" y="256" text-anchor="middle" fill="#fda4af" style="font-size: 18px" font-weight="800">Risk: charged twice</text>
</g>
</svg>

<!--
<div dir="rtl">

بیایید با مثال پرداخت شروع کنیم. کلاینت درخواست شارژ ⁨₹1,000⁩ را می‌فرستد. سرور پرداخت را انجام می‌دهد و شارژ موفق می‌شود؛ ولی پاسخ در شبکه گم می‌شود. از دید کلاینت، فقط یک قطعی یا ⁨Timeout⁩ دیده می‌شود—نه موفقیت، نه شکست قطعی.

کلاینت چه باید بکند؟ اگر دوباره همان پرداخت را بفرستد و سرور هیچ حفاظتی نداشته باشد، ممکن است کارت دو بار شارژ شود. مشکل اینجاست که نبودِ پاسخ، وضعیت سمت سرور را روشن نمی‌کند؛ اثر ممکن است قبلاً رخ داده باشد. دقیقاً برای همین به مفهوم ⁨Idempotency⁩ نیاز داریم: تکرار امنِ یک عملیات منطقی. حالا تعریف را با دو اثر خیلی متفاوت مقایسه می‌کنیم.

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

یک عملیات وقتی ⁨Idempotent⁩ است که تکرارش همان اثر موردنظر را بدهد که یک‌بار انجام دادنش می‌دهد. دقت کنید: صحبت از اثر intentional سیستم است، نه لزوماً یکسان بودن بایت‌به‌بایت پاسخ‌ها.

مثال اول طبیعی است: وضعیت را روی ⁨ACTIVE⁩ بگذارید. یک‌بار بگذارید، وضعیت ⁨ACTIVE⁩ می‌شود؛ دوبار هم بگذارید، باز همان ⁨ACTIVE⁩ است. اثر نهایی عوض نمی‌شود. مثال دوم متفاوت است: اضافه کردن ⁨$10⁩ به موجودی. یک‌بار یعنی ⁨+$10⁩؛ دوبار یعنی ⁨+$20⁩. اینجا تکرار، اثر بیشتری می‌سازد.

پس معیار این نیست که درخواست قشنگ به نظر برسد؛ معیار این است که اگر همان عملیات منطقی دوباره اجرا شود، آیا اثر موردنظر تکرار می‌شود یا نه. در اسلاید بعد چند عملیات را می‌بینیم که ذاتاً به سمت همان حالت نهایی می‌روند.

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
<path d="M140 45 H210" stroke="#5eead4" stroke-width="2" />
<path d="M140 115 H210" stroke="#5eead4" stroke-width="2" />
<path d="M210 45 V115" stroke="#5eead4" stroke-width="2" />
<path d="M210 80 H250" stroke="#34d399" stroke-width="2" />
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

بعضی عملیات‌ها ذاتاً ⁨Idempotent⁩ هستند، چون به یک حالت مطلوب می‌رسند. ایمیل را روی یک مقدار مشخص بگذارید؛ سفارش را ⁨SHIPPED⁩ کنید؛ کاربر ⁨123⁩ را حذف کنید. اگر همان درخواست دوباره برسد، معمولاً اثر موردنظر جدیدی اضافه نمی‌شود: ایمیل همان است، وضعیت همان ⁨SHIPPED⁩ است، و کاربر از قبل حذف شده.

به همین دلیل متدهای ⁨PUT⁩ و ⁨DELETE⁩ عموماً طوری طراحی می‌شوند که ⁨Idempotent⁩ باشند. ولی این یک ویژگی طراحی است، نه ضمانت خودکار هر پیاده‌سازی. اگر سرور در ⁨DELETE⁩ کار جانبی غیرمرتبطی را هم تکرار کند، ممکن است اثر ناخواسته بسازد. پس «طبیعی بودن» کمک می‌کند، ولی جایگزین طراحی دقیق نیست. حالا ببینیم وقتی عملیات ذاتاً ⁨Idempotent⁩ نیست چه می‌شود.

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
<path d="M200 60 H280" stroke="#5eead4" stroke-width="2" />
<polygon points="280,55 292,60 280,65" fill="#5eead4" />
<rect x="300" y="25" width="240" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="420" y="55" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">POST /orders</text>
<text x="420" y="76" text-anchor="middle" fill="#99f6e4" style="font-size: 13px">→ order 1001</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="30" y="140" width="160" height="60" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="110" y="176" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Retry</text>
<path d="M200 170 H280" stroke="#f4c14a" stroke-width="2" />
<polygon points="280,165 292,170 280,175" fill="#f4c14a" />
<rect x="300" y="135" width="240" height="70" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.6" />
<text x="420" y="165" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">POST /orders</text>
<text x="420" y="186" text-anchor="middle" fill="#fda4af" style="font-size: 13px">→ order 1002</text>
</g>
<g class="sc-in" style="--d:.32s">
<path d="M550 60 H620" stroke="#34d399" stroke-width="2" />
<path d="M550 170 H620" stroke="#fb7185" stroke-width="2" />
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

⁨POST /orders⁩ را تصور کنید. تلاش اول سفارش ⁨1001⁩ را می‌سازد. اگر کلاینت به‌خاطر پاسخ گم‌شده همان ⁨POST⁩ را تکرار کند و سرور آن را یک درخواست جدید بداند، سفارش ⁨1002⁩ ساخته می‌شود. حالا دو منبع جدا دارید، در حالی که قصد کلاینت یک سفارش بوده است.

شارژ کارت هم همین‌طور است: «دوباره شارژ کن» معمولاً یعنی یک شارژ دیگر، نه بازگرداندن همان نتیجه‌ی قبلی. این عملیات‌ها ذاتاً ⁨Idempotent⁩ نیستند؛ برای ⁨Retry⁩ امن به حفاظت صریح نیاز دارند. ابزار رایج همین حفاظت، یک کلید برای هر عملیات منطقی است. در اسلاید بعد می‌بینیم کلاینت چطور باید آن کلید را بسازد و دوباره استفاده کند.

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
<path d="M250 157 H360" stroke="#5eead4" stroke-width="2" />
<path d="M250 232 H360" stroke="#5eead4" stroke-width="2" />
<path d="M360 157 V232" stroke="#5eead4" stroke-width="2" />
<path d="M360 195 H430" stroke="#f4c14a" stroke-width="2.2" />
<polygon points="430,190 442,195 430,200" fill="#f4c14a" />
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

ایده‌ی ساده ولی حیاتی این است: برای هر عملیات منطقی، کلاینت یک ⁨Idempotency Key⁩ می‌سازد—مثلاً ⁨payment:7842⁩—و آن را قبل از اولین تلاش تولید می‌کند. همان کلید باید روی هر ⁨Retry⁩ همان عملیات دوباره فرستاده شود.

اگر کلاینت برای هر تلاش کلید جدید بسازد، سرور هر درخواست را عملیات تازه‌ای می‌بیند و کل سازوکار از بین می‌رود. برعکس، وقتی عملیات منطقی واقعاً جدید است—مثلاً پرداخت دیگری—باید کلید جدید بگیرید. کلید هویتِ «همین کار» است، نه برچسب تصادفی هر بسته‌ی شبکه. حالا ببینیم سرور با این کلید چه چرخه‌ای طی می‌کند.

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
<path class="sc-in" style="--d:.16s" d="M250 60 H310" stroke="#5eead4" stroke-width="2.2" />
<polygon class="sc-in" style="--d:.16s" points="310,55 322,60 310,65" fill="#5eead4" />
<g class="sc-in" style="--d:.24s">
<rect x="330" y="25" width="220" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="440" y="66" text-anchor="middle" fill="#fde68a" style="font-size: 18px" font-weight="800">IN_PROGRESS</text>
</g>
<path class="sc-in" style="--d:.32s" d="M560 60 H620" stroke="#5eead4" stroke-width="2.2" />
<polygon class="sc-in" style="--d:.32s" points="620,55 632,60 620,65" fill="#5eead4" />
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
payment:7842 &nbsp;|&nbsp; charge ₹1,000 &nbsp;|&nbsp; COMPLETED &nbsp;|&nbsp; 201 Created, pay_581
</div>
</div>

<!--
<div dir="rtl">

سمت سرور، کلید معمولاً چنین مسیری را طی می‌کند: اول ⁨NEW⁩ است و رزرو می‌شود؛ بعد وارد ⁨IN_PROGRESS⁩ می‌شود و اثر کسب‌وکار اجرا می‌گردد؛ سپس با ذخیره‌ی نتیجه به ⁨COMPLETED⁩ می‌رسد. اگر درخواست تکراری وقتی برسد که کار تمام شده، سرور باید همان نتیجه‌ی ذخیره‌شده را برگرداند، نه این‌که دوباره شارژ کند یا منبع تازه بسازد.

رکورد نمونه را ببینید: کلید ⁨payment:7842⁩، درخواست شارژ ⁨₹1,000⁩، وضعیت ⁨COMPLETED⁩، و نتیجه‌ای مثل ⁨201 Created⁩ همراه با شناسه‌ی ⁨pay_581⁩. فیلدهای رکورد—مالک، هش درخواست، وضعیت، منبع ساخته‌شده، و گاه کل پاسخ—به سرور اجازه می‌دهند تکرار را از اجرای دوباره تشخیص دهد. قدم بعد: کلید باید به همان درخواست منطقی گره بخورد، نه فقط به یک رشته‌ی متنی.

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
<div class="sc-mono" style="font-size: 1.05rem; color: #d5e0ee">Key A + ₹1,000</div>
<div class="sc-chip good" style="font-size: 0.75rem; padding: 0.1rem 0.55rem">Process</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.7rem 1rem; border-color: rgba(94,234,212,0.35)">
<div class="flex items-center justify-between gap-4">
<div class="sc-mono" style="font-size: 1.05rem; color: #d5e0ee">Key A + ₹1,000</div>
<div class="sc-chip teal" style="font-size: 0.75rem; padding: 0.1rem 0.55rem">Return original result</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding: 0.7rem 1rem; border-color: rgba(251,113,133,0.4)">
<div class="flex items-center justify-between gap-4">
<div class="sc-mono" style="font-size: 1.05rem; color: #d5e0ee">Key A + ₹2,000 <span style="color:#fda4af">≠</span> stored</div>
<div class="sc-chip bad" style="font-size: 0.75rem; padding: 0.1rem 0.55rem">Reject</div>
</div>
</div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.36s; padding: 0.7rem 1rem; border-color: rgba(244,193,74,0.35)">
<div style="font-size: 1.05rem; color: #fde68a">Compare request hash or relevant fields</div>
</div>

<!--
<div dir="rtl">

کلید فقط یک برچسب آزاد نیست؛ هویت یک درخواست منطقی مشخص است. اگر با کلید ⁨A⁩ مبلغ ⁨₹1,000⁩ بیاید، سرور پردازش می‌کند. اگر همان کلید و همان مبلغ دوباره برسد، باید نتیجه‌ی اصلی را برگرداند. اما اگر همان کلید با ⁨₹2,000⁩ بیاید، نباید بی‌صدا آن را همان عملیات قبلی فرض کند.

ساکت قبول کردن پارامترهای متفاوت خطرناک است: یا پول اشتباهی گرفته می‌شود، یا معنای کلید خراب می‌شود. راه رایج این است که هش درخواست یا فیلدهای مهم ذخیره شود و در تکرارها مقایسه گردد. ناسازگاری باید ⁨Reject⁩ شود. حالا سراغ حالت سخت‌تر می‌رویم: وقتی دو ⁨Retry⁩ تقریباً هم‌زمان می‌رسند.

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

اگر دو درخواست هم‌زمان برسند و هر دو فقط «ببینند کلید نیست» و بعد جداگانه درج کنند، هر دو ممکن است اثر کسب‌وکار را اجرا کنند. این همان ⁨Race⁩ کلاسیک ⁨Check-then-insert⁩ است: نگاه کردن کافی نیست، چون بین چک و درج چیزها عوض می‌شوند.

رزرو باید اتمی باشد تا فقط یک درخواست برنده‌ی اجرا شود. مثال رایج، قید یکتایی روی کلید در پایگاه‌داده است: یکی درج می‌شود، دومی به‌عنوان تکراری شناخته می‌شود و نباید اثر را دوباره انجام دهد. درخواست دوم ممکن است صبر کند، ⁨Conflict⁩ بگیرد، یا بعداً نتیجه‌ی ذخیره‌شده را بخواند—ولی نباید کپی دوم عملیات را شروع کند. حالا اگر اولین درخواست هنوز در حال اجرا باشد چه؟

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
<path d="M255 72 H340" stroke="#7dd3fc" stroke-width="2.2" stroke-dasharray="6 4" />
<polygon points="340,67 352,72 340,77" fill="#7dd3fc" />
<rect x="360" y="35" width="200" height="75" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="460" y="70" text-anchor="middle" fill="#bae6fd" style="font-size: 16px" font-weight="800">Retry arrives</text>
<text x="460" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">same key</text>
</g>
<g class="sc-in" style="--d:.32s">
<path d="M570 72 H640" stroke="#a5b4fc" stroke-width="2.2" />
<polygon points="640,67 652,72 640,77" fill="#a5b4fc" />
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

اگر کلید در وضعیت ⁨IN_PROGRESS⁩ باشد و ⁨Retry⁩ برسد، ⁨API⁩ چند رفتار ممکن دارد: برگرداندن ⁨202 Accepted⁩، کمی صبر کردن تا نتیجه آماده شود، یا پاسخ ⁨409 Conflict⁩ تا کلاینت بعداً دوباره تلاش کند. این‌ها جایگزین‌های ممکن‌اند، نه این‌که حتماً هر سه را با هم پیاده کنید.

نکته‌ی مشترک مهم‌تر از تفاوت‌هاست: هیچ‌کدام نباید کپی دوم عملیات را شروع کنند. وقتی کار تمام شد و رکورد ⁨COMPLETED⁩ شد، ⁨Retry⁩های بعدی می‌توانند نتیجه‌ی ذخیره‌شده را بگیرند. پس رفتار حین اجرا باید با همان اصل «یک اثر موردنظر» سازگار بماند. حالا ببینیم خودِ رکورد اصلاً چه چیزهایی را باید نگه دارد.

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

رکورد حفاظت معمولاً مالک یا کلاینت را همراه کلید نگه می‌دارد تا کلیدها در محدوده‌ی درست باشند؛ هش درخواست را برای تشخیص ناسازگاری؛ وضعیت را برای دانستن ⁨NEW⁩، ⁨IN_PROGRESS⁩ یا ⁨COMPLETED⁩؛ منبع ساخته‌شده را؛ و گاهی کل پاسخ را برای بازپخش دقیق.

ماندگاری باید با اثر محافظت‌شده جور باشد. برای شارژ مالی، اگر رکورد ⁨Idempotency⁩ ناپدید شود ولی شارژ مانده باشد، ⁨Retry⁩ می‌تواند دوباره پول بگیرد. پایگاه‌داده مسیر رایجی است. ⁨Redis⁩ هم در بعضی سیستم‌ها استفاده می‌شود، ولی با بده‌بستان دوام و سازگاری؛ رفتار همه‌ی استقرارهای ⁨Redis⁩ یکسان نیست. کشِ ازدست‌رفتنیِ صرف، برای حفاظت شارژ کافی نیست. بعد از ذخیره‌سازی، سؤال بعدی نگهداشت کلید است: چند وقت؟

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
<path d="M120 80 H520" stroke="#5eead4" stroke-width="6" stroke-linecap="round" />
<path d="M520 80 H780" stroke="#fb7185" stroke-width="4" stroke-dasharray="8 6" stroke-linecap="round" />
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

کلیدها برای همیشه نگه داشته نمی‌شوند. یک مثال رایج نگه‌داشت ⁨24 hours⁩ است، ولی این یک قاعده‌ی جهانی نیست؛ یک تصمیم طراحی است. داخل پنجره‌ی نگه‌داشت، ⁨Retry⁩ باید نتیجه‌ی اصلی را دوباره بگیرد. بعد از انقضا، همان کلید ممکن است مثل کلید جدید رفتار کند.

پس باید پنجره را نسبت به ⁨Retry⁩های مورد انتظار و هزینه‌ی ذخیره‌سازی انتخاب کنید. اگر ⁨Retry⁩های دیرهنگام محتمل‌اند، پنجره‌ی کوتاه خطر تکرار اثر را بالا می‌برد؛ اگر خیلی طولانی باشد، هزینه و حجم رکوردها زیاد می‌شود. عدد ⁨24 hours⁩ فقط برای ملموس شدن است. حالا به یک شکاف خطرناک دیگر می‌رسیم: وقتی اثر کسب‌وکار انجام شده ولی تکمیل رکورد ثبت نشده است.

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
<path d="M190 52 H250" stroke="#fb7185" stroke-width="2.2" />
<rect x="260" y="25" width="140" height="55" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.6" />
<text x="330" y="58" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="800">Crash</text>
<path d="M410 52 H470" stroke="#fb7185" stroke-width="2.2" stroke-dasharray="6 4" />
<rect x="480" y="25" width="220" height="55" rx="12" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="1.6" stroke-dasharray="5 4" />
<text x="590" y="58" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="800">Completion not recorded</text>
<path d="M710 52 H760" stroke="#f4c14a" stroke-width="2.2" />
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

یک شکاف کلاسیک این است: سفارش ساخته می‌شود، بعد سیستم قبل از ثبت تکمیل کلید از کار می‌افتد. رکورد ⁨Idempotency⁩ کامل نشده، ولی اثر کسب‌وکار هست. ⁨Retry⁩ ممکن است فکر کند کار انجام نشده و دوباره سفارش بسازد.

تا جایی که ممکن است، تغییر کسب‌وکار و تکمیل رکورد کلید را در یک ⁨Transaction⁩ پایگاه‌داده با هم ⁨Commit⁩ کنید. آن‌وقت یا هر دو ثبت می‌شوند، یا هیچ‌کدام؛ شکاف وسط کمتر می‌شود. البته ⁨Transaction⁩ پایگاه‌داده به‌طور جادویی سرویس‌های خارجی نامرتبط را پوشش نمی‌دهد؛ اگر شارژ بیرون از همان پایگاه باشد، باید برای همان مرز هم سازوکار سازگاری جدا فکر کنید. تا اینجا اثر و رکورد را هم‌تراز کردیم؛ یک نکته‌ی ظریف دیگر می‌ماند: اثر یکسان لزوماً پاسخ یکسان نیست.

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
<path d="M170 42 H210" stroke="#a5b4fc" stroke-width="2" />
<rect x="220" y="15" width="120" height="55" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.4" />
<text x="280" y="48" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="700">Original</text>
</svg>
</div>
</div>

<!--
<div dir="rtl">

⁨Idempotency⁩ درباره‌ی اثر موردنظر است، نه تساوی بایت‌به‌بایت پاسخ. ⁨DELETE /users/123⁩ را در نظر بگیرید: بار اول ممکن است ⁨200 OK⁩ برگردد و کاربر حذف شود؛ بار دوم ممکن است ⁨404 Not Found⁩ باشد، چون دیگر وجود ندارد. در هر دو حالت، وضعیت نهایی منبع «حذف‌شده» است؛ اثر intentional تکرار نشده است.

در مقابل، ⁨API⁩هایی که کلید صریح دارند اغلب ترجیح می‌دهند پاسخ اصلی را عیناً بازپخش کنند تا کلاینت تجربه‌ی پایدارتری ببیند. این یک انتخاب رایج طراحی است، نه همان تعریف بنیادین ⁨Idempotency⁩. طبیعی بودن اثر، و بازپخش پاسخ با کلید، دو لایه‌ی مرتبط ولی متمایزند. حالا همه‌ی این‌ها را در یک چک‌لیست جمع می‌کنیم.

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

جمع‌بندی مسیر از شکست مبهم تا ⁨Retry⁩ امن این است: برای هر عملیات منطقی یک کلید بسازید و در تکرارها همان را دوباره بفرستید؛ درخواست را با هش یا فیلدهای مهم تطبیق دهید؛ رزرو کلید را اتمی کنید؛ وضعیت ⁨IN_PROGRESS⁩ را طوری مدیریت کنید که کپی دوم اجرا نشود؛ رکورد را با دوام و نگه‌داشت متناسب ذخیره کنید؛ و تا جای ممکن اثر کسب‌وکار و تکمیل رکورد را هم‌تراز نگه دارید.

اگر پاسخ گم شود ولی این حلقه برقرار باشد، تکرار نباید شارژ دوباره، سفارش اضافه، یا اثر ناخواسته‌ی دیگری بسازد. سؤال پایانی برای طراحی یا بازبینی ⁨API⁩ خودتان این است: کجا یک ⁨Retry⁩ می‌تواند اثر جانبی را در سیستمتان تکرار کند؟ همان نقطه، جای شروع حفاظت ⁨Idempotency⁩ است.

</div>
-->
