---
theme: default
title: Consistent Hashing
info: |
  Consistent Hashing — System Design Fundamentals, Session 08.
  A Persian-narrated educational video explaining how a key is routed to a server, why Modulo Hashing reshuffles keys when the server count changes, how a Hash Ring limits that movement, and how Virtual Nodes, replication, and routing alternatives fit in.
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
  ogTitle: Consistent Hashing
  ogDescription: Which server should handle this key?
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 47%">
<div class="sc-kicker">System Design Fundamentals · Session 08</div>
<h1 style="font-size: 3.5rem; line-height: 1.04">Consistent Hashing</h1>
<div class="mt-3 text-xl muted leading-snug">Which server should handle this key?</div>
<div class="mt-5 flex flex-col gap-2.5 text-sm">
<div class="flex items-center gap-2.5">
<span class="sc-chip teal" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">Stable routing</span>
<span style="color: #d5e0ee">Servers join or leave, most keys stay put</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip gold" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">Less churn</span>
<span style="color: #d5e0ee">Avoid unnecessary data reassignment</span>
</div>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 480 340" class="sc-svg">
<g class="sc-in" style="--d:.1s">
<rect x="165" y="12" width="150" height="54" rx="12" fill="rgba(21,35,56,0.92)" stroke="#eaf0f8" stroke-width="2" />
<text x="240" y="31" text-anchor="middle" fill="#93a6bd" style="font-size: 10.5px" font-weight="700" letter-spacing="1.2">PROFILE KEY</text>
<text x="240" y="55" text-anchor="middle" fill="#eaf0f8" style="font-size: 19px" font-weight="800" class="sc-mono">user:42</text>
</g>
<g class="sc-in" style="--d:.25s">
<ScArrow :x1="215" :y1="68" :x2="60" :y2="150" color="#3a4d68" :width="1.6" dashed />
<ScArrow :x1="228" :y1="68" :x2="150" :y2="150" color="#3a4d68" :width="1.6" dashed />
<ScArrow :x1="252" :y1="68" :x2="330" :y2="150" color="#3a4d68" :width="1.6" dashed />
<ScArrow :x1="265" :y1="68" :x2="420" :y2="150" color="#3a4d68" :width="1.6" dashed />
</g>
<g class="sc-in" style="--d:.35s">
<ScGlyph kind="cache" :x="60" :y="196" :scale="0.86" state="dim" label="S0" :labelSize="14" />
<ScGlyph kind="cache" :x="150" :y="196" :scale="0.86" state="dim" label="S1" :labelSize="14" />
<ScGlyph kind="cache" :x="240" :y="196" :scale="0.9" label="S2" :labelSize="15" />
<ScGlyph kind="cache" :x="330" :y="196" :scale="0.86" state="dim" label="S3" :labelSize="14" />
<ScGlyph kind="cache" :x="420" :y="196" :scale="0.86" state="dim" label="S4" :labelSize="14" />
<rect x="196" y="150" width="88" height="106" rx="16" fill="none" stroke="#f4c14a" stroke-width="2" stroke-dasharray="6 4" />
</g>
<g class="sc-in" style="--d:.5s">
<ScArrow :x1="240" :y1="68" :x2="240" :y2="148" color="#f4c14a" :width="2.8" flow />
<text x="252" y="112" fill="#fde68a" style="font-size: 12.5px" font-weight="700">same owner, every time</text>
</g>
<g class="sc-in" style="--d:.65s">
<rect x="170" y="272" width="140" height="26" rx="9" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.5" />
<text x="240" y="289.5" text-anchor="middle" fill="#99f6e4" style="font-size: 12.5px" font-weight="700">cached profile found</text>
<text x="240" y="324" text-anchor="middle" fill="#93a6bd" style="font-size: 12.5px" font-weight="600">Same key → same server while the server list is stable</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام و خوش اومدید به جلسه‌ی هشتم از مجموعه‌ی System Design Fundamentals. موضوع امروز Consistent Hashing هست.

بیاید با یک مثال ساده شروع کنیم. فرض کنید یک cache دارید که پروفایل کاربرها رو نگه می‌داره، و این cache روی پنج تا سرور پخش شده؛ یعنی S0 تا S4. حالا یک درخواست برای پروفایل کاربر با کلید user:42 میاد. سؤال اینه: این درخواست باید بره سراغ کدوم سرور؟

اگه درخواست‌ها رو تصادفی بین سرورها پخش کنیم، خیلی وقت‌ها به سروری می‌رسیم که پروفایل رو اصلاً ندارد، و این برخلاف هدف اصلی cache هست. پس ما می‌خوایم یک کلید مشخص، همیشه به همون سرور مشخص برسه.

و یک خواسته‌ی دیگه هم داریم: وقتی یک سرور به مجموعه اضافه می‌شه یا از مجموعه کنار می‌ره، مسیریابی تا جای ممکن پایدار بمونه، تا مجبور نشیم بی‌دلیل داده‌ها رو از یک سرور به سرور دیگه منتقل کنیم.

توی حدود ۱۲ تا ۱۵ دقیقه‌ی آینده می‌بینیم چرا ساده‌ترین راه‌حل این مشکل رو حل نمی‌کنه، و Consistent Hashing چطور جواب می‌ده.

</div>
-->

---
layout: default
class: sc
section: The Problem
---

<div class="sc-kicker">The Problem</div>

# The Key-to-Server Problem

<div class="sc-lead">A cache holds user profiles across five servers, <b>S0</b> through <b>S4</b>.</div>

<svg viewBox="0 0 920 236" class="sc-svg mt-1">
<!-- Request -->
<ScGlyph kind="user" :x="64" :y="112" :scale="0.9" label="Request" sub="for user:42" :labelSize="14" />
<!-- Key -->
<g v-click="1">
<ScArrow :x1="100" :y1="112" :x2="208" :y2="112" color="#5eead4" :width="2.4" flow />
<rect x="210" y="82" width="170" height="60" rx="14" fill="rgba(21,35,56,0.92)" stroke="#eaf0f8" stroke-width="2" />
<text x="295" y="103" text-anchor="middle" fill="#93a6bd" style="font-size: 11px" font-weight="700" letter-spacing="1.4">KEY</text>
<text x="295" y="128" text-anchor="middle" fill="#eaf0f8" style="font-size: 21px" font-weight="800" class="sc-mono">user:42</text>
</g>
<!-- Servers -->
<g opacity="0.55">
<rect x="600" y="6" width="300" height="38" rx="11" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.8" />
<text x="624" y="31" fill="#7dd3fc" style="font-size: 16px" font-weight="800" class="sc-mono">S0</text>
<text x="676" y="30" fill="#93a6bd" style="font-size: 13.5px">other profiles</text>
<rect x="600" y="52" width="300" height="38" rx="11" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.8" />
<text x="624" y="77" fill="#5eead4" style="font-size: 16px" font-weight="800" class="sc-mono">S1</text>
<text x="676" y="76" fill="#93a6bd" style="font-size: 13.5px">other profiles</text>
<rect x="600" y="144" width="300" height="38" rx="11" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.8" />
<text x="624" y="169" fill="#d8b4fe" style="font-size: 16px" font-weight="800" class="sc-mono">S3</text>
<text x="676" y="168" fill="#93a6bd" style="font-size: 13.5px">other profiles</text>
<rect x="600" y="190" width="300" height="38" rx="11" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.8" />
<text x="624" y="215" fill="#fb923c" style="font-size: 16px" font-weight="800" class="sc-mono">S4</text>
<text x="676" y="214" fill="#93a6bd" style="font-size: 13.5px">other profiles</text>
</g>
<g v-click="2">
<ScArrow :points="[[382,112],[560,112],[560,121],[596,121]]" color="#f4c14a" :width="2.8" flow />
<text x="468" y="100" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">must reach S2</text>
<rect x="600" y="98" width="300" height="46" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2.6" />
<text x="624" y="127" fill="#f4c14a" style="font-size: 17px" font-weight="800" class="sc-mono">S2</text>
<rect x="672" y="108" width="216" height="26" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="1.5" />
<text x="780" y="126" text-anchor="middle" fill="#99f6e4" style="font-size: 13.5px" font-weight="700">cached profile: user:42</text>
</g>
</svg>

<div v-click="3" class="sc-chips mt-4" style="justify-content: center">
<span class="sc-chip teal" style="font-size: 1.15rem">Stable server list</span>
<span class="muted" style="font-size: 1.5rem">→</span>
<span class="sc-chip gold" style="font-size: 1.15rem">Stable owner for a given key</span>
</div>

<!--
<div dir="rtl">

قبل از اینکه سراغ راه‌حل بریم، بیاید رفتار دلخواه رو دقیق مشخص کنیم.

پنج تا سرور داریم، S0 تا S4، و هر کدوم بخشی از پروفایل کاربرها رو توی cache نگه می‌دارن. حالا یک درخواست برای user:42 میاد. فرض کنید پروفایل این کاربر قبلاً روی سرور S2 cache شده. ما می‌خوایم این درخواست، و همه‌ی درخواست‌های بعدی برای همین کلید، مستقیم برن سراغ S2 و پروفایل رو از همون‌جا بگیرن.

یعنی باید بشه فقط از روی خود کلید، تصمیم گرفت که مالک اون کلید کدوم سرور هست. و قانون مهم اینه: تا وقتی لیست سرورها ثابته، مالک یک کلید هم باید ثابت بمونه. اگه همین امروز user:42 رو به S2 می‌فرستیم، فردا هم با همون لیست سرورها باید بره به S2.

خب، این رفتار رو چطور پیاده کنیم؟ ساده‌ترین روش رو با هم ببینیم.

</div>
-->

---
layout: default
class: sc
section: Modulo Hashing
---

<div class="sc-kicker">The Simple Approach</div>

# Modulo Hashing

<div class="sc-card mt-1" style="padding: 0.7rem 1.1rem; border-color: rgba(244,193,74,0.5); background: rgba(244,193,74,0.07)">
<div class="flex items-center justify-between gap-4">
<div class="formula" style="font-size: 1.35rem; white-space: nowrap">server index = hash(key) % number of servers</div>
<span class="sc-chip gold" style="flex: none">5 servers → result 0 to 4</span>
</div>
</div>

<div class="sc-grid-2 mt-3" style="grid-template-columns: 1.05fr 1fr; gap: 1.1rem">
<div class="sc-card" style="padding: 0.55rem 0.9rem">
<table class="sc-table flat" style="font-size: 1.1rem">
<thead>
<tr><th>hash(key)</th><th>Calculation</th><th>Server</th></tr>
</thead>
<tbody>
<tr v-click="1"><td class="mono">42</td><td class="mono">42 mod 5 = 2</td><td><span class="srv s2">S2</span></td></tr>
<tr v-click="2"><td class="mono">17</td><td class="mono">17 mod 5 = 2</td><td><span class="srv s2">S2</span></td></tr>
<tr v-click="3"><td class="mono">18</td><td class="mono">18 mod 5 = 3</td><td><span class="srv s3">S3</span></td></tr>
<tr v-click="4"><td class="mono">37</td><td class="mono">37 mod 5 = 2</td><td><span class="srv s2">S2</span></td></tr>
<tr v-click="5"><td class="mono">91</td><td class="mono">91 mod 5 = 1</td><td><span class="srv s1">S1</span></td></tr>
</tbody>
</table>
</div>
<div>
<div class="text-xs uppercase tracking-widest muted font-bold mb-2">Where the keys land (5 servers)</div>
<div class="grid-5" style="gap: 0.4rem">
<div class="bin"><span class="srv s0">S0</span></div>
<div class="bin"><span class="srv s1">S1</span><span v-click="5" class="keyc">91</span></div>
<div class="bin"><span class="srv s2">S2</span><span v-click="1" class="keyc">42</span><span v-click="2" class="keyc">17</span><span v-click="4" class="keyc">37</span></div>
<div class="bin"><span class="srv s3">S3</span><span v-click="3" class="keyc">18</span></div>
<div class="bin"><span class="srv s4">S4</span></div>
</div>
</div>
</div>

