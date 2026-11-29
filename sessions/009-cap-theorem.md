---
theme: default
title: CAP Theorem
info: |
  CAP Theorem — System Design Fundamentals, Session 09.
  A Persian-narrated educational video explaining what happens to replicated data during a network partition, CAP Consistency vs ACID Consistency, CAP Availability, Partition Tolerance, why "pick two" is too simple, operation-level CP and AP choices, CA, and PACELC.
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
duration: 15min
timer: countdown
defaults:
  layout: default
seoMeta:
  ogTitle: CAP Theorem
  ogDescription: What should a system do during a network partition?
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 47%">
<div class="sc-kicker">System Design Fundamentals · Session 09</div>
<h1 style="font-size: 3.7rem; line-height: 1.02">CAP Theorem</h1>
<div class="mt-3 text-xl muted leading-snug">What should a system do during a network partition?</div>
<div class="mt-5 flex flex-col gap-2.5 text-sm">
<div class="flex items-center gap-2.5">
<span class="sc-chip teal" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">Replicated data</span>
<span style="color: #d5e0ee">Multiple servers holding copies across regions</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip bad" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">Broken link</span>
<span style="color: #d5e0ee">Nodes stay healthy, but cannot communicate</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip gold" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">Operation choice</span>
<span style="color: #d5e0ee">Consistency vs Availability when split</span>
</div>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 480 340" class="sc-svg">
<g class="sc-in" style="--d:.1s">
<rect x="14" y="42" width="182" height="220" rx="18" fill="rgba(16,27,43,0.9)" stroke="#5eead4" stroke-width="2" />
<text x="105" y="70" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800" letter-spacing="1.4">REGION A</text>
<ScGlyph kind="db" :x="105" :y="144" :scale="0.95" label="Store Replica A" :labelSize="14" />
<rect x="44" y="216" width="122" height="28" rx="9" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="1.5" />
<text x="105" y="234" text-anchor="middle" fill="#a7f3d0" style="font-size: 12.5px" font-weight="700">Healthy</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="284" y="42" width="182" height="220" rx="18" fill="rgba(16,27,43,0.9)" stroke="#7dd3fc" stroke-width="2" />
<text x="375" y="70" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800" letter-spacing="1.4">REGION B</text>
<ScGlyph kind="db" :x="375" :y="144" :scale="0.95" label="Store Replica B" :labelSize="14" />
<rect x="314" y="216" width="122" height="28" rx="9" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="1.5" />
<text x="375" y="234" text-anchor="middle" fill="#a7f3d0" style="font-size: 12.5px" font-weight="700">Healthy</text>
</g>
<g class="sc-in" style="--d:.4s">
<line x1="202" y1="144" x2="278" y2="144" stroke="#f87171" stroke-width="3" stroke-dasharray="7 6" />
<circle cx="240" cy="144" r="19" fill="#1a1118" stroke="#f87171" stroke-width="2.5" />
<path d="M232 136 L248 152 M248 136 L232 152" stroke="#f87171" stroke-width="3" stroke-linecap="round" />
<rect x="190" y="92" width="100" height="24" rx="12" fill="rgba(248,113,113,0.18)" stroke="#f87171" stroke-width="1.5" />
<text x="240" y="108" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="800" letter-spacing="1">PARTITION</text>
</g>
<g class="sc-in" style="--d:.6s">
<rect x="32" y="284" width="416" height="34" rx="10" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="240" y="305" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="600">Online Store · Replicated across two regions</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام و خوش اومدید به جلسه‌ی نهم از مجموعه‌ی System Design Fundamentals. توی این جلسه می‌خوایم درباره‌ی یکی از معروف‌ترین و در عین حال بدفهمیده‌شده‌ترین مفاهیم سیستم‌های توزیع‌شده صحبت کنیم: CAP Theorem.

خیلی وقت‌ها CAP Theorem رو خیلی ساده و اشتباه خلاصه می‌کنن و می‌گن «از بین سه تا ویژگی فقط دوتاش رو انتخاب کن». اما این نگاه ساده باعث می‌شه اصل ماجرا رو از دست بدیم. CAP Theorem در واقع یک ابزار ذهنیه برای فکر کردن به سیستم‌های دارای داده‌ی تکرارشده یا replicated data، درست در لحظه‌ای که سرورها به خاطر یک network partition نمی‌تونن با هم ارتباط برقرار کنن.

سؤال اصلی این جلسه خیلی مشخصه: وقتی یک فروشگاه آنلاین روی دو منطقه‌ی مختلف، یعنی Region A و Region B، کپی‌های داده‌ش رو نگه می‌داره و ارتباط بین این دو منطقه قطع می‌شه، سیستم باید چیکار کنه؟

توی حدود ۱۲ تا ۱۵ دقیقه‌ی آینده، با کمک همین مثال فروشگاه آنلاین، دقیق می‌بینیم Consistency، Availability و Partition Tolerance توی CAP دقیقاً چه معنایی دارن، چرا شعار «دوتا رو انتخاب کن» گمراه‌کننده‌ست، تفاوت CP و AP و جایگاه CA چیه، و در نهایت PACELC چه نکته‌ای رو برای حالت عادی شبکه اضافه می‌کنه.

</div>
-->

---
layout: default
class: sc
section: The Scenario
---

<div class="sc-kicker">The Online Store Example</div>

# The Store Splits

<div class="sc-lead">Both regions start with the same price — then an update lands right before the link fails.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
<!-- Step 1: Both regions start at $50 -->
<rect x="210" y="22" width="236" height="218" rx="18" fill="rgba(16,27,43,0.92)" stroke="#5eead4" stroke-width="2" />
<text x="328" y="48" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800" letter-spacing="1.4">REGION A · HEALTHY</text>
<ScGlyph kind="db" :x="328" :y="112" :scale="0.88" label="Replica A" :labelSize="14" />

<rect x="574" y="22" width="236" height="218" rx="18" fill="rgba(16,27,43,0.92)" stroke="#7dd3fc" stroke-width="2" />
<text x="692" y="48" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800" letter-spacing="1.4">REGION B · HEALTHY</text>
<ScGlyph kind="db" :x="692" :y="112" :scale="0.88" label="Replica B" :labelSize="14" />

<!-- Initial price badges -->
<rect x="262" y="178" width="132" height="42" rx="11" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.8" />
<text x="328" y="195" text-anchor="middle" fill="#93a6bd" style="font-size: 10.5px" font-weight="700" letter-spacing="1">PRODUCT PRICE</text>
<text x="328" y="214" text-anchor="middle" fill="#eaf0f8" style="font-size: 17px" font-weight="800" class="sc-mono">$50</text>

<rect x="626" y="178" width="132" height="42" rx="11" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.8" />
<text x="692" y="195" text-anchor="middle" fill="#93a6bd" style="font-size: 10.5px" font-weight="700" letter-spacing="1">PRODUCT PRICE</text>
<text x="692" y="214" text-anchor="middle" fill="#f4c14a" style="font-size: 17px" font-weight="800" class="sc-mono">$50</text>

<!-- Step 2: Admin updates Region A to $60 -->
<g v-click="1">
<ScGlyph kind="user" :x="56" :y="112" :scale="0.84" label="Admin" sub="updates price" :labelSize="13.5" />
<ScArrow :x1="92" :y1="112" :x2="206" :y2="112" color="#34d399" :width="2.6" flow label="SET $60 · OK" :ly="-12" :labelSize="12.5" />
<rect x="262" y="178" width="132" height="42" rx="11" fill="rgba(52,211,153,0.16)" stroke="#34d399" stroke-width="2.2" />
<text x="328" y="195" text-anchor="middle" fill="#a7f3d0" style="font-size: 10.5px" font-weight="700" letter-spacing="1">CONFIRMED</text>
<text x="328" y="214" text-anchor="middle" fill="#eaf0f8" style="font-size: 18px" font-weight="800" class="sc-mono">$50 → $60</text>
</g>