<div v-click="6" class="sc-chips mt-3">
<span class="sc-chip teal">Deterministic: same hash, same server</span>
<span class="sc-chip good">Even spread while the server count is unchanged</span>
</div>

<!--
<div dir="rtl">

ساده‌ترین راه‌حلی که به ذهن می‌رسه، Modulo Hashing هست. قانونش خیلی کوتاهه: مقدار hash کلید رو حساب می‌کنیم، بعد باقی‌مونده‌ی تقسیمش بر تعداد سرورها رو می‌گیریم. نتیجه، اندیس سرور هست.

با پنج تا سرور، باقی‌مونده همیشه یک عدد از صفر تا چهار می‌شه، یعنی دقیقاً یکی از S0 تا S4.

برای سادگی فرض کنید hash پنج تا کلید ما این اعداد باشه: ۴۲، ۱۷، ۱۸، ۳۷ و ۹۱. ۴۲ به پیمانه‌ی ۵ می‌شه ۲، پس می‌ره به S2. ۱۷ هم باقی‌مونده‌ش ۲ هست، پس اون هم S2. ۱۸ باقی‌مونده‌ش ۳ هست، پس S3. ۳۷ دوباره ۲ می‌شه و می‌ره به S2. و ۹۱ باقی‌مونده‌ش ۱ هست و می‌ره به S1.

دو تا ویژگی خوب این روش اینه که deterministic هست؛ یعنی یک hash مشخص همیشه به یک سرور مشخص می‌ره. و اگه hash خوب باشه و تعداد سرورها تغییر نکنه، کلیدها تقریباً یکنواخت بین سرورها پخش می‌شن. تا اینجا همه‌چیز عالیه. مشکل از جایی شروع می‌شه که تعداد سرورها عوض بشه.

</div>
-->

---
layout: default
class: sc
section: Modulo Hashing
---

<div class="sc-kicker">The Problem with Modulo</div>

# When the Server Count Changes

<div class="sc-lead">Same key hashes, but <b>5 servers</b> become <b>6 servers</b>.</div>

<div class="sc-grid-2 mt-1" style="grid-template-columns: 1.7fr 1fr; gap: 1.1rem">
<div class="sc-card" style="padding: 0.5rem 0.85rem">
<table class="sc-table flat" style="font-size: 1.05rem">
<thead>
<tr><th>hash</th><th>5 servers</th><th>6 servers</th><th>Owner</th></tr>
</thead>
<tbody>
<tr v-click="1" class="moved"><td class="mono">42</td><td class="mono">42 % 5 = 2 <span class="arrow">→</span><span class="srv s2">S2</span></td><td class="mono">42 % 6 = 0 <span class="arrow">→</span><span class="srv s0">S0</span></td><td style="color:#fecaca; font-weight:700">Moved</td></tr>
<tr v-click="2" class="moved"><td class="mono">17</td><td class="mono">17 % 5 = 2 <span class="arrow">→</span><span class="srv s2">S2</span></td><td class="mono">17 % 6 = 5 <span class="arrow">→</span><span class="srv s5">S5</span></td><td style="color:#fecaca; font-weight:700">Moved</td></tr>
<tr v-click="3" class="moved"><td class="mono">18</td><td class="mono">18 % 5 = 3 <span class="arrow">→</span><span class="srv s3">S3</span></td><td class="mono">18 % 6 = 0 <span class="arrow">→</span><span class="srv s0">S0</span></td><td style="color:#fecaca; font-weight:700">Moved</td></tr>
<tr v-click="4" class="moved"><td class="mono">37</td><td class="mono">37 % 5 = 2 <span class="arrow">→</span><span class="srv s2">S2</span></td><td class="mono">37 % 6 = 1 <span class="arrow">→</span><span class="srv s1">S1</span></td><td style="color:#fecaca; font-weight:700">Moved</td></tr>
<tr v-click="5"><td class="mono">91</td><td class="mono">91 % 5 = 1 <span class="arrow">→</span><span class="srv s1">S1</span></td><td class="mono">91 % 6 = 1 <span class="arrow">→</span><span class="srv s1">S1</span></td><td style="color:#a7f3d0; font-weight:700">Same</td></tr>
</tbody>
</table>
</div>
<div class="flex flex-col gap-3">
<div v-click="6" class="sc-card bad" style="padding: 0.8rem 1rem">
<div class="sc-big" style="color: #fecaca">4 of 5<small>keys move</small></div>
<div class="sc-card-sub">A small table, but many other keys can be reassigned too.</div>
</div>
<div v-click="7" class="sc-card" style="padding: 0.8rem 1rem">
<div class="text-xs uppercase tracking-widest gold font-bold">Why it hurts</div>
<div class="flex items-center gap-2 mt-2 flex-wrap" style="font-size: 0.95rem; color: var(--sc-ink); font-weight: 600">
<span>New owner</span><span class="muted">→</span><span>cache miss</span><span class="muted">→</span><span>refetch from database</span>
</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

حالا فرض کنید ترافیک بالا رفته و یک سرور جدید اضافه می‌کنیم؛ یعنی از پنج سرور می‌رسیم به شش سرور. فرمول همونه، فقط عدد سمت راست، به‌جای ۵ شده ۶.

همون hashها رو دوباره حساب کنیم. ۴۲ به پیمانه‌ی ۶ می‌شه ۰، پس از S2 می‌ره به S0. ۱۷ به پیمانه‌ی ۶ می‌شه ۵، پس از S2 می‌ره به S5. ۱۸ می‌شه ۰، پس از S3 می‌ره به S0. ۳۷ می‌شه ۱، پس از S2 می‌ره به S1. و فقط ۹۱ هست که باز هم ۱ می‌مونه و روی همون S1 باقی می‌مونه.

یعنی از پنج تا کلیدی که نشون دادیم، چهار تاش صاحب جدید پیدا کردن. و چرا این بده؟ چون وقتی مالک یک کلید عوض می‌شه، سرور جدید اون پروفایل رو توی cache نداره. نتیجه‌ش cache miss هست و باید دوباره از دیتابیس خونده بشه.

یک نکته‌ی مهم: این جدول کوچیک فقط یک نمونه‌ی ساده برای نشون دادن مشکله. توی عمل، خیلی از کلیدهای دیگه هم ممکنه جابه‌جا بشن، نه فقط همین پنج تا.

</div>
-->

---
layout: default
class: sc
section: Modulo Hashing
---

<div class="sc-kicker">The Problem with Modulo</div>

# Removing a Server Also Reshuffles

<div class="sc-lead">Same sample hashes, but <b>5 servers</b> become <b>4 servers</b>.</div>

<div class="sc-grid-2 mt-1" style="grid-template-columns: 1.15fr 1fr; gap: 1.1rem">
<div class="sc-card" style="padding: 0.5rem 0.85rem">
<table class="sc-table flat" style="font-size: 1rem">
<thead>
<tr><th>hash</th><th>5 servers</th><th>4 servers</th></tr>
</thead>
<tbody>
<tr v-click="1"><td class="mono">42</td><td class="mono">42 % 5 = 2 <span class="arrow">→</span><span class="srv s2">S2</span></td><td class="mono">42 % 4 = 2 <span class="arrow">→</span><span class="srv s2">S2</span></td></tr>
<tr v-click="2" class="moved"><td class="mono">17</td><td class="mono">17 % 5 = 2 <span class="arrow">→</span><span class="srv s2">S2</span></td><td class="mono">17 % 4 = 1 <span class="arrow">→</span><span class="srv s1">S1</span></td></tr>
<tr v-click="3" class="moved"><td class="mono">18</td><td class="mono">18 % 5 = 3 <span class="arrow">→</span><span class="srv s3">S3</span></td><td class="mono">18 % 4 = 2 <span class="arrow">→</span><span class="srv s2">S2</span></td></tr>
<tr v-click="4" class="moved"><td class="mono">37</td><td class="mono">37 % 5 = 2 <span class="arrow">→</span><span class="srv s2">S2</span></td><td class="mono">37 % 4 = 1 <span class="arrow">→</span><span class="srv s1">S1</span></td></tr>
<tr v-click="5" class="moved"><td class="mono">91</td><td class="mono">91 % 5 = 1 <span class="arrow">→</span><span class="srv s1">S1</span></td><td class="mono">91 % 4 = 3 <span class="arrow">→</span><span class="srv s3">S3</span></td></tr>
</tbody>
</table>
<div class="mt-2 text-sm muted" style="padding: 0 0.3rem">42 stays on S2. Keys 17, 18, 37, and 91 change owners.</div>
</div>
<div v-click="6">
<div class="text-xs uppercase tracking-widest muted font-bold mb-1">Example: key 17</div>
<svg viewBox="0 0 400 250" class="sc-svg">
<rect x="130" y="4" width="140" height="32" rx="10" fill="rgba(21,35,56,0.92)" stroke="#eaf0f8" stroke-width="1.8" />
<text x="200" y="25" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700" class="sc-mono">request: key 17</text>
<ScArrow :x1="200" :y1="38" :x2="200" :y2="108" color="#f4c14a" :width="2.4" flow />
<text x="212" y="80" fill="#fde68a" style="font-size: 12px" font-weight="700">now routed to S1</text>
<ScGlyph kind="cache" :x="70" :y="140" :scale="0.8" state="dim" label="S2" sub="old copy stays" :labelSize="13" />
<ScGlyph kind="cache" :x="200" :y="140" :scale="0.8" label="S1" sub="new owner: miss" :labelSize="13" />
<ScGlyph kind="db" :x="330" :y="140" :scale="0.8" label="Database" sub="fetch again" :labelSize="13" />
<ScArrow :x1="236" :y1="140" :x2="296" :y2="140" color="#f87171" :width="2.2" flow />
</svg>
</div>
</div>

<div v-click="7" class="sc-card mt-2" style="padding: 0.65rem 1.1rem; border-color: rgba(52,211,153,0.5); background: rgba(52,211,153,0.08)">
<div class="flex items-center justify-between gap-4">
<div class="text-lg font-bold" style="color: var(--sc-ink)">Goal: move only the keys that need to move</div>
<span class="sc-chip good" style="flex: none">Preserve useful cache entries</span>
</div>
</div>

<!--
<div dir="rtl">

مشکل فقط موقع اضافه کردن سرور نیست. اگه یک سرور از بین بره یا عمداً حذفش کنیم، همین اتفاق دوباره میفته.

این بار از پنج سرور می‌رسیم به چهار سرور. با همون hashهای نمونه: ۴۲ به پیمانه‌ی ۴ باز هم می‌شه ۲، پس روی S2 می‌مونه. اما ۱۷ می‌شه ۱ و می‌ره به S1. ۱۸ می‌شه ۲ و می‌ره به S2. ۳۷ می‌شه ۱ و می‌ره به S1. و ۹۱ می‌شه ۳ و می‌ره به S3. یعنی فقط یک کلید سر جاش مونده و چهار تای دیگه مالک جدید پیدا کردن.

مثال کلید ۱۷ رو ببینید. نسخه‌ی cache شده‌ی قدیمی روی S2 هست و همون‌جا می‌مونه. ولی حالا درخواست‌ها به S1 می‌رن. S1 این پروفایل رو نداره، پس miss می‌خوره و باید دوباره از دیتابیس بخونه.

پس Modulo Hashing هم موقع scale-out مشکل داره و هم موقع حذف یا خرابی سرور. هدف ما اینه که فقط کلیدهایی جابه‌جا بشن که واقعاً باید جابه‌جا بشن، و بقیه‌ی cache entryهای مفید دست‌نخورده بمونن.

</div>
-->

---
layout: default
class: sc
section: Hash Ring
---

<div class="sc-kicker">The Core Idea</div>

# The Hash Ring

<div class="flex items-center gap-5 mt-1">
<div style="flex: 0 0 47%; min-width: 0">
<svg viewBox="0 0 400 340" class="sc-svg">
<ScRing :cx="200" :cy="170" :r="124" center="0 – 999" centerSub="wraps after 999 to 0">
<ScRingArc :from="900" :to="100" color="#7dd3fc" :width="12" :opacity="0.3" />
<ScRingArc :from="100" :to="300" color="#5eead4" :width="12" :opacity="0.3" />
<ScRingArc :from="300" :to="500" color="#f4c14a" :width="12" :opacity="0.3" />
<ScRingArc :from="500" :to="700" color="#d8b4fe" :width="12" :opacity="0.3" />
<ScRingArc :from="700" :to="900" color="#fb923c" :width="12" :opacity="0.3" />
<ScRingArc :from="880" :to="40" :rOff="-44" color="#6d829b" :width="2" arrow />
<ScRingNode :pos="100" label="S0" sub="100" color="#7dd3fc" />
<ScRingNode :pos="300" label="S1" sub="300" color="#5eead4" />
<ScRingNode :pos="500" label="S2" sub="500" color="#f4c14a" />
<ScRingNode :pos="700" label="S3" sub="700" color="#d8b4fe" />
<ScRingNode :pos="900" label="S4" sub="900" color="#fb923c" />
</ScRing>
<text x="200" y="14" text-anchor="middle" fill="#6d829b" style="font-size: 11.5px" font-weight="700" letter-spacing="1">CLOCKWISE ↻</text>
</svg>
</div>
<div style="flex: 1">
<div class="sc-card" style="padding: 0.5rem 0.85rem">
<table class="sc-table flat" style="font-size: 1rem">
<thead>
<tr><th>Server</th><th>Position</th><th>Owns</th></tr>
</thead>
<tbody>
<tr v-click="1"><td><span class="srv s0">S0</span></td><td class="mono">100</td><td class="mono">901–999 and 0–100</td></tr>
<tr v-click="2"><td><span class="srv s1">S1</span></td><td class="mono">300</td><td class="mono">101–300</td></tr>
<tr v-click="3"><td><span class="srv s2">S2</span></td><td class="mono">500</td><td class="mono">301–500</td></tr>
<tr v-click="4"><td><span class="srv s3">S3</span></td><td class="mono">700</td><td class="mono">501–700</td></tr>
<tr v-click="5"><td><span class="srv s4">S4</span></td><td class="mono">900</td><td class="mono">701–900</td></tr>
</tbody>
</table>
</div>
<div class="sc-card mt-2" style="padding: 0.6rem 0.9rem">
<div class="text-sm" style="color: var(--sc-ink); font-weight: 600">Each server owns the positions after the previous server, up to its own position. S0 wraps around.</div>
</div>
<div v-click="6" class="sc-card mt-2" style="padding: 0.55rem 0.9rem; border-color: rgba(244,193,74,0.45); background: rgba(244,193,74,0.07)">
<div class="text-xs uppercase tracking-widest gold font-bold">Real hash spaces are much larger</div>
<div class="mt-1 text-base font-semibold mono" style="color: var(--sc-ink)">0 to 2<sup>32</sup> − 1 &nbsp;or&nbsp; 0 to 2<sup>64</sup> − 1</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

حالا می‌رسیم به ایده‌ی اصلی: Hash Ring. به‌جای اینکه کلیدها رو بر تعداد سرورها تقسیم کنیم، یک فضای hash ثابت در نظر می‌گیریم و اون رو به شکل یک حلقه تصور می‌کنیم.

برای اینکه ساده بمونه، یک حلقه‌ی صفر تا ۹۹۹ در نظر بگیرید. وقتی به ۹۹۹ می‌رسیم، دوباره برمی‌گردیم به صفر؛ برای همین بهش می‌گیم حلقه. البته توی سیستم‌های واقعی، بازه خیلی بزرگ‌تره، مثلاً صفر تا ۲ به توان ۳۲ منهای یک، یا صفر تا ۲ به توان ۶۴ منهای یک. ولی منطق دقیقاً همونه.

حالا خود سرورها رو هم با hash کردن روی همین حلقه می‌ذاریم. توی مثال ما: S0 روی ۱۰۰، S1 روی ۳۰۰، S2 روی ۵۰۰، S3 روی ۷۰۰ و S4 روی ۹۰۰.

قانون مالکیت اینه: هر سرور، موقعیت‌هایی رو داره که بعد از سرور قبلی شروع می‌شه و تا موقعیت خودش ادامه داره. مثلاً S1 مالک ۱۰۱ تا ۳۰۰ هست. S0 هم چون قبل از خودش S4 روی ۹۰۰ هست، مالک ۹۰۱ تا ۹۹۹ و بعدش صفر تا ۱۰۰ می‌شه، یعنی wraparound داره.

نکته‌ی کلیدی اینه که چون سرورها و کلیدها توی یک فضای hash قرار دارن، قانون مالکیت پایدار می‌شه و دیگه به «تعداد کل سرورها» وابسته نیست.

</div>
-->

---
layout: default
class: sc
section: Hash Ring
---

<div class="sc-kicker">The Lookup Rule</div>

# Looking Up a Key

<div class="sc-card mt-1" style="padding: 0.55rem 1rem; border-color: rgba(244,193,74,0.5); background: rgba(244,193,74,0.07)">
<div class="flex items-center gap-3 flex-wrap" style="font-size: 1.1rem; font-weight: 700; color: var(--sc-ink)">
<span class="sc-chip gold" style="font-size: 1rem">1 · Hash the key</span>
<span class="muted">→</span>
<span class="sc-chip gold" style="font-size: 1rem">2 · Move clockwise</span>
<span class="muted">→</span>
<span class="sc-chip gold" style="font-size: 1rem">3 · First server wins</span>
</div>
</div>

<div class="flex items-center gap-5 mt-2">
<div style="flex: 0 0 47%; min-width: 0">
<svg viewBox="0 0 400 340" class="sc-svg">
<ScRing :cx="200" :cy="170" :r="124">
<ScRingNode :pos="100" label="S0" sub="100" color="#7dd3fc" />
<ScRingNode :pos="300" label="S1" sub="300" color="#5eead4" />
<ScRingNode :pos="500" label="S2" sub="500" color="#f4c14a" />
<ScRingNode :pos="700" label="S3" sub="700" color="#d8b4fe" />
<ScRingNode :pos="900" label="S4" sub="900" color="#fb923c" />
<g v-click="1">
<ScRingArc :from="250" :to="300" color="#5eead4" :width="6" arrow :gapEnd="14" />
<ScRingNode kind="key" :pos="250" label="250" inside :labelDist="2" />
</g>
<g v-click="2">
<ScRingArc :from="620" :to="700" color="#d8b4fe" :width="6" arrow :gapEnd="14" />
<ScRingNode kind="key" :pos="620" label="620" inside :labelDist="2" />
</g>
<g v-click="3">
<ScRingArc :from="950" :to="100" color="#7dd3fc" :width="6" arrow :gapEnd="14" />
<ScRingNode kind="key" :pos="950" label="950" inside :labelDist="2" />
</g>
<g v-click="4">
<ScRingNode kind="key" :pos="700" label="700" :rOff="-30" inside :labelDist="0" color="#d8b4fe" />
</g>
</ScRing>
<text x="200" y="174" text-anchor="middle" fill="#6d829b" style="font-size: 12px" font-weight="700" letter-spacing="1">CLOCKWISE ↻</text>
</svg>
</div>
<div style="flex: 1">
<div class="sc-card" style="padding: 0.5rem 0.85rem">
<table class="sc-table flat" style="font-size: 1rem">
<thead>
<tr><th>Key</th><th>Clockwise lookup</th><th>Owner</th></tr>
</thead>
<tbody>
<tr v-click="1"><td class="mono">250</td><td>first server: S1 at 300</td><td><span class="srv s1">S1</span></td></tr>
<tr v-click="2"><td class="mono">620</td><td>first server: S3 at 700</td><td><span class="srv s3">S3</span></td></tr>
<tr v-click="3"><td class="mono">950</td><td>wraps past 999 to S0 at 100</td><td><span class="srv s0">S0</span></td></tr>
<tr v-click="4"><td class="mono">700</td><td>exactly at S3's position</td><td><span class="srv s3">S3</span></td></tr>
</tbody>
</table>
</div>
<div v-click="4" class="sc-chips mt-2">
<span class="sc-chip teal" style="font-size: 0.9rem">Wraparound: 999 → 0</span>
<span class="sc-chip gold" style="font-size: 0.9rem">Exact position: that server owns it</span>
</div>
</div>
</div>

<!--
<div dir="rtl">

قانون جست‌وجو روی حلقه خیلی ساده‌ست: کلید رو hash می‌کنیم تا موقعیتش روی حلقه مشخص بشه، بعد در جهت ساعت‌گرد حرکت می‌کنیم تا به اولین سرور برسیم. اون سرور، مالک کلید هست.

چهار تا مثال رو با هم ببینیم. کلیدی که موقعیتش ۲۵۰ هست: ساعت‌گرد می‌ریم و اولین سرور S1 هست که روی ۳۰۰ نشسته. پس مالک S1 هست.

کلیدی که روی ۶۲۰ هست: اولین سرور بعد از اون S3 روی ۷۰۰ هست. پس مالکش S3 هست.

کلیدی که روی ۹۵۰ هست: بعد از ۹۵۰ هیچ سروری تا ۹۹۹ نداریم. پس wraparound اتفاق می‌افته: از ۹۹۹ برمی‌گردیم به صفر و ادامه می‌دیم تا به S0 روی ۱۰۰ برسیم. پس مالکش S0 هست.

و حالت آخر: کلیدی که دقیقاً روی ۷۰۰ هست. دقیقاً روی موقعیت سرور S3 افتاده، پس همون S3 مالکشه و لازم نیست جای دیگه‌ای بریم.

دو تا چیز رو یادتون بمونه: اول wraparound، و دوم اینکه اگه کلید دقیقاً روی موقعیت یک سرور باشه، همون سرور مالکشه.

</div>
-->

---
layout: default
class: sc
section: Hash Ring
---

<div class="sc-kicker">Scaling Out</div>

# Adding a Server

<div class="sc-lead">S5 joins at position <b>400</b>, between S1 at 300 and S2 at 500.</div>