<!-- Step 3: Link fails before replication reaches Region B -->
<g v-click="2">
<line x1="452" y1="112" x2="568" y2="112" stroke="#f87171" stroke-width="3" stroke-dasharray="7 6" />
<circle cx="510" cy="112" r="20" fill="#1a1118" stroke="#f87171" stroke-width="2.6" />
<path d="M502 104 L518 120 M518 104 L502 120" stroke="#f87171" stroke-width="3" stroke-linecap="round" />
<rect x="454" y="54" width="112" height="24" rx="12" fill="rgba(248,113,113,0.2)" stroke="#f87171" stroke-width="1.5" />
<text x="510" y="70" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="800" letter-spacing="1">LINK FAILS</text>
<text x="510" y="152" text-anchor="middle" fill="#fca5a5" style="font-size: 12px" font-weight="700">Replication blocked</text>
</g>

<!-- Step 4: Nearby customer can still reach Region B -->
<g v-click="3">
<ScGlyph kind="user" :x="874" :y="112" :scale="0.82" label="Customer" sub="nearby" :labelSize="13.5" />
<ScArrow :x1="840" :y1="112" :x2="812" :y2="112" color="#7dd3fc" :width="2.4" />
</g>
</svg>

<div v-click="3" class="sc-chips mt-3" style="justify-content: center">
<span class="sc-chip good" style="font-size: 0.98rem">Region A: $60 (healthy)</span>
<span class="sc-chip bad" style="font-size: 0.98rem">Link between regions: broken</span>
<span class="sc-chip gold" style="font-size: 0.98rem">Region B: $50 (healthy &amp; reachable)</span>
</div>

<!--
<div dir="rtl">

بیاید دقیق ببینیم انتخاب CAP از کجا شروع می‌شه. فروشگاه آنلاین ما توی دو منطقه فعال‌ه: Region A و Region B. در حالت اولیه، هر دو منطقه سالم هستن و هر دو قیمت یک محصول رو ۵۰ دلار ذخیره کردن.

حالا یک ادمین میاد و قیمت محصول رو توی Region A از ۵۰ دلار به ۶۰ دلار تغییر می‌ده. سیستم این تغییر رو ثبت می‌کنه و به ادمین تایید می‌ده که قیمت جدید ذخیره شد.

اما قبل از اینکه این تغییر از طریق replication به Region B برسه، لینک ارتباطی بین Region A و Region B قطع می‌شه.

اینجا دقیقاً همون لحظه‌ی حساسه: هیچ‌کدوم از دو سرور خراب نشده‌ن. Region A سالمه و قیمت ۶۰ دلار رو داره؛ Region B هم سالمه، مشتری‌های نزدیکش به راحتی بهش وصل می‌شن، ولی هنوز قیمت ۵۰ دلار رو توی دیتای خودش داره. به محض اینکه یک مشتری از Region B قیمت رو بپرسه، سیستم مجبور به انتخاب می‌شه.

</div>
-->

---
layout: default
class: sc
section: The Scenario
---

<div class="sc-kicker">The Dilemma</div>

# Two Choices at Region B

<div class="sc-lead">A customer asks <b>Region B</b> for the price while it cannot reach <b>Region A</b>.</div>

<svg viewBox="0 0 920 148" class="sc-svg mt-1">
<rect x="20" y="16" width="210" height="114" rx="16" fill="rgba(16,27,43,0.92)" stroke="#5eead4" stroke-width="2" />
<text x="125" y="42" text-anchor="middle" fill="#99f6e4" style="font-size: 12.5px" font-weight="800" letter-spacing="1.2">REGION A</text>
<text x="125" y="76" text-anchor="middle" fill="#eaf0f8" style="font-size: 24px" font-weight="800" class="sc-mono">$60</text>
<text x="125" y="106" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="600">Latest confirmed price</text>

<line x1="236" y1="73" x2="366" y2="73" stroke="#f87171" stroke-width="3" stroke-dasharray="7 6" />
<circle cx="301" cy="73" r="18" fill="#1a1118" stroke="#f87171" stroke-width="2.5" />
<path d="M294 66 L308 80 M308 66 L294 80" stroke="#f87171" stroke-width="2.8" stroke-linecap="round" />
<text x="301" y="110" text-anchor="middle" fill="#fca5a5" style="font-size: 11.5px" font-weight="700">Cannot check Region A</text>

<rect x="372" y="16" width="224" height="114" rx="16" fill="rgba(16,27,43,0.92)" stroke="#7dd3fc" stroke-width="2.2" />
<text x="484" y="42" text-anchor="middle" fill="#bae6fd" style="font-size: 12.5px" font-weight="800" letter-spacing="1.2">REGION B</text>
<text x="484" y="76" text-anchor="middle" fill="#f4c14a" style="font-size: 24px" font-weight="800" class="sc-mono">$50</text>
<text x="484" y="106" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="600">Only local copy known</text>

<ScArrow :x1="782" :y1="73" :x2="602" :y2="73" color="#7dd3fc" :width="2.6" flow label="GET /price" :ly="-12" :labelSize="13" />
<ScGlyph kind="user" :x="834" :y="73" :scale="0.86" label="Customer" :labelSize="14" />
</svg>

<div class="sc-grid-2 mt-3">
<div v-click="1" class="sc-card" style="border-color: rgba(244,193,74,0.55); background: rgba(244,193,74,0.08)">
<div class="flex items-center justify-between">
<span class="sc-chip gold" style="font-size: 0.85rem; padding: 0.18rem 0.7rem">Option 1 · Return $50</span>
<span class="sc-mono text-sm gold font-bold">200 OK (stale)</span>
</div>
<div class="sc-card-title mt-3">Serve the local value now</div>
<div class="sc-card-sub">The request succeeds immediately, but the customer receives <b>stale data</b> ($50 instead of $60).</div>
</div>

<div v-click="2" class="sc-card bad">
<div class="flex items-center justify-between">
<span class="sc-chip bad" style="font-size: 0.85rem; padding: 0.18rem 0.7rem">Option 2 · Refuse or wait</span>
<span class="sc-mono text-sm" style="color: #fecaca; font-weight: 700">503 / Wait</span>
</div>
<div class="sc-card-title mt-3">Do not return an unverified price</div>
<div class="sc-card-sub">No stale answer is returned, but the request <b>does not complete successfully now</b>.</div>
</div>
</div>

<div v-click="3" class="sc-card mt-3" style="padding: 0.65rem 1.1rem; border-color: rgba(94,234,212,0.4); background: rgba(94,234,212,0.06)">
<div class="text-sm font-semibold" style="color: var(--sc-ink)">
<span class="teal font-bold">Why there is no third option:</span> Region B cannot discover an update it never received while communication remains broken.
</div>
</div>

<!--
<div dir="rtl">

حالا مشتری به Region B درخواست می‌ده و قیمت محصول رو می‌خواد. Region B نمی‌تونه با Region A تماس بگیره و ببینه آیا قیمت تغییر کرده یا نه. در نتیجه، فقط دو راه جلوی پاش هست.

راه اول اینه که همون ۵۰ دلار محلی خودش رو برگردونه. توی این حالت درخواست با موفقیت جواب می‌گیره، ولی جواب کهنه یا stale هست؛ چون قیمت واقعی الان ۶۰ دلاره.

راه دوم اینه که درخواست رو رد کنه، مثلاً با خطای 503، یا منتظر بمونه تا ارتباط دوباره برقرار بشه. توی این حالت مشتری هیچ جواب اشتباه و کهنه‌ای نمی‌گیره، اما درخواستش الان با موفقیت انجام نمی‌شه.