<div class="flex items-center gap-5">
<div style="flex: 0 0 45%; min-width: 0">
<svg viewBox="0 0 400 340" class="sc-svg">
<ScRing :cx="200" :cy="170" :r="124">
<ScRingArc :from="300" :to="400" color="#34d399" :width="14" :opacity="0.55" />
<ScRingNode :pos="100" label="S0" sub="100" color="#7dd3fc" />
<ScRingNode :pos="300" label="S1" sub="300" color="#5eead4" />
<ScRingNode :pos="500" label="S2" sub="500" color="#f4c14a" />
<ScRingNode :pos="700" label="S3" sub="700" color="#d8b4fe" />
<ScRingNode :pos="900" label="S4" sub="900" color="#fb923c" />
<g v-click="1">
<ScRingNode :pos="400" label="S5" sub="400" color="#34d399" state="new" />
</g>
<ScRingNode kind="key" :pos="250" label="250" inside />
<ScRingNode kind="key" :pos="350" label="350" inside color="#34d399" />
<ScRingNode kind="key" :pos="450" label="450" inside />
<ScRingNode kind="key" :pos="620" label="620" inside />
<ScRingNode kind="key" :pos="950" label="950" inside />
</ScRing>
</svg>
</div>
<div style="flex: 1">
<div class="sc-card" style="padding: 0.5rem 0.85rem">
<table class="sc-table flat" style="font-size: 1.05rem">
<thead>
<tr><th>Key</th><th>Before</th><th></th><th>After</th></tr>
</thead>
<tbody>
<tr v-click="2"><td class="mono">250</td><td><span class="srv s1">S1</span></td><td class="arrow">→</td><td><span class="srv s1">S1</span></td></tr>
<tr v-click="3" class="added"><td class="mono">350</td><td><span class="srv s2">S2</span></td><td class="arrow">→</td><td><span class="srv s5">S5</span></td></tr>
<tr v-click="4"><td class="mono">450</td><td><span class="srv s2">S2</span></td><td class="arrow">→</td><td><span class="srv s2">S2</span></td></tr>
<tr v-click="5"><td class="mono">620</td><td><span class="srv s3">S3</span></td><td class="arrow">→</td><td><span class="srv s3">S3</span></td></tr>
<tr v-click="5"><td class="mono">950</td><td><span class="srv s0">S0</span></td><td class="arrow">→</td><td><span class="srv s0">S0</span></td></tr>
</tbody>
</table>
</div>
<div v-click="3" class="sc-card mt-2" style="padding: 0.6rem 0.9rem; border-color: rgba(52,211,153,0.5); background: rgba(52,211,153,0.08)">
<div class="text-base font-bold" style="color: #a7f3d0">S5 takes over only 300–400</div>
<div class="sc-card-sub" style="margin-top: 0.15rem">That range was owned by S2. Everything else keeps its owner.</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

حالا ببینیم وقتی یک سرور جدید اضافه می‌کنیم چی می‌شه. سرور S5 رو با hash کردن، روی موقعیت ۴۰۰ می‌ذاریم؛ یعنی بین S1 که روی ۳۰۰ هست و S2 که روی ۵۰۰ هست.

قانون جست‌وجو تغییر نکرده. فقط حالا کلیدهایی که بین ۳۰۰ و ۴۰۰ هستن، وقتی ساعت‌گرد می‌رن، به‌جای S2 اول به S5 می‌رسن. یعنی S5 فقط همین بازه رو، که قبلاً مال S2 بود، تحویل می‌گیره.

نتیجه رو روی کلیدها ببینید. کلید ۲۵۰ همچنان مال S1 هست. کلید ۳۵۰ که قبلاً مال S2 بود، حالا مال S5 می‌شه. کلید ۴۵۰ همچنان مال S2 هست. کلید ۶۲۰ همچنان مال S3، و کلید ۹۵۰ همچنان مال S0.

یعنی از این پنج تا کلید، فقط یکی مالکش عوض شد. این رو با Modulo Hashing مقایسه کنید که اضافه کردن یک سرور باعث یک جابه‌جایی گسترده می‌شد. اینجا تغییر کاملاً محلی هست و بقیه‌ی حلقه دست‌نخورده می‌مونه.

</div>
-->

---
layout: default
class: sc
section: Hash Ring
---

<div class="sc-kicker">Failure or Scale-In</div>

# Removing a Server

<div class="sc-lead">S4 at position <b>900</b> leaves the ring.</div>

<div class="flex items-center gap-5">
<div style="flex: 0 0 45%; min-width: 0">
<svg viewBox="0 0 400 340" class="sc-svg">
<ScRing :cx="200" :cy="170" :r="124">
<ScRingArc :from="700" :to="900" color="#7dd3fc" :width="14" :opacity="0.4" />
<ScRingNode :pos="100" label="S0" sub="100" color="#7dd3fc" />
<ScRingNode :pos="300" label="S1" sub="300" color="#5eead4" />
<ScRingNode :pos="500" label="S2" sub="500" color="#f4c14a" />
<ScRingNode :pos="700" label="S3" sub="700" color="#d8b4fe" />
<ScRingNode :pos="900" label="S4" sub="900" color="#f87171" state="gone" />
<ScRingArc :from="850" :to="100" :rOff="-30" color="#7dd3fc" :width="3.5" arrow :gapEnd="3" dashed />
<ScRingNode kind="key" :pos="250" label="250" inside />
<ScRingNode kind="key" :pos="620" label="620" inside />
<ScRingNode kind="key" :pos="850" label="850" :rOff="-30" inside color="#fb923c" />
<ScRingNode kind="key" :pos="950" label="950" inside />
</ScRing>
</svg>
</div>
<div style="flex: 1">
<div class="sc-card" style="padding: 0.5rem 0.85rem">
<table class="sc-table flat" style="font-size: 1.05rem">
<thead>
<tr><th>Key</th><th>Before</th><th></th><th>After</th></tr>
</thead>
<tbody>
<tr v-click="1"><td class="mono">250</td><td><span class="srv s1">S1</span></td><td class="arrow">→</td><td><span class="srv s1">S1</span></td></tr>
<tr v-click="1"><td class="mono">620</td><td><span class="srv s3">S3</span></td><td class="arrow">→</td><td><span class="srv s3">S3</span></td></tr>
<tr v-click="2" class="moved"><td class="mono">850</td><td><span class="srv s4">S4</span></td><td class="arrow">→</td><td><span class="srv s0">S0</span></td></tr>
<tr v-click="3"><td class="mono">950</td><td><span class="srv s0">S0</span></td><td class="arrow">→</td><td><span class="srv s0">S0</span></td></tr>
</tbody>
</table>
</div>
<div v-click="2" class="sc-card mt-2" style="padding: 0.6rem 0.9rem; border-color: rgba(125,211,252,0.5); background: rgba(125,211,252,0.07)">
<div class="text-base font-bold" style="color: #bae6fd">Only S4's range changes owner</div>
<div class="sc-card-sub" style="margin-top: 0.15rem">Keys continue clockwise past 900 and wrap to S0.</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

حالا حالت برعکس رو در نظر بگیرید: سرور S4 که روی موقعیت ۹۰۰ بود، از حلقه خارج می‌شه. شاید خراب شده یا عمداً حذفش کردیم.

کلیدهایی که قبلاً مال S4 بودن، وقتی ساعت‌گرد می‌رن دیگه S4 رو پیدا نمی‌کنن. پس همین‌طور ادامه می‌دن، از ۹۹۹ رد می‌شن، wrap می‌کنن و به S0 می‌رسن.

روی کلیدها ببینیم. کلید ۲۵۰ همچنان مال S1 هست. کلید ۶۲۰ همچنان مال S3 هست. کلید ۸۵۰ که قبلاً مال S4 بود، حالا مال S0 می‌شه. و کلید ۹۵۰ که از قبل مال S0 بود، همون‌جا می‌مونه.

نکته‌ای که باید حتماً بگیرید اینه که فقط بازه‌ی سرور حذف‌شده مالک جدید پیدا می‌کنه. هیچ کلید دیگه‌ای روی حلقه جابه‌جا نمی‌شه. توی Modulo Hashing اما حذف یک سرور، تقریباً همه‌چیز رو به‌هم می‌ریخت.

</div>
-->

---
layout: default
class: sc
section: Hash Ring
---

<div class="sc-kicker">Measuring the Change</div>

# How Many Keys Move?

<div class="sc-grid-2 mt-1" style="grid-template-columns: 1.15fr 1fr; gap: 1.1rem">
<div>
<div class="sc-card" style="padding: 0.7rem 1rem; border-color: rgba(244,193,74,0.5); background: rgba(244,193,74,0.07)">
<div class="text-xs uppercase tracking-widest gold font-bold">Balanced positions, N servers, add one</div>
<div class="formula mt-1" style="font-size: 2.3rem; white-space: nowrap">≈ 1 / (N + 1)</div>
<div class="text-base font-semibold" style="color: var(--sc-muted)">of keys move, on average</div>
</div>
<div v-click="1" class="sc-card mt-2" style="padding: 0.65rem 1rem">
<div class="text-sm font-semibold" style="color: var(--sc-ink)">Example: a sixth server joins five → about one sixth of keys</div>
<div class="flex gap-1.5 mt-2">
<div style="flex:1; height: 1.1rem; border-radius: 5px; background: rgba(147,166,189,0.2)"></div>
<div style="flex:1; height: 1.1rem; border-radius: 5px; background: rgba(147,166,189,0.2)"></div>
<div style="flex:1; height: 1.1rem; border-radius: 5px; background: rgba(147,166,189,0.2)"></div>
<div style="flex:1; height: 1.1rem; border-radius: 5px; background: rgba(147,166,189,0.2)"></div>
<div style="flex:1; height: 1.1rem; border-radius: 5px; background: rgba(147,166,189,0.2)"></div>
<div style="flex:1; height: 1.1rem; border-radius: 5px; background: #34d399"></div>
</div>
</div>
<div v-click="2" class="sc-card mt-2" style="padding: 0.65rem 1rem; border-color: rgba(251,146,60,0.45); background: rgba(251,146,60,0.06)">
<div class="text-xs uppercase tracking-widest font-bold" style="color: #fed7aa">Caveat: it depends on where servers land</div>
<div class="text-sm font-semibold mt-1" style="color: var(--sc-ink)">In the 0–999 example, S5 takes 100 positions ≈ 10%</div>
<div class="flex gap-1 mt-2">
<div style="flex:1; height: 1.1rem; border-radius: 4px; background: rgba(147,166,189,0.2)"></div>
<div style="flex:1; height: 1.1rem; border-radius: 4px; background: rgba(147,166,189,0.2)"></div>
<div style="flex:1; height: 1.1rem; border-radius: 4px; background: #34d399"></div>
<div style="flex:1; height: 1.1rem; border-radius: 4px; background: rgba(147,166,189,0.2)"></div>
<div style="flex:1; height: 1.1rem; border-radius: 4px; background: rgba(147,166,189,0.2)"></div>
<div style="flex:1; height: 1.1rem; border-radius: 4px; background: rgba(147,166,189,0.2)"></div>
<div style="flex:1; height: 1.1rem; border-radius: 4px; background: rgba(147,166,189,0.2)"></div>
<div style="flex:1; height: 1.1rem; border-radius: 4px; background: rgba(147,166,189,0.2)"></div>
<div style="flex:1; height: 1.1rem; border-radius: 4px; background: rgba(147,166,189,0.2)"></div>
<div style="flex:1; height: 1.1rem; border-radius: 4px; background: rgba(147,166,189,0.2)"></div>
</div>
<div class="flex justify-between mt-1 text-xs muted mono"><span>0</span><span>positions 0–999</span><span>999</span></div>
</div>
</div>
<div class="flex flex-col gap-3">
<div v-click="3" class="sc-card" style="padding: 0.8rem 1rem; border-color: rgba(94,234,212,0.5); background: rgba(94,234,212,0.07)">
<div class="text-base font-bold" style="color: #99f6e4">Ownership changes, not the data itself</div>
<div class="sc-card-sub">Consistent Hashing only decides who owns a key.</div>
</div>
<div v-click="4" class="sc-card" style="padding: 0.8rem 1rem">
<div class="text-xs uppercase tracking-widest teal font-bold">Cache</div>
<div class="flex items-center gap-2 mt-1 flex-wrap" style="font-size: 0.95rem; color: var(--sc-ink); font-weight: 600">
<span>Miss</span><span class="muted">→</span><span>reload on demand</span>
</div>
</div>
<div v-click="5" class="sc-card" style="padding: 0.8rem 1rem; border-color: rgba(248,113,113,0.45); background: rgba(248,113,113,0.07)">
<div class="text-xs uppercase tracking-widest font-bold" style="color: #fecaca">Persistent storage</div>
<div class="sc-card-sub" style="color: #d5e0ee; font-size: 0.95rem">Affected data needs a separate, safe transfer process.</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