چرا راه سومی وجود نداره؟ چون تا وقتی ارتباط بین دو منطقه قطع باشه، Region B به هیچ وجه نمی‌تونه از تغییری که هرگز بهش نرسیده باخبر بشه. این دقیقاً همون trade-off بین Consistency و Availability در زمان یک Partition هست.

</div>
-->

---
layout: default
class: sc
section: Core Definitions
---

<div class="sc-kicker">C in CAP</div>

# Consistency in CAP

<div class="sc-lead">Replicated data behaves like a <b>single up-to-date copy</b>.</div>

<svg viewBox="0 0 920 205" class="sc-svg mt-1">
<!-- Write flow -->
<ScGlyph kind="user" :x="56" :y="88" :scale="0.82" label="Client" sub="Write $60" :labelSize="13.5" />
<ScArrow :x1="92" :y1="74" :x2="256" :y2="74" color="#5eead4" :width="2.6" flow label="1. SET $60" :ly="-12" :labelSize="12.5" />

<rect x="262" y="24" width="184" height="128" rx="16" fill="rgba(16,27,43,0.92)" stroke="#5eead4" stroke-width="2" />
<text x="354" y="48" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800" letter-spacing="1.2">NODE A</text>
<ScGlyph kind="db" :x="354" :y="98" :scale="0.78" label="$60" :labelSize="14" />

<!-- Replication before OK -->
<g v-click="1">
<ScArrow :x1="452" :y1="74" :x2="636" :y2="74" color="#f4c14a" :width="2.6" flow label="2. Replicate $60" :ly="-12" :labelSize="12.5" />
<rect x="642" y="24" width="184" height="128" rx="16" fill="rgba(16,27,43,0.92)" stroke="#7dd3fc" stroke-width="2" />
<text x="734" y="48" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800" letter-spacing="1.2">NODE B</text>
<ScGlyph kind="db" :x="734" :y="98" :scale="0.78" label="$60" :labelSize="14" />
<ScArrow :x1="636" :y1="106" :x2="452" :y2="106" color="#34d399" :width="2.4" label="3. Ack" :ly="18" :labelSize="12.5" />
</g>

<!-- Client receives OK -->
<g v-click="2">
<ScArrow :x1="256" :y1="106" :x2="92" :y2="106" color="#34d399" :width="2.6" label="4. OK" :ly="18" :labelSize="13" />
<rect x="242" y="168" width="600" height="30" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.5" />
<text x="542" y="187" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="700">Once this update succeeds, any read that starts afterward returns $60 (or newer)</text>
</g>
</svg>

<div v-click="3" class="sc-card mt-3" style="padding: 0.8rem 1.15rem">
<div class="text-xs uppercase tracking-widest gold font-bold">Important Detail</div>
<div class="mt-1 text-base leading-snug" style="color: var(--sc-ink)">
Replicas do <b>not</b> have to update at the exact same instant. A lagging replica can <b>coordinate</b> first or <b>decline</b> to serve a read until it can return a consistent result.
</div>
</div>

<!--
<div dir="rtl">

حالا بیاید هر کدوم از سه حرف CAP رو دقیق تعریف کنیم، شروع با C یعنی Consistency.

Consistency توی CAP Theorem به این معناست که داده‌ی تکرارشده جوری رفتار کنه که انگار فقط یک کپی به‌روز ازش وجود داره. به زبان دقیق‌تر: هر وقت یک عملیات نوشتن یا update با موفقیت انجام شد و تایید گرفت، هر عملیات خواندن یا read که بعد از اون شروع بشه، باید همون مقدار جدید یا یک مقدار جدیدتر رو برگردونه.

یک روش برای رسیدن به این رفتار اینه که قبل از اینکه به کلاینت بگیم «OK»، تغییر رو روی نود دوم هم replicate کنیم و تاییدش رو بگیریم. اما یک نکته‌ی خیلی مهم وجود داره: برای داشتن CAP Consistency لازم نیست همه‌ی Replicaها دقیقاً در یک لحظه‌ی زمانی آپدیت بشن. یک Replica که عقب مونده می‌تونه موقع خوندن با بقیه هماهنگ کنه، یا اصلاً تا وقتی مطمئن نشده جوابش به‌روزه، از پاسخ دادن به read خودداری کنه.

برگردیم به مثال فروشگاه: اگر بعد از تایید قیمت ۶۰ دلار توی Region A، کسی از Region B قیمت رو بخونه و ۵۰ دلار بگیره، دیگه رفتار شبیه یک کپی واحد و به‌روز نیست — پس CAP Consistency نقض شده.

</div>
-->

---
layout: default
class: sc
section: Core Definitions
---

<div class="sc-kicker">Do Not Confuse the Two</div>

# CAP Consistency vs ACID Consistency

<div class="sc-lead">Both use the word <b>Consistency</b>, but they describe completely different guarantees.</div>

<div class="sc-grid-2 mt-3">
<div v-click="1" class="sc-card" style="border-color: rgba(216,180,254,0.5); background: rgba(216,180,254,0.08)">
<div class="sc-chip" style="border-color: rgba(216,180,254,0.55); color: #e9d5ff; font-size: 0.85rem">ACID Consistency</div>
<div class="sc-card-title mt-3">Database rules and constraints remain valid</div>
<div class="sc-card-sub mt-2">Every transaction moves the database from one valid state to another according to schema rules and invariants.</div>
<div class="mt-4 p-3 rounded-xl" style="background: rgba(7,16,24,0.65); border: 1px solid rgba(216,180,254,0.3)">
<div class="text-xs uppercase tracking-widest font-bold" style="color: #e9d5ff">Store Example</div>
<div class="mt-1.5 flex items-center justify-between">
<span class="sc-mono text-base font-bold" style="color: var(--sc-ink)">price >= 0</span>
<span class="sc-chip bad" style="font-size: 0.78rem; padding: 0.12rem 0.6rem">price = -$10 rejected</span>
</div>
<div class="text-xs muted mt-1.5">A product price cannot be negative.</div>
</div>
</div>

<div v-click="2" class="sc-card" style="border-color: rgba(94,234,212,0.5); background: rgba(94,234,212,0.08)">
<div class="sc-chip teal" style="font-size: 0.85rem">CAP Consistency</div>
<div class="sc-card-title mt-3">Replicated data behaves like one up-to-date copy</div>
<div class="sc-card-sub mt-2">Reads across replicas observe the latest confirmed write, not an older copy left behind on another node.</div>
<div class="mt-4 p-3 rounded-xl" style="background: rgba(7,16,24,0.65); border: 1px solid rgba(94,234,212,0.3)">
<div class="text-xs uppercase tracking-widest font-bold teal">Store Example</div>
<div class="mt-1.5 flex items-center justify-between">
<span class="sc-mono text-base font-bold" style="color: var(--sc-ink)">$50 → $60 (OK)</span>
<span class="sc-chip good" style="font-size: 0.78rem; padding: 0.12rem 0.6rem">next read sees $60</span>
</div>
<div class="text-xs muted mt-1.5">A read after a confirmed update sees the new price.</div>
</div>
</div>
</div>

<div v-click="3" class="sc-chips mt-4" style="justify-content: center">
<span class="sc-chip gold" style="font-size: 0.98rem">ACID = valid data rules</span>
<span class="muted" style="font-size: 1.2rem">≠</span>
<span class="sc-chip teal" style="font-size: 0.98rem">CAP = up-to-date replicated reads</span>
</div>

<!--
<div dir="rtl">

یک تله‌ی خیلی رایج توی مصاحبه‌ها و بحث‌های طراحی سیستم اینه که دو معنای مختلف کلمه‌ی Consistency رو با هم قاطی می‌کنیم: Consistency توی ACID و Consistency توی CAP.