سؤال مهم بعدی اینه: وقتی یک سرور جدید اضافه می‌کنیم، چه بخشی از کلیدها جابه‌جا می‌شن؟

برآورد میانگین اینه: اگه موقعیت سرورها متعادل باشه و N تا سرور داشته باشیم، اضافه کردن یک سرور، به‌طور میانگین تقریباً یک تقسیم بر N به‌علاوه‌ی یک از کلیدها رو جابه‌جا می‌کنه. مثلاً اگه به پنج سرور، سرور ششم رو اضافه کنیم، به‌طور میانگین حدود یک‌ششم کلیدها جابه‌جا می‌شن.

ولی این فقط یک میانگینه. مقدار واقعی به این بستگی داره که سرورها دقیقاً کجای حلقه می‌افتن. توی مثال ساده‌ی صفر تا ۹۹۹ خودمون، S5 صد تا موقعیت رو می‌گیره، یعنی حدود ده درصد.

یک نکته‌ی خیلی مهم دیگه: Consistent Hashing فقط مالکیت کلید رو عوض می‌کنه؛ خود داده رو جابه‌جا نمی‌کنه. برای یک cache، این مشکلی نیست: کلید جدید miss می‌خوره و در صورت نیاز دوباره بارگذاری می‌شه. اما برای persistent storage، یعنی جایی که داده واقعاً ذخیره شده، داده‌های تحت تأثیر به یک فرایند جداگانه‌ی انتقال امن نیاز دارن.

</div>
-->

---
layout: default
class: sc
section: Virtual Nodes
---

<div class="sc-kicker">The Weakness of One Position</div>

# Uneven Ranges and Failure Load

<div class="sc-lead">Hashing real server names can leave uneven gaps between servers.</div>

<div class="flex items-center gap-4">
<div style="flex: 0 0 60%; min-width: 0">
<svg viewBox="0 0 600 250" class="sc-svg">
<text x="150" y="16" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700" letter-spacing="1.2">NORMAL</text>
<ScRing :cx="150" :cy="132" :r="84" :ticks="[]" center="5 servers" centerSub="one position each" :centerSize="14">
<ScRingArc :from="0" :to="100" color="#7dd3fc" :width="18" label="S0" :labelR="30" :labelSize="13" />
<ScRingArc :from="100" :to="150" color="#5eead4" :width="18" label="S1" :labelR="30" :labelSize="13" />
<ScRingArc :from="150" :to="640" color="#f4c14a" :width="18" label="S2" :labelR="0" labelColor="#0a141f" :labelSize="14" />
<ScRingArc :from="640" :to="720" color="#d8b4fe" :width="18" label="S3" :labelR="30" :labelSize="13" />
<ScRingArc :from="720" :to="1000" color="#fb923c" :width="18" label="S4" :labelR="30" :labelSize="13" />
</ScRing>
<g v-click="2">
<text x="450" y="16" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700" letter-spacing="1.2">S2 FAILS</text>
<ScRing :cx="450" :cy="132" :r="84" :ticks="[]" center="S2 is down" centerSub="4 servers left" :centerSize="14">
<ScRingArc :from="0" :to="100" color="#7dd3fc" :width="18" label="S0" :labelR="30" :labelSize="13" />
<ScRingArc :from="100" :to="150" color="#5eead4" :width="18" label="S1" :labelR="30" :labelSize="13" />
<ScRingArc :from="150" :to="640" color="#d8b4fe" :width="18" :opacity="0.4" />
<ScRingArc :from="640" :to="720" color="#d8b4fe" :width="18" />
<ScRingArc :from="720" :to="1000" color="#fb923c" :width="18" label="S4" :labelR="30" :labelSize="13" />
<ScRingArc :from="150" :to="720" color="#d8b4fe" :width="0" label="S3 grows" :labelR="0" :labelSize="13" labelColor="#f3e8ff" />
</ScRing>
</g>
<text x="300" y="138" text-anchor="middle" fill="#6d829b" style="font-size: 22px" v-click="2">→</text>
</svg>
</div>
<div style="flex: 1">
<div class="text-xs uppercase tracking-widest muted font-bold mb-2">Ring positions owned</div>
<div class="flex flex-col gap-1.5">
<div class="bar-row"><span class="srv s0">S0</span><div class="bar-track"><i style="width: 20.4%; background: #7dd3fc"></i></div><b class="mono">100</b></div>
<div class="bar-row"><span class="srv s1">S1</span><div class="bar-track"><i style="width: 10.2%; background: #5eead4"></i></div><b class="mono">50</b></div>
<div class="bar-row"><span class="srv s2">S2</span><div class="bar-track"><i style="width: 100%; background: #f4c14a"></i></div><b class="mono">490</b></div>
<div class="bar-row"><span class="srv s3">S3</span><div class="bar-track"><i style="width: 16.3%; background: #d8b4fe"></i></div><b class="mono">80</b></div>
<div class="bar-row"><span class="srv s4">S4</span><div class="bar-track"><i style="width: 57.1%; background: #fb923c"></i></div><b class="mono">280</b></div>
</div>
<div v-click="1" class="sc-card mt-3" style="padding: 0.6rem 0.9rem; border-color: rgba(244,193,74,0.5); background: rgba(244,193,74,0.07)">
<div class="text-sm font-bold" style="color: #fde68a">Evenly spread keys: S2 handles roughly 10× S1's traffic</div>
</div>
<div v-click="2" class="sc-card mt-2" style="padding: 0.6rem 0.9rem; border-color: rgba(248,113,113,0.5); background: rgba(248,113,113,0.08)">
<div class="text-sm font-bold" style="color: #fecaca">If S2 fails, S3 grows from 80 to 570 positions</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

حلقه‌ی ساده‌ای که ساختیم یک نقطه‌ضعف مهم داره. توی مثال قبلی، فاصله‌ی سرورها دقیقاً مساوی بود. اما اگه اسم سرورهای واقعی رو hash کنیم، موقعیت‌ها تصادفی روی حلقه می‌افتن و فاصله‌ها می‌تونن خیلی نابرابر بشن.

مثلاً فرض کنید S0 صد تا موقعیت رو داره، S1 پنجاه تا، S2 چهارصد و نود تا، S3 هشتاد تا و S4 دویست و هشتاد تا. اگه کلیدها یکنواخت پخش شده باشن، S2 تقریباً ده برابر S1 ترافیک می‌گیره. یعنی بار بین سرورها به‌شدت نامتعادله.

و بدتر از اون، فکر کنید S2 خراب بشه. تمام بازه‌ی S2 به همسایه‌ی ساعت‌گردش، یعنی S3 می‌رسه. مالکیت S3 از هشتاد موقعیت، یک‌دفعه می‌ره به پانصد و هفتاد موقعیت. یعنی S3 ناگهان با یک جهش بزرگ بار روبه‌رو می‌شه.

پس داشتن فقط یک موقعیت روی حلقه برای هر سرور فیزیکی، می‌تونه هم به نامتعادلی منجر بشه و هم به بالا رفتن ناگهانی بار روی یک همسایه بعد از خرابی. راه‌حلش چیه؟ Virtual Nodes.

</div>
-->

---
layout: default
class: sc
section: Virtual Nodes
---

<div class="sc-kicker">The Fix</div>

# Virtual Nodes (vnodes)

<div class="sc-lead">Each physical server gets <b>several</b> ring positions, named like <span class="mono" style="color: var(--sc-ink)">S1-0</span>, <span class="mono" style="color: var(--sc-ink)">S1-1</span>, <span class="mono" style="color: var(--sc-ink)">S1-2</span>.</div>

<svg viewBox="0 0 920 180" class="sc-svg">
<ScArrow :x1="28" :y1="110" :x2="906" :y2="110" color="#3a4d68" :width="2.4" />
<text x="906" y="92" text-anchor="end" fill="#6d829b" style="font-size: 11.5px" font-weight="700" letter-spacing="1">CLOCKWISE ↻</text>
<!-- vnodes: x = 40 + 5 * position -->
<g v-for="v in [
{ p: 10, id: 'S1-0', s: 'S1', c: '#5eead4' },
{ p: 30, id: 'S3-0', s: 'S3', c: '#d8b4fe' },
{ p: 50, id: 'S2-0', s: 'S2', c: '#f4c14a' },
{ p: 70, id: 'S1-1', s: 'S1', c: '#5eead4' },
{ p: 80, id: 'S2-1', s: 'S2', c: '#f4c14a' },
{ p: 90, id: 'S3-1', s: 'S3', c: '#d8b4fe' },
{ p: 120, id: 'S1-2', s: 'S1', c: '#5eead4' },
{ p: 140, id: 'S3-2', s: 'S3', c: '#d8b4fe' },
{ p: 160, id: 'S2-2', s: 'S2', c: '#f4c14a' },
]" :key="v.id">
<circle :cx="40 + 5 * v.p" cy="110" r="14" fill="#0a141f" :stroke="v.c" stroke-width="2.4" />
<circle :cx="40 + 5 * v.p" cy="110" r="12" :fill="v.c" fill-opacity="0.2" />
<text :x="40 + 5 * v.p" y="114.5" text-anchor="middle" :fill="v.c" style="font-size: 12px" font-weight="800">{{ v.s }}</text>
<text :x="40 + 5 * v.p" y="144" text-anchor="middle" :fill="v.c" style="font-size: 12.5px" font-weight="700" class="sc-mono">{{ v.id }}</text>
<text :x="40 + 5 * v.p" y="163" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" class="sc-mono">{{ v.p }}</text>
</g>
<g v-click="1">
<rect x="391" y="36" width="48" height="22" rx="7" fill="rgba(234,240,248,0.1)" stroke="#eaf0f8" stroke-width="1.4" />
<text x="415" y="51.5" text-anchor="middle" fill="#eaf0f8" style="font-size: 12.5px" font-weight="700" class="sc-mono">key 75</text>
<ScArrow :points="[[415,60],[415,76],[440,78],[440,94]]" color="#eaf0f8" :width="2.2" flow />
<rect x="424" y="92" width="32" height="36" rx="10" fill="none" stroke="#f4c14a" stroke-width="2.4" />
</g>
</svg>

<div class="sc-grid-3 mt-2" style="gap: 0.7rem">
<div v-click="2" class="sc-card" style="padding: 0.55rem 0.85rem; border-color: rgba(94,234,212,0.45)">
<div class="flex items-center gap-2"><span class="srv s1">S1</span><span class="mono" style="color: var(--sc-ink); font-size: 1rem; font-weight: 700">10, 70, 120</span></div>
</div>
<div v-click="2" class="sc-card" style="padding: 0.55rem 0.85rem; border-color: rgba(244,193,74,0.45)">
<div class="flex items-center gap-2"><span class="srv s2">S2</span><span class="mono" style="color: var(--sc-ink); font-size: 1rem; font-weight: 700">50, 80, 160</span></div>
</div>
<div v-click="2" class="sc-card" style="padding: 0.55rem 0.85rem; border-color: rgba(216,180,254,0.45)">
<div class="flex items-center gap-2"><span class="srv s3">S3</span><span class="mono" style="color: var(--sc-ink); font-size: 1rem; font-weight: 700">30, 90, 140</span></div>
</div>
</div>

<div class="sc-grid-2 mt-2" style="gap: 0.7rem">
<div v-click="3" class="sc-card" style="padding: 0.6rem 0.9rem; border-color: rgba(244,193,74,0.5); background: rgba(244,193,74,0.07)">
<div class="text-sm font-bold" style="color: #fde68a">Key 75 → S2-1 at 80 → physical server S2</div>
</div>
<div v-click="4" class="sc-card" style="padding: 0.6rem 0.9rem">
<div class="text-sm font-bold" style="color: var(--sc-ink)">Still one primary owner per key</div>
<div class="sc-card-sub" style="font-size: 0.85rem; margin-top: 0.1rem">vnodes add no machines and duplicate no data.</div>
</div>
</div>

<!--
<div dir="rtl">

Virtual Node یا به‌اختصار vnode، راه‌حل این مشکل هست. ایده اینه که به‌جای یک موقعیت، برای هر سرور فیزیکی چند تا موقعیت روی حلقه بذاریم. این موقعیت‌ها رو با شناسه‌هایی مثل S1 خط تیره صفر، S1 خط تیره یک و S1 خط تیره دو می‌سازیم و هر کدوم رو hash می‌کنیم.

مثال سه‌سروره‌ی ما رو ببینید. S1 روی موقعیت‌های ۱۰، ۷۰ و ۱۲۰ هست. S2 روی ۵۰، ۸۰ و ۱۶۰. و S3 روی ۳۰، ۹۰ و ۱۴۰. روی حلقه، این موقعیت‌ها با هم قاطی شدن.

حالا کلیدی که روی ۷۵ هست رو جست‌وجو کنیم. ساعت‌گرد که می‌ریم، اولین موقعیت ۸۰ هست که مال S2-1 هست. و S2-1 یک vnode از سرور فیزیکی S2 هست. پس درخواست به سرور S2 فرستاده می‌شه.

یک نکته‌ی مهم که نباید اشتباه برداشت بشه: هر کلید هنوز فقط یک مالک اصلی، یعنی یک Primary داره. vnodeها نه ماشین اضافه می‌سازن و نه داده رو کپی می‌کنن. فقط چند نقطه‌ی ورود مختلف روی حلقه برای همون سرور فیزیکی هستن.

</div>
-->

---
layout: default
class: sc
section: Virtual Nodes
---

<div class="sc-kicker">Benefits and Costs</div>

# Why Virtual Nodes Help

<div class="sc-grid-3 mt-1" style="gap: 0.8rem">
<div v-click="1" class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(94,234,212,0.45)">
<div class="text-xs uppercase tracking-widest teal font-bold">1 · Better averaging</div>
<svg viewBox="0 0 260 96" class="sc-svg mt-2">
<text x="0" y="12" fill="#93a6bd" style="font-size: 10.5px" font-weight="700">ONE RANGE PER SERVER</text>
<rect x="0" y="18" width="26" height="20" rx="3" fill="#7dd3fc" fill-opacity="0.55" />
<rect x="28" y="18" width="13" height="20" rx="3" fill="#5eead4" fill-opacity="0.55" />
<rect x="43" y="18" width="127" height="20" rx="3" fill="#f4c14a" fill-opacity="0.55" />
<rect x="172" y="18" width="21" height="20" rx="3" fill="#d8b4fe" fill-opacity="0.55" />
<rect x="195" y="18" width="65" height="20" rx="3" fill="#fb923c" fill-opacity="0.55" />
<text x="0" y="62" fill="#93a6bd" style="font-size: 10.5px" font-weight="700">MANY SMALL RANGES</text>
<g fill-opacity="0.55">
<rect x="0" y="68" width="16" height="20" rx="2" fill="#7dd3fc" /><rect x="17" y="68" width="16" height="20" rx="2" fill="#f4c14a" /><rect x="34" y="68" width="16" height="20" rx="2" fill="#fb923c" />
<rect x="51" y="68" width="16" height="20" rx="2" fill="#5eead4" /><rect x="68" y="68" width="16" height="20" rx="2" fill="#d8b4fe" /><rect x="85" y="68" width="16" height="20" rx="2" fill="#f4c14a" />
<rect x="102" y="68" width="16" height="20" rx="2" fill="#7dd3fc" /><rect x="119" y="68" width="16" height="20" rx="2" fill="#fb923c" /><rect x="136" y="68" width="16" height="20" rx="2" fill="#d8b4fe" />
<rect x="153" y="68" width="16" height="20" rx="2" fill="#5eead4" /><rect x="170" y="68" width="16" height="20" rx="2" fill="#f4c14a" /><rect x="187" y="68" width="16" height="20" rx="2" fill="#7dd3fc" />
<rect x="204" y="68" width="16" height="20" rx="2" fill="#fb923c" /><rect x="221" y="68" width="16" height="20" rx="2" fill="#d8b4fe" /><rect x="238" y="68" width="16" height="20" rx="2" fill="#5eead4" />
</g>
</svg>
<div class="sc-card-sub" style="font-size: 0.9rem">Many small ranges average out better than one range per server.</div>
</div>
<div v-click="2" class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(244,193,74,0.45)">
<div class="text-xs uppercase tracking-widest gold font-bold">2 · Failure load is spread</div>
<svg viewBox="0 0 260 96" class="sc-svg mt-2">
<text x="0" y="12" fill="#f87171" style="font-size: 10.5px" font-weight="700">S2 FAILS</text>
<g style="font-size: 11px" font-weight="800" class="sc-mono">
<rect x="0" y="22" width="62" height="22" rx="7" fill="rgba(248,113,113,0.12)" stroke="#f87171" stroke-dasharray="4 3" /><text x="31" y="37" text-anchor="middle" fill="#fecaca">S2 @50</text>
<rect x="0" y="48" width="62" height="22" rx="7" fill="rgba(248,113,113,0.12)" stroke="#f87171" stroke-dasharray="4 3" /><text x="31" y="63" text-anchor="middle" fill="#fecaca">S2 @80</text>
<rect x="0" y="74" width="62" height="22" rx="7" fill="rgba(248,113,113,0.12)" stroke="#f87171" stroke-dasharray="4 3" /><text x="31" y="89" text-anchor="middle" fill="#fecaca">S2 @160</text>
</g>
<ScArrow :x1="66" :y1="33" :x2="166" :y2="33" color="#f4c14a" :width="2" />
<ScArrow :x1="66" :y1="59" :x2="166" :y2="59" color="#f4c14a" :width="2" />
<ScArrow :x1="66" :y1="85" :x2="166" :y2="85" color="#f4c14a" :width="2" />
<rect x="170" y="22" width="90" height="74" rx="10" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.5" />
<text x="215" y="55" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">different</text>
<text x="215" y="71" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">neighbors</text>
</svg>
<div class="sc-card-sub" style="font-size: 0.9rem">A failed server's ranges are taken by multiple neighbors, not one.</div>
</div>
<div v-click="3" class="sc-card" style="padding: 0.7rem 0.85rem; border-color: rgba(52,211,153,0.45)">
<div class="text-xs uppercase tracking-widest font-bold" style="color: #a7f3d0">3 · Capacity weighting</div>
<svg viewBox="0 0 260 96" class="sc-svg mt-2">
<text x="0" y="12" fill="#93a6bd" style="font-size: 10.5px" font-weight="700">MORE POWERFUL SERVER</text>
<g fill="#34d399" fill-opacity="0.6" stroke="#34d399" stroke-width="1.4">
<circle cx="14" cy="32" r="9" /><circle cx="42" cy="32" r="9" /><circle cx="70" cy="32" r="9" /><circle cx="98" cy="32" r="9" /><circle cx="126" cy="32" r="9" /><circle cx="154" cy="32" r="9" /><circle cx="182" cy="32" r="9" />
</g>
<text x="0" y="68" fill="#93a6bd" style="font-size: 10.5px" font-weight="700">SMALLER SERVER</text>
<g fill="#7dd3fc" fill-opacity="0.6" stroke="#7dd3fc" stroke-width="1.4">
<circle cx="14" cy="86" r="9" /><circle cx="42" cy="86" r="9" /><circle cx="70" cy="86" r="9" />
</g>
<text x="260" y="36" text-anchor="end" fill="#a7f3d0" style="font-size: 11px" font-weight="700">larger share</text>
<text x="260" y="90" text-anchor="end" fill="#bae6fd" style="font-size: 11px" font-weight="700">smaller share</text>
</svg>
<div class="sc-card-sub" style="font-size: 0.9rem">More powerful servers can receive more vnodes and a larger expected share.</div>
</div>
</div>

<div class="sc-grid-2 mt-2" style="gap: 0.8rem">
<div v-click="4" class="sc-card" style="padding: 0.6rem 0.9rem; border-color: rgba(248,113,113,0.45); background: rgba(248,113,113,0.07)">
<div class="text-xs uppercase tracking-widest font-bold" style="color: #fecaca">Trade-off</div>
<div class="text-sm font-semibold mt-1" style="color: var(--sc-ink)">More metadata, and more work during membership changes.</div>
</div>
<div v-click="5" class="sc-card" style="padding: 0.6rem 0.9rem; border-color: rgba(244,193,74,0.5); background: rgba(244,193,74,0.07)">
<div class="text-xs uppercase tracking-widest gold font-bold">Practical starting point</div>
<div class="text-sm font-semibold mt-1" style="color: var(--sc-ink)">Tens to a few hundred vnodes per server, then measure the real distribution.</div>
</div>
</div>

<div v-click="6" class="sc-chips mt-2" style="justify-content: center">
<span class="sc-chip gold" style="font-size: 0.95rem">Better balance statistically, not guaranteed equal load</span>
</div>

<!--
<div dir="rtl">

چرا Virtual Nodeها کمک می‌کنن؟ سه تا مزیت اصلی دارن.

مزیت اول: میانگین‌گیری بهتر. وقتی هر سرور فقط یک بازه‌ی بزرگ داره، شانس نابرابر بودنش زیاده. اما وقتی به‌جاش کلی بازه‌ی کوچیک داره، این بازه‌ها از نظر آماری بهتر همدیگه رو خنثی می‌کنن.

مزیت دوم: پخش شدن بار موقع خرابی. توی مثال قبلی، S2 که خراب می‌شد، همه‌ی بارش می‌افتاد روی یک همسایه. اما حالا S2 چند تا vnode داره، حوالی موقعیت‌های ۵۰ و ۸۰ و ۱۶۰. موقع خرابی، بازه‌های اطراف این موقعیت‌ها به همسایه‌های مختلف می‌رسن و بار بین چند سرور تقسیم می‌شه.

مزیت سوم: وزن‌دهی بر اساس ظرفیت. به سرورهای قوی‌تر vnode بیشتری می‌دیم تا سهم مورد انتظارشون از کلیدها بزرگ‌تر بشه.

اما بدون هزینه نیست. تعداد vnodeها که بالا بره، metadata بیشتری باید نگه داریم و موقع تغییر عضویت سرورها کار بیشتری لازمه. یک نقطه‌ی شروع عملی، چند ده تا تا چند صد vnode برای هر سرور هست، و بعد باید توزیع واقعی رو اندازه بگیرید.

و یک هشدار: vnodeها تعادل رو از نظر آماری بهتر می‌کنن، ولی تضمین نمی‌کنن که بار دقیقاً مساوی باشه.

</div>
-->

---
layout: default
class: sc
section: Implementation
---

<div class="sc-kicker">Under the Hood</div>

# Implementing the Ring