توی ACID، منظور از Consistency اینه که قوانین و محدودیت‌های دیتابیس همیشه معتبر بمونن. مثلاً توی فروشگاه آنلاین ما، یک قانون می‌گه قیمت محصول نمی‌تونه منفی باشه. اگر کسی بخواد قیمت رو منفی ۱۰ دلار ثبت کنه، دیتابیس جلوش رو می‌گیره.

اما توی CAP، بحث اصلاً سر قوانین داخلی دیتابیس نیست؛ بحث سر اینه که نسخه‌های تکرارشده‌ی داده شبیه یک کپی واحد و به‌روز رفتار کنن. یعنی اگر تغییر قیمت از ۵۰ به ۶۰ دلار تایید شده، خوندن بعدی هم باید ۶۰ دلار رو ببینه، نه ۵۰ دلار قبلی رو.

پس یادتون باشه: این دو تا با وجود اسم مشترک، دو مفهوم کاملاً جدا هستن.

</div>
-->

---
layout: default
class: sc
section: Core Definitions
---

<div class="sc-kicker">A in CAP</div>

# Availability in CAP

<div class="sc-lead">Every request sent to a <b>healthy node</b> eventually gets a <b>valid response</b> — even if replicas cannot coordinate.</div>

<svg viewBox="0 0 920 198" class="sc-svg mt-1">
<!-- Left: Stale response = Available -->
<g v-click="1">
<rect x="14" y="14" width="428" height="170" rx="16" fill="rgba(52,211,153,0.08)" stroke="#34d399" stroke-width="2" />
<rect x="30" y="28" width="176" height="24" rx="12" fill="rgba(52,211,153,0.18)" stroke="#34d399" stroke-width="1.4" />
<text x="118" y="44" text-anchor="middle" fill="#a7f3d0" style="font-size: 11.5px" font-weight="800" letter-spacing="1">CAP AVAILABLE</text>
<ScGlyph kind="user" :x="72" :y="112" :scale="0.78" label="Client" :labelSize="13" />
<ScGlyph kind="db" :x="356" :y="112" :scale="0.78" label="Region B" sub="healthy" :labelSize="13" />
<ScArrow :x1="106" :y1="96" :x2="318" :y2="96" color="#7dd3fc" :width="2.2" label="GET /price" :ly="-10" :labelSize="12" />
<ScArrow :x1="318" :y1="126" :x2="106" :y2="126" color="#f4c14a" :width="2.4" flow label="200 OK · $50 (stale)" :ly="18" :labelSize="12.5" />
</g>

<!-- Right: Error 503 = Not available -->
<g v-click="2">
<rect x="478" y="14" width="428" height="170" rx="16" fill="rgba(248,113,113,0.08)" stroke="#f87171" stroke-width="2" />
<rect x="494" y="28" width="214" height="24" rx="12" fill="rgba(248,113,113,0.18)" stroke="#f87171" stroke-width="1.4" />
<text x="601" y="44" text-anchor="middle" fill="#fecaca" style="font-size: 11.5px" font-weight="800" letter-spacing="1">NOT AVAILABLE (FOR REQUEST)</text>
<ScGlyph kind="user" :x="536" :y="112" :scale="0.78" label="Client" :labelSize="13" />
<ScGlyph kind="db" :x="820" :y="112" :scale="0.78" label="Region B" sub="healthy" :labelSize="13" />
<ScArrow :x1="570" :y1="96" :x2="782" :y2="96" color="#7dd3fc" :width="2.2" label="GET /price" :ly="-10" :labelSize="12" />
<ScArrow :x1="782" :y1="126" :x2="570" :y2="126" color="#f87171" :width="2.4" dashed label="503 Service Unavailable" :ly="18" :labelSize="12.5" />
</g>
</svg>

<div class="sc-grid-2 mt-3">
<div v-click="3" class="sc-card" style="padding: 0.75rem 1rem">
<div class="text-xs uppercase tracking-widest gold font-bold">Not About Speed</div>
<div class="mt-1 text-sm leading-snug" style="color: var(--sc-ink)">
The response does <b>not</b> need to be fast to satisfy CAP Availability — it just has to be a valid, non-error response eventually.
</div>
</div>
<div v-click="4" class="sc-card" style="padding: 0.75rem 1rem">
<div class="text-xs uppercase tracking-widest teal font-bold">Not Monthly Uptime (99.99%)</div>
<div class="mt-1 text-sm leading-snug" style="color: var(--sc-ink)">
CAP Availability is about <b>individual requests during a partition</b>, not a monthly uptime percentage like 99.99%.
</div>
</div>
</div>

<!--
<div dir="rtl">

حالا بریم سراغ A یعنی Availability. اینجا هم تعریف CAP از استفاده‌ی روزمره‌ی این کلمه دقیق‌تر و محدودتره.

توی CAP Theorem، Availability یعنی هر درخواستی که به یک نود سالم فرستاده می‌شه، در نهایت یک پاسخ معتبر بگیره، حتی وقتی Replicaها نمی‌تونن با هم هماهنگ کنن.

به همین خاطر توی مثال فروشگاه، اگر Region B توی زمان قطعی ارتباط همون قیمت ۵۰ دلار کهنه رو برگردونه، این پاسخ از نظر CAP، Available حساب می‌شه؛ چون یک پاسخ معتبره، هرچند قدیمیه. اما اگر Region B به جای اون خطای 503 برگردونه و بگه الان نمی‌تونم جواب بدم، برای اون درخواست Availability نقض شده.

دو تا نکته‌ی مهم دیگه هم هست: اول اینکه توی این تعریف شرطی روی سرعت وجود نداره؛ لازم نیست جواب خیلی سریع باشه تا CAP Availability برقرار بشه. دوم اینکه CAP Availability رو با درصد uptime ماهانه مثل ۹۹.۹۹ درصد قاطی نکنید. اینجا بحث روی تک‌تک درخواست‌ها در زمان یک Partition هست، نه آمار آپتایم ماهانه.

</div>
-->

---
layout: default
class: sc
section: Core Definitions
---

<div class="sc-kicker">P in CAP</div>

# Partition Tolerance

<div class="sc-lead">Groups of nodes <b>cannot communicate</b> even though the nodes themselves are running.</div>

<svg viewBox="0 0 920 185" class="sc-svg mt-1">
<rect x="26" y="14" width="268" height="156" rx="18" fill="rgba(16,27,43,0.92)" stroke="#5eead4" stroke-width="2" />
<text x="160" y="38" text-anchor="middle" fill="#99f6e4" style="font-size: 12.5px" font-weight="800" letter-spacing="1.2">REGION A · RUNNING</text>
<ScGlyph kind="app" :x="102" :y="102" :scale="0.78" label="App A" :labelSize="12.5" />
<ScGlyph kind="db" :x="218" :y="102" :scale="0.78" label="Replica A" :labelSize="12.5" />

<!-- Broken link in center -->
<line x1="302" y1="92" x2="618" y2="92" stroke="#f87171" stroke-width="3.2" stroke-dasharray="8 7" />
<rect x="372" y="20" width="176" height="26" rx="13" fill="rgba(248,113,113,0.2)" stroke="#f87171" stroke-width="1.6" />
<text x="460" y="37" text-anchor="middle" fill="#fecaca" style="font-size: 11.5px" font-weight="800" letter-spacing="1.2">NETWORK PARTITION</text>
<circle cx="460" cy="92" r="22" fill="#1a1118" stroke="#f87171" stroke-width="2.6" />
<path d="M451 83 L469 101 M469 83 L451 101" stroke="#f87171" stroke-width="3.2" stroke-linecap="round" />
<text x="460" y="138" text-anchor="middle" fill="#fca5a5" style="font-size: 12.5px" font-weight="700">Messages dropped or delayed</text>