<svg viewBox="0 0 920 118" class="sc-svg">
<text x="0" y="12" fill="#93a6bd" style="font-size: 11.5px" font-weight="700" letter-spacing="1">SORTED ARRAY OF VNODE POSITIONS → PHYSICAL SERVER</text>
<g v-for="(v, i) in [
{ p: 10, id: 'S1-0', s: 'S1', c: '#5eead4' },
{ p: 30, id: 'S3-0', s: 'S3', c: '#d8b4fe' },
{ p: 50, id: 'S2-0', s: 'S2', c: '#f4c14a' },
{ p: 70, id: 'S1-1', s: 'S1', c: '#5eead4' },
{ p: 80, id: 'S2-1', s: 'S2', c: '#f4c14a' },
{ p: 90, id: 'S3-1', s: 'S3', c: '#d8b4fe' },
{ p: 120, id: 'S1-2', s: 'S1', c: '#5eead4' },
{ p: 140, id: 'S3-2', s: 'S3', c: '#d8b4fe' },
{ p: 160, id: 'S2-2', s: 'S2', c: '#f4c14a' },
]" :key="v.id">
<rect :x="4 + i * 101" y="22" width="92" height="56" rx="10" fill="rgba(21,35,56,0.92)" :stroke="v.c" stroke-width="1.8" />
<text :x="50 + i * 101" y="46" text-anchor="middle" fill="#eaf0f8" style="font-size: 18px" font-weight="800" class="sc-mono">{{ v.p }}</text>
<text :x="50 + i * 101" y="67" text-anchor="middle" :fill="v.c" style="font-size: 12px" font-weight="700" class="sc-mono">{{ v.id }} → {{ v.s }}</text>
</g>
<g v-click="1">
<rect x="402" y="20" width="96" height="60" rx="11" fill="none" stroke="#f4c14a" stroke-width="2.8" />
<text x="450" y="100" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">key hash 75: first position ≥ 75 is 80</text>
</g>
</svg>

<div class="sc-grid-2 mt-1" style="grid-template-columns: 1fr 1.05fr; gap: 0.9rem">
<div>
<ol class="steps">
<li v-click="2"><span class="n">1</span>Hash the key</li>
<li v-click="3"><span class="n">2</span>If the ring is empty, return an error</li>
<li v-click="4"><span class="n">3</span>Binary Search for the first position ≥ the key hash</li>
<li v-click="5"><span class="n">4</span>If none exists, wrap to the first array entry</li>
<li v-click="6"><span class="n">5</span>Route to the physical server at that position</li>
</ol>
<div v-click="7" class="sc-chips mt-2">
<span class="sc-chip teal" style="font-size: 0.78rem; padding: 0.2rem 0.65rem">Lookup: O(log V)</span>
<span class="sc-chip gold" style="font-size: 0.78rem; padding: 0.2rem 0.65rem">Add/remove a server with R vnodes: O(R log V)</span>
</div>
<div v-click="7" class="text-xs muted mt-1">V = vnodes on the ring, R = vnodes of one physical server</div>
</div>
<div class="flex flex-col gap-2">
<div v-click="8" class="sc-card" style="padding: 0.55rem 0.85rem">
<div class="text-xs uppercase tracking-widest gold font-bold">Hash collisions between vnodes</div>
<div class="text-sm font-semibold mt-1" style="color: var(--sc-ink)">Resolve deterministically. Example rule: keep the vnode whose server ID sorts first.</div>
</div>
<div v-click="9" class="sc-card" style="padding: 0.55rem 0.85rem">
<div class="text-xs uppercase tracking-widest teal font-bold">Choose the hash function</div>
<div class="text-sm font-semibold mt-1" style="color: var(--sc-ink)">Stable, well-distributed, non-cryptographic: MurmurHash, xxHash, CityHash. FNV-1a in the short example.</div>
</div>
<div v-click="10" class="sc-card" style="padding: 0.55rem 0.85rem; border-color: rgba(248,113,113,0.45); background: rgba(248,113,113,0.07)">
<div class="text-xs uppercase tracking-widest font-bold" style="color: #fecaca">Every routing client must agree</div>
<div class="text-sm font-semibold mt-1" style="color: var(--sc-ink)">Same server list and same hash function. Publish ring updates from one place so clients converge.</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

حالا ببینیم این حلقه رو چطور پیاده می‌کنیم. نسخه‌ی مفهومی‌ش خیلی ساده‌ست: یک آرایه‌ی مرتب‌شده از موقعیت vnodeها، به‌همراه یک نگاشت از هر موقعیت به سرور فیزیکی‌ش.

مراحل جست‌وجو: اول کلید رو hash می‌کنیم. اگه حلقه خالی باشه، یک خطا برمی‌گردونیم. بعد با Binary Search، اولین موقعیتی رو پیدا می‌کنیم که بزرگ‌تر یا مساوی hash کلید باشه. اگه چنین موقعیتی نبود، یعنی از آخر آرایه گذشتیم، پس wrap می‌کنیم و می‌ریم سراغ اولین عضو آرایه. در نهایت درخواست رو به سرور فیزیکی اون موقعیت می‌فرستیم. مثلاً برای hash برابر ۷۵، اولین موقعیت بزرگ‌تر یا مساوی ۸۰ هست که مال S2 هست.

پیچیدگی: جست‌وجو از مرتبه‌ی O از log V هست، که V تعداد vnodeهای روی حلقه‌ست. اضافه یا حذف کردن یک سرور فیزیکی با R تا vnode هم از مرتبه‌ی O از R ضرب در log V هست.

چند تا نکته‌ی درستی. اول، برخورد hash بین vnodeها باید قطعی حل بشه؛ مثلاً توی مثال ما، vnode‌ای رو نگه می‌داریم که شناسه‌ی سرورش در ترتیب مرتب‌سازی زودتر میاد. دوم، تابع hash باید پایدار و خوش‌توزیع باشه و لازم نیست cryptographic باشه؛ مثل MurmurHash، xxHash و CityHash. توی مثال کوتاه ما FNV-1a استفاده شده.

و نکته‌ی آخر که خیلی مهمه: همه‌ی کلاینت‌هایی که مسیریابی می‌کنن باید دقیقاً همون لیست سرورها و همون تابع hash رو داشته باشن، وگرنه به نتیجه‌های متفاوت می‌رسن. معمولاً تغییرات حلقه از یک نقطه منتشر می‌شه تا کلاینت‌ها همگرا بشن.

</div>
-->

---
layout: default
class: sc
section: Replication
---

<div class="sc-kicker">Placement on the Ring</div>

# Replication on the Ring

<div class="sc-lead">Pick the Primary, then keep walking clockwise for <b>Replicas</b> on distinct physical servers.</div>

<svg viewBox="0 0 920 205" class="sc-svg">
<ScArrow :x1="28" :y1="112" :x2="906" :y2="112" color="#3a4d68" :width="2.4" />
<text x="906" y="94" text-anchor="end" fill="#6d829b" style="font-size: 11.5px" font-weight="700" letter-spacing="1">CLOCKWISE ↻</text>
<g v-for="v in [
{ p: 10, id: 'S1-0', s: 'S1', c: '#5eead4' },
{ p: 30, id: 'S3-0', s: 'S3', c: '#d8b4fe' },
{ p: 50, id: 'S2-0', s: 'S2', c: '#f4c14a' },
{ p: 70, id: 'S1-1', s: 'S1', c: '#5eead4' },
{ p: 80, id: 'S2-1', s: 'S2', c: '#f4c14a' },
{ p: 90, id: 'S3-1', s: 'S3', c: '#d8b4fe' },
{ p: 120, id: 'S1-2', s: 'S1', c: '#5eead4' },
{ p: 140, id: 'S3-2', s: 'S3', c: '#d8b4fe' },
{ p: 160, id: 'S2-2', s: 'S2', c: '#f4c14a' },
]" :key="v.id">
<g :opacity="[80, 90, 120].includes(v.p) ? 1 : 0.4">
<circle :cx="40 + 5 * v.p" cy="112" r="14" fill="#0a141f" :stroke="v.c" stroke-width="2.4" />
<circle :cx="40 + 5 * v.p" cy="112" r="12" :fill="v.c" fill-opacity="0.2" />
<text :x="40 + 5 * v.p" y="116.5" text-anchor="middle" :fill="v.c" style="font-size: 12px" font-weight="800">{{ v.s }}</text>
<text :x="40 + 5 * v.p" y="146" text-anchor="middle" :fill="v.c" style="font-size: 12.5px" font-weight="700" class="sc-mono">{{ v.id }}</text>
<text :x="40 + 5 * v.p" y="164" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" class="sc-mono">{{ v.p }}</text>
</g>
</g>
<rect x="391" y="30" width="48" height="22" rx="7" fill="rgba(234,240,248,0.1)" stroke="#eaf0f8" stroke-width="1.4" />
<text x="415" y="45.5" text-anchor="middle" fill="#eaf0f8" style="font-size: 12.5px" font-weight="700" class="sc-mono">key 75</text>
<g v-click="1">
<ScArrow :points="[[415,54],[415,74],[438,80],[440,96]]" color="#eaf0f8" :width="2.2" flow />
<circle cx="440" cy="184" r="11" fill="#f4c14a" /><text x="440" y="188.5" text-anchor="middle" fill="#0a141f" style="font-size: 12px" font-weight="800">P</text>
</g>
<g v-click="2">
<ScArrow :points="[[448,97],[452,70],[482,70],[486,97]]" color="#f4c14a" :width="2.2" />
<circle cx="490" cy="184" r="11" fill="#d8b4fe" /><text x="490" y="188.5" text-anchor="middle" fill="#0a141f" style="font-size: 11px" font-weight="800">R1</text>
</g>
<g v-click="3">
<ScArrow :points="[[496,97],[500,70],[632,70],[636,97]]" color="#d8b4fe" :width="2.2" />
<circle cx="640" cy="184" r="11" fill="#5eead4" /><text x="640" y="188.5" text-anchor="middle" fill="#0a141f" style="font-size: 11px" font-weight="800">R2</text>
</g>
</svg>

<div class="sc-grid-3 mt-2" style="gap: 0.7rem">
<div v-click="1" class="sc-card" style="padding: 0.5rem 0.8rem; border-color: rgba(244,193,74,0.5)">
<div class="text-xs uppercase tracking-widest gold font-bold">Primary</div>
<div class="mt-1 flex items-center gap-2" style="font-size: 0.95rem; color: var(--sc-ink); font-weight: 600"><span class="mono">S2-1 at 80</span><span class="muted">→</span><span class="srv s2">S2</span></div>
</div>
<div v-click="2" class="sc-card" style="padding: 0.5rem 0.8rem; border-color: rgba(216,180,254,0.5)">
<div class="text-xs uppercase tracking-widest font-bold" style="color: #e9d5ff">Replica 1</div>
<div class="mt-1 flex items-center gap-2" style="font-size: 0.95rem; color: var(--sc-ink); font-weight: 600"><span class="mono">S3-1 at 90</span><span class="muted">→</span><span class="srv s3">S3</span></div>
</div>
<div v-click="3" class="sc-card" style="padding: 0.5rem 0.8rem; border-color: rgba(94,234,212,0.5)">
<div class="text-xs uppercase tracking-widest teal font-bold">Replica 2</div>
<div class="mt-1 flex items-center gap-2" style="font-size: 0.95rem; color: var(--sc-ink); font-weight: 600"><span class="mono">S1-2 at 120</span><span class="muted">→</span><span class="srv s1">S1</span></div>
</div>
</div>

<div class="sc-grid-2 mt-2" style="gap: 0.7rem">
<div v-click="4" class="sc-card" style="padding: 0.5rem 0.85rem">
<div class="text-xs uppercase tracking-widest gold font-bold">Keep physical servers distinct</div>
<div class="text-sm font-semibold mt-1" style="color: var(--sc-ink)">Skip any vnode whose physical server is already selected. Spread replicas across racks or availability zones.</div>
</div>
<div v-click="5" class="sc-card" style="padding: 0.5rem 0.85rem; border-color: rgba(248,113,113,0.45); background: rgba(248,113,113,0.07)">
<div class="text-xs uppercase tracking-widest font-bold" style="color: #fecaca">The ring only chooses placement</div>
<div class="text-sm font-semibold mt-1" style="color: var(--sc-ink)">Separate mechanisms copy data, define write success, and repair missing replicas.</div>
</div>
</div>