<rect x="626" y="14" width="268" height="156" rx="18" fill="rgba(16,27,43,0.92)" stroke="#7dd3fc" stroke-width="2" />
<text x="760" y="38" text-anchor="middle" fill="#bae6fd" style="font-size: 12.5px" font-weight="800" letter-spacing="1.2">REGION B · RUNNING</text>
<ScGlyph kind="db" :x="702" :y="102" :scale="0.78" label="Replica B" :labelSize="12.5" />
<ScGlyph kind="app" :x="818" :y="102" :scale="0.78" label="App B" :labelSize="12.5" />
</svg>

<div v-click="1" class="sc-chips mt-3" style="justify-content: center">
<span class="sc-chip bad" style="font-size: 0.9rem">Broken link</span>
<span class="sc-chip bad" style="font-size: 0.9rem">Routing issue</span>
<span class="sc-chip bad" style="font-size: 0.9rem">Firewall misconfiguration</span>
<span class="sc-chip bad" style="font-size: 0.9rem">Overloaded network device</span>
</div>

<div v-click="2" class="sc-card mt-3" style="padding: 0.8rem 1.15rem; border-color: rgba(244,193,74,0.5); background: rgba(244,193,74,0.08)">
<div class="text-xs uppercase tracking-widest gold font-bold">What Partition Tolerance Actually Means</div>
<div class="mt-1 text-base leading-snug" style="color: var(--sc-ink)">
It means the system has <b>defined behavior</b> when nodes cannot communicate — it does <b>not</b> guarantee that every request succeeds.
</div>
</div>

<!--
<div dir="rtl">

حالا برسیم به P یعنی Partition Tolerance. اول از همه، خود network partition یعنی چی؟ یعنی گروه‌هایی از نودها نمی‌تونن با هم ارتباط برقرار کنن، با وجود اینکه خود نودها کاملاً سالم هستن و دارن کار می‌کنن.

این وضعیت فقط به خاطر قطع شدن فیزیکی کابل پیش نمیاد. دلیلش می‌تونه یک لینک قطع‌شده باشه، یک مشکل routing، یک اشتباه توی تنظیمات firewall، یا یک تجهیز شبکه‌ی زیر فشار که پیام‌ها رو drop می‌کنه یا با تاخیر زیاد می‌فرسته.

یک نکته‌ی کلیدی رو اینجا دقت کنید: Partition Tolerance به این معنا نیست که در زمان قطعی شبکه همه‌ی درخواست‌ها حتماً با موفقیت انجام می‌شن. معنیش اینه که سیستم برای شرایطی که نودها نمی‌تونن با هم حرف بزنن، یک رفتار مشخص و تعریف‌شده داره.

</div>
-->

---
layout: default
class: sc
section: The Trade-off
---

<div class="sc-kicker">Clearing Up the Myth</div>

# Why "Pick Two" Is Too Simple

<div class="sc-lead">The trade-off appears <b>when communication breaks</b> — not as a permanent choice of two letters.</div>

<div class="sc-grid-2 mt-2">
<div v-click="1" class="sc-card good">
<div class="flex items-center justify-between">
<span class="sc-chip good" style="font-size: 0.82rem; padding: 0.16rem 0.65rem">Healthy Network</span>
<span class="sc-mono text-sm font-bold" style="color: #a7f3d0">C + A</span>
</div>
<div class="sc-card-title mt-3">Often both Consistency and Availability</div>
<div class="sc-card-sub">When nodes can communicate normally, a replicated system can coordinate updates and still serve valid, up-to-date responses.</div>
</div>

<div v-click="2" class="sc-card bad">
<div class="flex items-center justify-between">
<span class="sc-chip bad" style="font-size: 0.82rem; padding: 0.16rem 0.65rem">During a Partition</span>
<span class="sc-mono text-sm font-bold" style="color: #fecaca">CP or AP</span>
</div>
<div class="sc-card-title mt-3">Affected operations must choose</div>
<div class="sc-card-sub">While nodes cannot reach each other, affected operations cannot guarantee both strong consistency and successful responses at healthy nodes.</div>
</div>
</div>

<div v-click="3" class="sc-grid-3 mt-3">
<div class="sc-card" style="padding: 0.75rem 1rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-mono text-lg font-extrabold teal">CP</div>
<div class="text-sm font-semibold mt-1" style="color: var(--sc-ink)">Keep Consistency</div>
<div class="text-xs muted mt-1">Reject or wait when freshness cannot be verified.</div>
</div>
<div class="sc-card" style="padding: 0.75rem 1rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-mono text-lg font-extrabold gold">AP</div>
<div class="text-sm font-semibold mt-1" style="color: var(--sc-ink)">Keep Availability</div>
<div class="text-xs muted mt-1">Serve local data and reconcile after the link returns.</div>
</div>
<div class="sc-card" style="padding: 0.75rem 1rem; border-color: rgba(147,166,189,0.35); opacity: 0.85">
<div class="sc-mono text-lg font-extrabold muted">CA</div>
<div class="text-sm font-semibold mt-1" style="color: var(--sc-ink)">No partitions in picture</div>
<div class="text-xs muted mt-1">Meaningful only when network partitions are not part of the model.</div>
</div>
</div>

<!--
<div dir="rtl">

حالا می‌تونیم بفهمیم چرا جمله‌ی معروف «از بین C و A و P فقط دوتا رو انتخاب کن» زیادی ساده‌سازی‌شده و گمراه‌کننده‌ست.

وقتی شبکه سالمه و نودها می‌تونن با هم ارتباط برقرار کنن، خیلی از سیستم‌ها می‌تونن هم Consistency رو فراهم کنن و هم Availability رو. پس اینطور نیست که همیشه یکی از این دوتا رو از دست بدیم.

trade-off واقعی دقیقاً وقتی ظاهر می‌شه که یک network partition اتفاق بیفته. و چون یک سیستم توزیع‌شده نمی‌تونه جلوی رخ دادن Partition رو توی شبکه بگیره، مجبوره از قبل تصمیم بگیره عملیات‌های درگیر در زمان قطعی ارتباط چه رفتاری داشته باشن: یا CP باشن و به خاطر حفظ Consistency صبر کنن یا درخواست رو رد کنن، یا AP باشن و به خاطر حفظ Availability جواب محلی بدن و بعداً همگام‌سازی کنن.

برچسب CA هم فقط وقتی معنا داره که اصلاً Partition توی تصویر نباشه، نه به عنوان یک راه فرار توی سیستم‌های توزیع‌شده.

</div>
-->

---
layout: default
class: sc
section: Operation-Level Choices
---

<div class="sc-kicker">Per Operation, Not Per Database</div>

# The Choice Depends on the Operation

<div class="sc-lead">Different parts of the same online store can make different <b>CAP</b> choices.</div>

<div class="sc-card mt-2" style="padding: 0.45rem 0.9rem">
<table class="sc-table">
<thead>
<tr>
<th style="width: 34%">Store Operation</th>
<th style="width: 44%">Behavior During a Partition</th>
<th style="width: 22%">Leaning</th>
</tr>
</thead>
<tbody>
<tr v-click="1">
<td style="color: var(--sc-ink)">Read product description</td>
<td>Keep serving local data</td>
<td><span class="sc-chip gold" style="font-size: 0.82rem; padding: 0.14rem 0.65rem">AP · Stale OK</span></td>
</tr>
<tr v-click="2">
<td style="color: var(--sc-ink)">Browse catalog</td>
<td>Keep serving local data</td>
<td><span class="sc-chip gold" style="font-size: 0.82rem; padding: 0.14rem 0.65rem">AP · Stale OK</span></td>
</tr>
<tr v-click="3">
<td style="color: var(--sc-ink)">Add item to cart</td>
<td>Keep serving locally and merge later</td>
<td><span class="sc-chip gold" style="font-size: 0.82rem; padding: 0.14rem 0.65rem">AP · Merge later</span></td>
</tr>
<tr v-click="4">
<td style="color: var(--sc-ink)">Reserve last unit</td>
<td>Stop until coordination is possible</td>
<td><span class="sc-chip teal" style="font-size: 0.82rem; padding: 0.14rem 0.65rem">CP · Coordinate</span></td>
</tr>
<tr v-click="5">
<td style="color: var(--sc-ink)">Check if API key is valid</td>
<td>Stop until latest state is known</td>
<td><span class="sc-chip teal" style="font-size: 0.82rem; padding: 0.14rem 0.65rem">CP · Latest state</span></td>
</tr>
</tbody>
</table>
</div>

<div v-click="6" class="sc-chips mt-3" style="justify-content: center">
<span class="sc-chip teal" style="font-size: 0.96rem">CP and AP labels are most useful per operation — not for a whole database.</span>
</div>

<!--
<div dir="rtl">

یک نکته‌ی فوق‌العاده کاربردی اینه که برچسب‌های CP و AP رو معمولاً نباید به کل یک محصول یا کل یک دیتابیس چسبوند؛ این برچسب‌ها وقتی بیشترین فایده رو دارن که روی تک‌تک عملیات‌ها اعمال بشن.

همین فروشگاه آنلاین رو ببینید: برای خوندن توضیحات محصول یا گشتن توی کاتالوگ، اگر دیتا کمی قدیمی باشه مشکل بزرگی پیش نمیاد؛ پس می‌تونیم از دیتای محلی سرویس بدیم. برای اضافه کردن کالا به سبد خرید هم می‌شه تغییر رو محلی قبول کرد و بعد از برگشت ارتباط، سبدها رو با هم ترکیب کرد.

اما برای رزرو کردن آخرین عدد موجود از یک کالا، یا چک کردن اینکه یک API key الان معتبره یا نه، دیتای قدیمی می‌تونه خطرناک باشه. پس این عملیات‌ها بهتره تا وقتی هماهنگی ممکن نشده یا آخرین وضعیت مشخص نیست متوقف بشن.

به همین دلیل توی یک محصول واحد، بخش‌های مختلف می‌تونن انتخاب‌های CAP متفاوتی داشته باشن.

</div>
-->

---
layout: default
class: sc
section: CP vs AP
---

<div class="sc-kicker">CP During a Partition</div>

# CP: Preserve Consistency

<div class="sc-lead">Reject or wait rather than return stale data or confirm conflicting updates.</div>

<svg viewBox="0 0 920 206" class="sc-svg mt-1">
<!-- Region A: Leader / Authority -->
<rect x="20" y="14" width="336" height="176" rx="18" fill="rgba(16,27,43,0.92)" stroke="#5eead4" stroke-width="2.2" />
<text x="188" y="38" text-anchor="middle" fill="#99f6e4" style="font-size: 12.5px" font-weight="800" letter-spacing="1.2">REGION A · LEADER / AUTHORITY</text>
<ScGlyph kind="user" :x="84" :y="108" :scale="0.78" label="Buyer 1" :labelSize="13" />
<ScGlyph kind="db" :x="278" :y="108" :scale="0.82" label="Stock: 1 → 0" :labelSize="13.5" />
<ScArrow :x1="118" :y1="94" :x2="242" :y2="94" color="#5eead4" :width="2.3" flow label="Reserve last unit" :ly="-10" :labelSize="11.5" />
<ScArrow :x1="242" :y1="122" :x2="118" :y2="122" color="#34d399" :width="2.3" label="Confirmed" :ly="17" :labelSize="12" />

<!-- Broken link -->
<line x1="364" y1="102" x2="556" y2="102" stroke="#f87171" stroke-width="3" stroke-dasharray="7 6" />
<circle cx="460" cy="102" r="20" fill="#1a1118" stroke="#f87171" stroke-width="2.5" />
<path d="M452 94 L468 110 M468 94 L452 110" stroke="#f87171" stroke-width="3" stroke-linecap="round" />
<text x="460" y="64" text-anchor="middle" fill="#fecaca" style="font-size: 11.5px" font-weight="800" letter-spacing="1">PARTITION</text>
<text x="460" y="142" text-anchor="middle" fill="#fca5a5" style="font-size: 11.5px" font-weight="700">Cannot reach authority</text>

<!-- Region B: Rejects or waits -->
<g v-click="1">
<rect x="564" y="14" width="336" height="176" rx="18" fill="rgba(16,27,43,0.92)" stroke="#7dd3fc" stroke-width="2" />
<text x="732" y="38" text-anchor="middle" fill="#bae6fd" style="font-size: 12.5px" font-weight="800" letter-spacing="1.2">REGION B · ISOLATED REPLICA</text>
<ScGlyph kind="db" :x="642" :y="108" :scale="0.82" label="Local copy: 1" :labelSize="13" />
<ScGlyph kind="user" :x="836" :y="108" :scale="0.78" label="Buyer 2" :labelSize="13" />
<ScArrow :x1="802" :y1="94" :x2="678" :y2="94" color="#7dd3fc" :width="2.3" label="Reserve last unit" :ly="-10" :labelSize="11.5" />
<ScArrow :x1="678" :y1="122" :x2="802" :y2="122" color="#f87171" :width="2.4" dashed label="Reject / Wait" :ly="17" :labelSize="12.5" />
</g>
</svg>

<div class="sc-grid-2 mt-3">
<div v-click="2" class="sc-card good" style="padding: 0.75rem 1rem">
<div class="text-xs uppercase tracking-widest font-bold" style="color: #a7f3d0">Benefit</div>
<div class="mt-1 text-sm leading-snug" style="color: var(--sc-ink)">
Coordinated updates through a <b>Leader</b> or agreeing replica group prevent <b>double-selling</b> the last item in stock.
</div>
</div>
<div v-click="3" class="sc-card bad" style="padding: 0.75rem 1rem">
<div class="text-xs uppercase tracking-widest font-bold" style="color: #fecaca">Cost</div>
<div class="mt-1 text-sm leading-snug" style="color: var(--sc-ink)">
Some customers cannot complete checkout during a partition — and <b>reads</b> may also be refused if a replica cannot prove freshness.
</div>
</div>
</div>

<!--
<div dir="rtl">

بیاید رفتار CP رو با مثال آخرین عدد موجود در انبار بررسی کنیم.

فرض کنید از یک کالا فقط یک عدد باقی مونده. اگر دو منطقه به صورت مستقل هر کدوم عدد ۱ رو ببینن و بدون هماهنگی فروش رو تایید کنن، هر دو خریدار تاییدیه می‌گیرن و یک کالا دوبار فروخته می‌شه.

یک طراحی CP برای جلوگیری از این اتفاق، تغییر رو فقط از طریق یک Leader یا یک گروه Replica هم‌نظر انجام می‌ده. توی زمان Partition، منطقه‌ای که به این مرجع دسترسی نداره، درخواست خرید رو رد می‌کنه یا نگه می‌داره. حتی درخواست‌های read هم ممکنه رد بشن اگر Replica نتونه ثابت کنه داده‌ش به‌روزه.

پس هزینه‌ی CP کاملاً مشخصه: در زمان قطعی ارتباط، بعضی مشتری‌ها نمی‌تونن خریدشون رو تکمیل کنن. اما در عوض، از فروش تکراری آخرین کالا جلوگیری می‌شه.

</div>
-->

---
layout: default
class: sc
section: CP vs AP
---

<div class="sc-kicker">AP During a Partition</div>

# AP: Preserve Availability

<div class="sc-lead">Accept local updates while disconnected, then <b>reconcile</b> when the link returns.</div>