<!--
<div dir="rtl">

حالا ببینیم Consistent Hashing چطور به replication مربوط می‌شه. روش اینه که اول Primary یعنی مالک اصلی کلید رو پیدا می‌کنیم، و بعد برای Replicaها همین‌طور ساعت‌گرد ادامه می‌دیم، با این شرط که هر Replica روی یک سرور فیزیکی متفاوت باشه.

مثال کلید ۷۵ رو ببینید. اولین vnode بعد از ۷۵، S2-1 روی ۸۰ هست. پس Primary سرور S2 می‌شه. ادامه می‌دیم؛ vnode بعدی S3-1 روی ۹۰ هست، پس Replica اول روی S3 قرار می‌گیره. بعدش S1-2 روی ۱۲۰ هست، پس Replica دوم روی S1 می‌شه.

چرا باید سرور فیزیکی‌های متفاوت انتخاب کنیم؟ چون وقتی یک سرور فیزیکی چند vnode داره، ممکنه موقع قدم زدن روی حلقه، به vnodeای برسیم که مال سروری هست که قبلاً انتخابش کردیم. اگه اون رو هم بشماریم، دو تا کپی روی یک ماشین می‌افتن و با خرابی همون یک ماشین، هر دو از دست می‌رن. پس چنین vnodeای رو رد می‌کنیم. برای اینکه یک خرابی همه‌ی کپی‌ها رو نبره، می‌شه Replicaها رو بین rackها یا availability zoneها هم پخش کرد.

و یک تفکیک مهم: حلقه فقط تصمیم می‌گیره کپی‌ها کجا باید باشن. کپی کردن واقعی داده، تعریف اینکه یک write کی موفق حساب می‌شه، و ترمیم Replicaهایی که گم شدن، همه مکانیزم‌های جداگانه‌ای هستن. یعنی «کجا» با «چطور مدیریت کنیم» فرق داره.

</div>
-->

---
layout: default
class: sc
section: Choosing
---

<div class="sc-kicker">Pick the Simplest Fit</div>

# Choosing a Routing Strategy

<div class="sc-card mt-1" style="padding: 0.5rem 0.9rem">
<table class="sc-table" style="font-size: 0.95rem">
<thead>
<tr>
<th style="width: 24%">Strategy</th>
<th style="width: 40%">How it routes</th>
<th>Good fit</th>
</tr>
</thead>
<tbody>
<tr v-click="1">
<td><span class="sc-chip gold" style="font-size: 0.85rem; padding: 0.14rem 0.65rem">Consistent Hashing ring</span></td>
<td style="font-weight: 500">First server clockwise from the key</td>
<td style="font-weight: 500">Caches, storage shards, stateful routing</td>
</tr>
<tr v-click="2">
<td><span class="sc-chip teal" style="font-size: 0.85rem; padding: 0.14rem 0.65rem">Rendezvous Hashing</span></td>
<td style="font-weight: 500">Score each server for the key, choose the highest</td>
<td style="font-weight: 500">Small-to-medium server sets, no ring to maintain</td>
</tr>
<tr v-click="3">
<td><span class="sc-chip" style="font-size: 0.85rem; padding: 0.14rem 0.65rem; border-color: rgba(216,180,254,0.5); color: #e9d5ff">Fixed Partitions</span></td>
<td style="font-weight: 500">Hash key to a fixed logical partition, then map partitions to servers</td>
<td style="font-weight: 500">Logs, queues, and databases that move whole partitions</td>
</tr>
<tr v-click="4">
<td><span class="sc-chip good" style="font-size: 0.85rem; padding: 0.14rem 0.65rem">Plain load balancing</span></td>
<td style="font-weight: 500">Any healthy server</td>
<td style="font-weight: 500">Stateless services where any server can handle a request</td>
</tr>
</tbody>
</table>
</div>

<div v-click="5" class="sc-card mt-2" style="padding: 0.65rem 1rem; border-color: rgba(216,180,254,0.45); background: rgba(216,180,254,0.06)">
<div class="text-xs uppercase tracking-widest font-bold" style="color: #e9d5ff">Fixed Partitions: partition count stays fixed</div>
<div class="flex items-center gap-2 mt-2 flex-wrap" style="font-size: 0.95rem; color: var(--sc-ink); font-weight: 600">
<span class="keyc">key</span><span class="muted">→</span>
<span class="formula">hash(key) % partition count</span><span class="muted">→</span>
<span class="keyc">partition</span><span class="muted">→</span>
<span class="keyc">server</span>
<span class="muted" style="font-weight: 500; margin-left: 0.6rem">Only the partition-to-server assignment changes.</span>
</div>
</div>

<div v-click="6" class="sc-chips mt-1" style="justify-content: center">
<span class="sc-chip gold" style="font-size: 0.95rem; padding: 0.25rem 0.9rem">Consistent Hashing is not universal. Choose the simplest approach that fits.</span>
</div>

<!--
<div dir="rtl">

قبل از اینکه جمع‌بندی کنیم، یک نکته‌ی مهم: Consistent Hashing جواب همه‌ی مسئله‌ها نیست. بسته به نوع سیستم، گزینه‌های ساده‌تری هم وجود داره.

اولی همین حلقه‌ی Consistent Hashing هست: از کلید، ساعت‌گرد اولین سرور رو پیدا می‌کنیم. برای cacheها، shardهای storage و مسیریابی stateful مناسبه.

دومی Rendezvous Hashing هست: برای هر کلید، به هر سرور یک امتیاز می‌دیم و سروری که بالاترین امتیاز رو داره انتخاب می‌شه. برای مجموعه‌های کوچیک تا متوسط سرور مناسبه و هیچ حلقه‌ای هم برای نگه‌داری وجود نداره.

سومی Fixed Partitions هست: کلید رو به یک partition منطقی ثابت hash می‌کنیم، و بعد partitionها رو به سرورها نگاشت می‌کنیم. این برای logها، queueها و دیتابیس‌هایی که کل partition رو جابه‌جا می‌کنن مفیده. یک نکته‌ی جالب: وقتی تعداد partitionها ثابت می‌مونه، می‌شه حتی از modulo هم برای نگاشت کلید به partition استفاده کرد، و فقط نگاشت partition به سرور تغییر می‌کنه.

و آخری، load balancing ساده: هر سرور سالمی می‌تونه درخواست رو بگیره. برای سرویس‌های stateless که هر سرور می‌تونه هر درخواستی رو پردازش کنه، همین کافیه.

پس هدف اینه که ساده‌ترین روشی رو انتخاب کنید که با نیازتون جور باشه، نه اینکه Consistent Hashing رو همه‌جا استفاده کنید.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Summary and Exercise</div>

# The Mental Model

<div class="flex items-center gap-5 mt-1">
<div style="flex: 0 0 34%; min-width: 0">
<svg viewBox="0 0 330 290" class="sc-svg">
<ScRing :cx="165" :cy="145" :r="92" :ticks="[]" center="key → first" centerSub="server clockwise" :centerSize="14">
<ScRingNode :pos="100" label="S0" sub="" color="#7dd3fc" :size="13" :textSize="11" />
<ScRingNode :pos="300" label="S1" sub="" color="#5eead4" :size="13" :textSize="11" />
<ScRingNode :pos="500" label="S2" sub="" color="#f4c14a" :size="13" :textSize="11" />
<ScRingNode :pos="700" label="S3" sub="" color="#d8b4fe" :size="13" :textSize="11" />
<ScRingNode :pos="900" label="S4" sub="" color="#fb923c" :size="13" :textSize="11" />
<ScRingArc :from="360" :to="500" color="#eaf0f8" :width="3.5" arrow :gapEnd="15" dashed />
<ScRingNode kind="key" :pos="360" label="" color="#eaf0f8" />
</ScRing>
</svg>
</div>
<div style="flex: 1" class="flex flex-col gap-1.5">
<div v-click="1" class="sc-card" style="padding: 0.45rem 0.85rem"><span class="text-sm font-bold gold">Modulo Hashing</span><span class="text-sm" style="color: var(--sc-ink)"> can move many keys when the server count changes.</span></div>
<div v-click="2" class="sc-card" style="padding: 0.45rem 0.85rem"><span class="text-sm font-bold teal">Hash Ring</span><span class="text-sm" style="color: var(--sc-ink)"> assigns each key to the first server clockwise.</span></div>
<div v-click="3" class="sc-card" style="padding: 0.45rem 0.85rem"><span class="text-sm font-bold" style="color: #a7f3d0">Join or leave</span><span class="text-sm" style="color: var(--sc-ink)"> changes only a limited range of ownership.</span></div>
<div v-click="4" class="sc-card" style="padding: 0.45rem 0.85rem"><span class="text-sm font-bold" style="color: #e9d5ff">Virtual Nodes</span><span class="text-sm" style="color: var(--sc-ink)"> improve balance and spread failure load, at a metadata and update cost.</span></div>
<div v-click="5" class="sc-card" style="padding: 0.45rem 0.85rem; border-color: rgba(248,113,113,0.45); background: rgba(248,113,113,0.07)"><span class="text-sm font-bold" style="color: #fecaca">Placement alone</span><span class="text-sm" style="color: var(--sc-ink)"> does not transfer data, replicate it, or guarantee durability.</span></div>
</div>
</div>

<div v-click="6" class="sc-card mt-2" style="padding: 0.7rem 1.1rem; border-color: rgba(244,193,74,0.58); background: rgba(244,193,74,0.1)">
<div class="text-xs uppercase tracking-widest gold font-bold">Exercise</div>
<div class="mt-1 text-lg leading-snug font-bold" style="color: var(--sc-ink)">
Draw a ring with four or five servers and a handful of keys. Add a server, then remove one. Trace which keys change owners.
</div>
</div>

<!--
<div dir="rtl">

بیاید مدل ذهنی این جلسه رو مرور کنیم.

اول: Modulo Hashing ساده‌ست، ولی وقتی تعداد سرورها عوض بشه، می‌تونه تعداد زیادی از کلیدها رو جابه‌جا کنه، و توی cache این یعنی missهای پشت‌سرهم.

دوم: توی Hash Ring، سرورها و کلیدها توی یک فضای hash قرار می‌گیرن و هر کلید به اولین سرور ساعت‌گرد می‌رسه.

سوم: اضافه یا حذف کردن یک سرور، فقط یک بازه‌ی محدود از مالکیت رو عوض می‌کنه، نه کل نگاشت رو.

چهارم: Virtual Nodeها تعادل رو بهتر می‌کنن و بار خرابی رو پخش می‌کنن، ولی هزینه‌ی metadata و کار اضافه موقع به‌روزرسانی عضویت دارن.

و پنجم: خود تصمیم placement، داده رو منتقل نمی‌کنه، replication انجام نمی‌ده و دوام و durability رو تضمین نمی‌کنه.

برای تمرین، روی کاغذ یک حلقه بکشید با چهار یا پنج سرور و چند تا کلید. بعد یک سرور اضافه کنید، و بعد یکی رو حذف کنید و ببینید کدوم کلیدها مالکشون عوض می‌شه. اگه این مسیر رو با دست دنبال کنید، مفهوم Consistent Hashing برای همیشه توی ذهنتون می‌مونه.

ممنون که تا پایان جلسه‌ی هشتم همراه بودید.

</div>
-->