<svg viewBox="0 0 920 212" class="sc-svg mt-1">
<!-- Phase 1: Disconnected local writes -->
<rect x="16" y="10" width="268" height="128" rx="16" fill="rgba(16,27,43,0.92)" stroke="#5eead4" stroke-width="2" />
<text x="150" y="33" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800" letter-spacing="1.2">REGION A · PHONE</text>
<ScGlyph kind="user" :x="74" :y="86" :scale="0.72" label="Add book" :labelSize="12.5" />
<ScArrow :x1="104" :y1="86" :x2="170" :y2="86" color="#f4c14a" :width="2.4" flow />
<rect x="174" y="56" width="96" height="58" rx="11" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="222" y="79" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">CART A</text>
<text x="222" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size: 13.5px" font-weight="800">[book]</text>

<!-- Broken link -->
<line x1="292" y1="74" x2="628" y2="74" stroke="#f87171" stroke-width="3" stroke-dasharray="7 6" />
<circle cx="460" cy="74" r="18" fill="#1a1118" stroke="#f87171" stroke-width="2.4" />
<path d="M453 67 L467 81 M467 67 L453 81" stroke="#f87171" stroke-width="2.8" stroke-linecap="round" />
<text x="460" y="42" text-anchor="middle" fill="#fecaca" style="font-size: 11.5px" font-weight="800" letter-spacing="1">DISCONNECTED · BOTH SUCCEED</text>

<rect x="636" y="10" width="268" height="128" rx="16" fill="rgba(16,27,43,0.92)" stroke="#7dd3fc" stroke-width="2" />
<text x="770" y="33" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800" letter-spacing="1.2">REGION B · LAPTOP</text>
<rect x="650" y="56" width="112" height="58" rx="11" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="706" y="79" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">CART B</text>
<text x="706" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size: 13.5px" font-weight="800">[notebook]</text>
<ScArrow :x1="826" :y1="86" :x2="766" :y2="86" color="#f4c14a" :width="2.4" flow />
<ScGlyph kind="user" :x="858" :y="86" :scale="0.72" label="Add notebook" :labelSize="12" />

<!-- Phase 2: Merge after link returns -->
<g v-click="1">
<ScArrow :points="[[222,138],[222,178],[318,178]]" color="#34d399" :width="2.4" />
<ScArrow :points="[[706,138],[706,178],[602,178]]" color="#34d399" :width="2.4" />
<rect x="322" y="150" width="276" height="54" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2.2" />
<text x="460" y="171" text-anchor="middle" fill="#a7f3d0" style="font-size: 11.5px" font-weight="800" letter-spacing="1">LINK RETURNS → MERGED CART</text>
<text x="460" y="193" text-anchor="middle" fill="#eaf0f8" style="font-size: 16px" font-weight="800" class="sc-mono">[book, notebook]</text>
</g>
</svg>

<div class="sc-grid-2 mt-2">
<div v-click="2" class="sc-card" style="padding: 0.7rem 1rem; border-color: rgba(244,193,74,0.45)">
<div class="text-xs uppercase tracking-widest gold font-bold">The Merge Rule Is Part of the Design</div>
<div class="mt-1 text-sm leading-snug" style="color: var(--sc-ink)">
Merging additions is straightforward, while <b>conflicting edits</b> need an application-owned rule.
</div>
</div>
<div v-click="3" class="sc-card" style="padding: 0.7rem 1rem">
<div class="text-xs uppercase tracking-widest teal font-bold">Accepted Trade-off</div>
<div class="mt-1 text-sm leading-snug" style="color: var(--sc-ink)">
AP accepts a temporary period of <b>drift</b> between replicas and reconciles after communication returns.
</div>
</div>
</div>

<!--
<div dir="rtl">

حالا برعکسش رو ببینیم: رفتار AP، با مثال سبد خرید.

فرض کنید یک کاربر هم‌زمان از گوشی خودش که به Region A وصله یک کتاب به سبد خرید اضافه می‌کنه، و از لپ‌تاپش که به Region B وصله یک دفترچه اضافه می‌کنه؛ درست وقتی که ارتباط بین دو منطقه قطع شده.

توی طراحی AP، هر دو منطقه تغییر محلی رو قبول می‌کنن و به کاربر جواب موفق می‌دن. در طول قطعی ارتباط، دو کپی سبد خرید با هم فرق دارن. اما به محض اینکه لینک برگرده، دو منطقه تغییرات رو با هم ترکیب یا merge می‌کنن تا هر دو شامل هم کتاب باشن و هم دفترچه.

اینجا یک نکته‌ی طراحی خیلی مهم هست: قانون merge بخشی از طراحی سیستمه. ترکیب کردن دو تا اضافه کردن ساده و سرراسته، اما اگر ویرایش‌های متعارض داشته باشیم، خود اپلیکیشن باید قانون حل تعارض رو مشخص کنه. بر خلاف رزرو آخرین کالای انبار، توی سبد خرید پذیرفتن این فاصله‌ی موقتی و همگام‌سازی بعدی کاملاً امن و منطقیه.

</div>
-->

---
layout: default
class: sc
section: What About CA?
---

<div class="sc-kicker">CA in CAP</div>

# CA: Consistency and Availability

<div class="sc-lead">Meaningful only when <b>network partitions are not part of the picture</b>.</div>

<div class="sc-grid-2 mt-3">
<div v-click="1" class="sc-card good">
<div class="sc-chip good" style="font-size: 0.82rem; padding: 0.16rem 0.65rem">Single-Node Database</div>
<div class="sc-card-title mt-3">No replicas to coordinate across a network</div>
<div class="sc-card-sub mt-1">A healthy single-node database can provide both Consistency and Availability because there is no cross-network replication to split.</div>
</div>

<div v-click="2" class="sc-card" style="border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.82rem; padding: 0.16rem 0.65rem">Replicated System (Healthy Link)</div>
<div class="sc-card-title mt-3">Both hold while communication works</div>
<div class="sc-card-sub mt-1">Replicated systems can also provide both Consistency and Availability during normal operation when nodes can talk to each other.</div>
</div>
</div>

<div v-click="3" class="sc-card bad mt-3" style="padding: 0.85rem 1.2rem">
<div class="flex items-center gap-3">
<span class="sc-chip bad" style="font-size: 0.85rem; padding: 0.18rem 0.75rem">When a Partition Happens</span>
<span class="text-base font-bold" style="color: var(--sc-ink)">Affected replicated operations still face the exact same C vs A choice.</span>
</div>
<div class="text-sm mt-2" style="color: #d5e0ee">
Calling a distributed design <b>"CA"</b> does not escape the partition trade-off — it simply leaves partition behavior unspecified.
</div>
</div>

<!--
<div dir="rtl">

خیلی‌ها می‌پرسن پس تکلیف CA چی می‌شه؟

یک دیتابیس تک‌نودی سالم می‌تونه هم Consistency داشته باشه و هم Availability، چون اصلاً Replica دیگه‌ای روی شبکه نداره که بخواد باهاش هماهنگ بشه و ارتباطشون قطع بشه. سیستم‌های replicated هم تا وقتی شبکه سالمه و نودها می‌تونن با هم ارتباط برقرار کنن، می‌تونن هر دو رو هم‌زمان ارائه بدن.

اما به محض اینکه توی یک سیستم توزیع‌شده و replicated یک Partition رخ بده، عملیات‌های درگیر دوباره جلوی همون دوراهی Consistency و Availability قرار می‌گیرن.

بنابراین CA یک راه فرار از trade-off زمان Partition نیست؛ برچسب CA برای یک طراحی توزیع‌شده که رفتار زمان قطعی شبکه رو مشخص نکرده، برچسب مفیدی نیست.

</div>
-->

---
layout: default
class: sc
section: Beyond Partitions
---

<div class="sc-kicker">Even When the Network Works</div>

# PACELC: The Healthy-Network Trade-off

<div class="sc-lead">If <b>P</b>artition → <b>A</b> vs <b>C</b>; <b>E</b>lse → often <b>L</b>atency vs <b>C</b>onsistency.</div>

<svg viewBox="0 0 920 154" class="sc-svg mt-1">
<ScGlyph kind="user" :x="62" :y="78" :scale="0.8" label="Customer" sub="in Region B" :labelSize="13" />

<!-- Fast local read -->
<g v-click="1">
<ScArrow :x1="98" :y1="54" :x2="292" :y2="46" color="#f4c14a" :width="2.5" flow label="Read nearby replica" :ly="-11" :labelSize="12.5" />
<rect x="298" y="14" width="256" height="58" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2" />
<text x="426" y="38" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Region B Replica</text>
<text x="426" y="59" text-anchor="middle" fill="#eaf0f8" style="font-size: 12.5px" font-weight="600">Faster (lower latency) · May be behind</text>
</g>

<!-- Slower leader read -->
<g v-click="2">
<ScArrow :x1="98" :y1="100" :x2="594" :y2="112" color="#5eead4" :width="2.5" flow label="Read from Leader in Region A (cross-region)" :ly="18" :labelSize="12.5" />
<rect x="600" y="78" width="298" height="58" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
<text x="749" y="102" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Region A Leader</text>
<text x="749" y="123" text-anchor="middle" fill="#eaf0f8" style="font-size: 12.5px" font-weight="600">Slower (extra round trip) · Up to date</text>
</g>
</svg>

<div v-click="3" class="sc-card mt-3" style="padding: 0.4rem 0.9rem">
<table class="sc-table">
<thead>
<tr>
<th style="width: 28%">Network State</th>
<th style="width: 34%">Trade-off</th>
<th style="width: 38%">What You Balance</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color: #fecaca">Partition (P)</td>
<td><b>Availability (A)</b> vs <b>Consistency (C)</b></td>
<td>Serve local responses vs reject/wait for freshness</td>
</tr>
<tr>
<td style="color: #a7f3d0">No Partition (E)</td>
<td><b>Latency (L)</b> vs <b>Consistency (C)</b></td>
<td>Fast nearby reads vs slower coordinated up-to-date reads</td>
</tr>
</tbody>
</table>
</div>

<!--
<div dir="rtl">

تا اینجا درباره‌ی زمانی حرف زدیم که شبکه قطع می‌شه. اما یک سؤال مهم دیگه هم هست: وقتی شبکه کاملاً سالمه، آیا هیچ trade-offی وجود نداره؟ اینجاست که PACELC وارد می‌شه.

PACELC می‌گه: اگر Partition یا P داشتیم، انتخاب بین Availability و Consistency هست؛ یعنی همون CAP. اما در غیر این صورت، یعنی Else یا E، وقتی شبکه سالمه، اغلب انتخاب بین Latency و Consistency هست.

توی همون فروشگاه دو منطقه‌ای خودمون، فرض کنید لینک بین Region A و Region B کاملاً سالمه. یک مشتری توی Region B می‌خواد قیمت رو بخونه. اگر از Replica نزدیک توی Region B بخونه، جواب خیلی سریع‌تر میاد ولی ممکنه هنوز کمی از آخرین تغییر عقب باشه. اما اگر برای اطمینان از به‌روز بودن بره سراغ Leader توی Region A، هماهنگی و رفت‌وبرگشت بین دو منطقه باعث تاخیر یا latency بیشتر می‌شه، ولی جواب حتماً به‌روزه.

پس حتی در حالت عادی شبکه هم، هماهنگی برای Consistency می‌تونه هزینه‌ی Latency داشته باشه.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Summary and Exercise</div>

# The Mental Model

<div class="sc-grid-2 mt-1" style="gap: 0.6rem">
<div v-click="1" class="sc-card" style="padding: 0.55rem 0.9rem"><span class="text-sm font-bold gold">CAP Theorem</span><span class="text-sm" style="color: var(--sc-ink)"> describes replicated data when nodes cannot communicate during a network partition.</span></div>
<div v-click="2" class="sc-card" style="padding: 0.55rem 0.9rem"><span class="text-sm font-bold teal">Consistency</span><span class="text-sm" style="color: var(--sc-ink)"> means an up-to-date replicated view (different from ACID rules).</span></div>
<div v-click="3" class="sc-card" style="padding: 0.55rem 0.9rem"><span class="text-sm font-bold" style="color: #a7f3d0">Availability</span><span class="text-sm" style="color: var(--sc-ink)"> means every request to a healthy node eventually gets a valid response.</span></div>
<div v-click="4" class="sc-card" style="padding: 0.55rem 0.9rem"><span class="text-sm font-bold" style="color: #fecaca">Partition Tolerance</span><span class="text-sm" style="color: var(--sc-ink)"> means defined behavior when nodes cannot communicate.</span></div>
<div v-click="5" class="sc-card" style="padding: 0.55rem 0.9rem"><span class="text-sm font-bold teal">CP</span><span class="text-sm" style="color: var(--sc-ink)"> rejects or waits rather than returning stale data or double-selling.</span></div>
<div v-click="6" class="sc-card" style="padding: 0.55rem 0.9rem"><span class="text-sm font-bold gold">AP</span><span class="text-sm" style="color: var(--sc-ink)"> serves local data and reconciles after communication returns.</span></div>
</div>

<div v-click="7" class="sc-card mt-2" style="padding: 0.55rem 0.9rem; border-color: rgba(216,180,254,0.45); background: rgba(216,180,254,0.07)">
<span class="text-sm font-bold" style="color: #e9d5ff">PACELC</span>
<span class="text-sm" style="color: var(--sc-ink)"> adds the healthy-network trade-off: when there is no partition, you often trade off <b>Latency vs Consistency</b>.</span>
</div>

<div v-click="8" class="sc-card mt-2" style="padding: 0.7rem 1.1rem; border-color: rgba(244,193,74,0.58); background: rgba(244,193,74,0.1)">
<div class="text-xs uppercase tracking-widest gold font-bold">Design Question</div>
<div class="mt-1 text-base leading-snug font-bold" style="color: var(--sc-ink)">
Choose two operations in an application you know. Decide which one can safely continue during a partition and which one should stop to avoid inconsistent data.
</div>
</div>

<!--
<div dir="rtl">

بیاید همه‌ی نکته‌های این جلسه رو سریع جمع‌بندی کنیم.

اول: CAP Theorem توضیح می‌ده وقتی توی یک سیستم با داده‌ی تکرارشده یک network partition اتفاق می‌افته و نودها نمی‌تونن با هم ارتباط بگیرن چه اتفاقی می‌افته.

دوم: Consistency توی CAP یعنی دید واحد و به‌روز از داده‌ی تکرارشده، که با قوانین دیتابیسی ACID فرق داره.

سوم: Availability یعنی هر درخواستی به یک نود سالم در نهایت یک پاسخ معتبر بگیره، حتی اگر قدیمی باشه.

چهارم: Partition Tolerance یعنی سیستم برای شرایط قطعی ارتباط رفتار مشخصی داشته باشه.

پنجم: CP برای جلوگیری از داده‌ی قدیمی یا فروش تکراری، صبر می‌کنه یا درخواست رو رد می‌کنه؛ و AP با داده‌ی محلی سرویس می‌ده و بعد از برگشت ارتباط داده‌ها رو همگام‌سازی و merge می‌کنه.

و ششم: PACELC یادمون می‌ندازه که حتی وقتی شبکه سالمه و Partition نداریم، اغلب بین Latency و Consistency انتخاب داریم.

یادتون باشه این انتخاب در سطح هر عملیات انجام می‌شه، نه الزاماً برای کل سیستم. به عنوان تمرین، دو تا عملیات از یک اپلیکیشنی که می‌شناسید انتخاب کنید و مشخص کنید کدومش می‌تونه در زمان Partition با خیال راحت ادامه بده و کدومش باید متوقف بشه تا داده‌ی ناسازگار تولید نشه.

ممنون که تا پایان جلسه‌ی نهم همراه بودید.

</div>
-->
