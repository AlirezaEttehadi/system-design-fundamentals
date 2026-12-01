---
theme: default
title: Checksums
info: |
  Checksums — System Design Fundamentals, Session 16.
  A Persian-narrated educational video covering silent data corruption,
  how checksums work, simple sums and parity limits, the Internet checksum,
  CRC, end-to-end verification, cryptographic hashes vs CRC, threat-model
  choice, checksum granularity, HDFS and ZFS, databases and object storage,
  scrubbing, failure response, Merkle trees, and content hashes.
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
  ogTitle: Checksums
  ogDescription: Detecting silent data corruption
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 16</div>
<h1 style="font-size: 3.2rem; line-height: 1.04">Checksums</h1>
<div class="mt-3 text-xl muted leading-snug">Detecting silent data corruption</div>
<div class="mt-5 flex flex-col gap-2.5 text-sm">
<div class="flex items-center gap-2.5">
<span class="sc-chip teal" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">Detect</span>
<span style="color: #d5e0ee">Changes across networks, storage, and replicas</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip gold" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">Compare</span>
<span style="color: #d5e0ee">Recompute and match against the expected value</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip bad" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">Detection ≠ recovery</span>
<span style="color: #d5e0ee">A mismatch finds damage; repair needs another path</span>
</div>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 480 340" class="sc-svg">
<g class="sc-in" style="--d:.1s">
<rect x="16" y="40" width="120" height="88" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
<text x="76" y="78" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">Producer</text>
<text x="76" y="102" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="600">writes bytes</text>
</g>

<g class="sc-in" style="--d:.22s">
<!-- data block traveling -->
<rect x="168" y="52" width="144" height="64" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="1.8" />
<text x="196" y="78" fill="#fde68a" style="font-size: 13px" font-weight="700" class="sc-mono">1011 0</text>
<text x="258" y="78" fill="#fb7185" style="font-size: 13px" font-weight="800" class="sc-mono">1</text>
<text x="270" y="78" fill="#fde68a" style="font-size: 13px" font-weight="700" class="sc-mono">010</text>
<text x="240" y="100" text-anchor="middle" fill="#fb7185" style="font-size: 11px" font-weight="700">1 bit flipped</text>
<ScArrow :x1="142" :y1="84" :x2="162" :y2="84" color="#93a6bd" :width="2.2" />
<ScArrow :x1="318" :y1="84" :x2="338" :y2="84" color="#93a6bd" :width="2.2" />
</g>

<g class="sc-in" style="--d:.34s">
<rect x="344" y="40" width="120" height="88" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" />
<text x="404" y="78" text-anchor="middle" fill="#fecaca" style="font-size: 15px" font-weight="800">Consumer</text>
<text x="404" y="102" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="600">altered bytes</text>
</g>

<g class="sc-in" style="--d:.48s">
<rect x="40" y="180" width="400" height="120" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.6" />
<text x="240" y="222" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700" letter-spacing="1.1">WITHOUT A CHECK</text>
<text x="240" y="258" text-anchor="middle" fill="#d5e0ee" style="font-size: 15px" font-weight="600">Corruption can travel silently across the path</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام و خوش اومدید به جلسه‌ی شانزدهم از مجموعه‌ی ⁨System Design Fundamentals⁩. توی این ویدیو می‌خواهیم درباره‌ی ⁨Checksum⁩ها حرف بزنیم؛ یعنی همان مقدارهای کوچکی که کمک می‌کنند بفهمیم داده‌ای که می‌خوانیم همان بایت‌هایی است که نوشته شده بود یا نه.

انتظاری که معمولاً داریم این است که وقتی یک بلوک داده از تولیدکننده به مصرف‌کننده می‌رسد، همان بایت‌ها سالم برسند. ولی در مسیر شبکه، حافظه‌ی میانی، دیسک و کپی‌های تکراری، بایت‌ها ممکن است بی‌صدا عوض شوند؛ بدون این‌که سیستم فوراً ⁨Crash⁩ کند یا خطای واضحی نشان بدهد. به این اتفاق معمولاً می‌گوییم ⁨Silent Data Corruption⁩.

روی اسلاید یک بیت در میانه‌ی مسیر عوض شده و مصرف‌کننده همان دادهٔ آسیب‌دیده را می‌گیرد. پیام مهم پایین اسلاید را هم جدی بگیرید: تشخیص فساد با تعمیر یکی نیست. ⁨Checksum⁩ به شما می‌گوید چیزی اشتباه است؛ برای درست‌کردنش معمولاً به ارسال مجدد، ⁨Replica⁩ی سالم، یا سازوکار بازیابی دیگری نیاز دارید.

در ادامه اول می‌بینیم فساد کجا رخ می‌دهد، بعد خودِ ایده‌ی ⁨Checksum⁩، محدودیت جمع ساده و ⁨Parity⁩، ⁨Internet Checksum⁩، ⁨CRC⁩، تفاوتش با ⁨Hash⁩ رمزنگاری‌شده، انتخاب بر اساس مدل تهدید، دانه‌بندی چک، مثال‌هایی مثل ⁨HDFS⁩ و ⁨ZFS⁩، ⁨Scrubbing⁩، پاسخ به شکست تأیید، و در نهایت ⁨Merkle Tree⁩ و ⁨Content Hash⁩. بیایید از محل‌های تغییر داده شروع کنیم.

</div>
-->

---
layout: default
class: sc
section: Failure Modes
---

<div class="sc-kicker">Corruption Paths</div>

# Where Can Data Change?

<div class="sc-lead"><b>Corruption can be silent</b> — the system keeps running on incorrect bytes.</div>

<svg viewBox="0 0 920 268" class="sc-svg mt-1">
<!-- path line -->
<g class="sc-in" style="--d:.06s">
<line x1="60" y1="118" x2="860" y2="118" stroke="#2a3f5c" stroke-width="3" stroke-dasharray="8 6" />
<text x="60" y="42" fill="#93a6bd" style="font-size: 12px" font-weight="700" letter-spacing="1">NETWORK → ROUTER → STORAGE → WRITE PATH</text>
</g>

<g class="sc-in" style="--d:.14s">
<rect x="40" y="78" width="170" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
<text x="125" y="112" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="800">Electrical noise</text>
<text x="125" y="138" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="600">on the wire</text>
</g>

<g class="sc-in" style="--d:.24s">
<rect x="260" y="78" width="170" height="80" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" />
<text x="345" y="112" text-anchor="middle" fill="#fecaca" style="font-size: 16px" font-weight="800">Router memory</text>
<text x="345" y="138" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="600">bit flip in RAM</text>
</g>

<g class="sc-in" style="--d:.34s">
<rect x="480" y="78" width="170" height="80" rx="14" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="2" />
<text x="565" y="112" text-anchor="middle" fill="#e9d5ff" style="font-size: 16px" font-weight="800">Bit rot</text>
<text x="565" y="138" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="600">media decay</text>
</g>

<g class="sc-in" style="--d:.44s">
<rect x="700" y="78" width="180" height="80" rx="14" fill="rgba(251,146,60,0.12)" stroke="#fb923c" stroke-width="2" />
<text x="790" y="112" text-anchor="middle" fill="#fdba74" style="font-size: 15px" font-weight="800">Misdirected writes</text>
<text x="790" y="138" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="600">wrong location</text>
</g>

<g class="sc-in" style="--d:.56s">
<rect x="120" y="198" width="680" height="52" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.6" />
<text x="460" y="230" text-anchor="middle" fill="#fecaca" style="font-size: 17px" font-weight="700">No crash required — wrong bytes can keep flowing</text>
</g>
</svg>

<!--
<div dir="rtl">

این چهار نقطه فقط چند مثال از محل‌هایی هستند که داده می‌تواند عوض شود. اول ⁨Electrical Noise⁩ روی مسیر شبکه: نویز الکتریکی می‌تواند بیت‌ها را در انتقال تغییر بدهد.

دوم حافظه‌ی روتر. بسته‌ای که روی لینک سالم بوده، داخل ⁨RAM⁩ روتر ممکن است یک بیتش برگردد و بعد همان دادهٔ خراب با حفاظت تازه‌ی لینک بعدی دوباره ارسال شود. این سناریو را بعداً جداگانه هم می‌بینیم.

سوم ⁨Bit Rot⁩؛ یعنی فساد تدریجی روی رسانه‌ی ذخیره‌سازی. داده‌ای که ماه‌ها خوانده نشده ممکن است بی‌صدا خراب شود.

و چهارم ⁨Misdirected Writes⁩؛ وقتی نوشتن روی محل اشتباه انجام شود و بعداً بلوک نادرست برگردد. نکته‌ی مشترک همه‌ی این‌ها این است که فساد می‌تواند خاموش باشد: سیستم کرش نمی‌کند، لاگ واضحی هم نمی‌دهد، و سرویس‌ها ممکن است بایت‌های اشتباه را مثل داده‌ی معتبر مصرف کنند. برای همین به سازوکار تشخیص نیاز داریم.

</div>
-->

---
layout: default
class: sc
section: How It Works
---

<div class="sc-kicker">Core Mechanism</div>

# How a Checksum Works

<div class="sc-lead"><b>Compute → Store or transmit → Recompute → Compare</b></div>

<svg viewBox="0 0 920 268" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="40" width="150" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="95" y="70" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">Data</text>
<text x="95" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">block</text>
<ScArrow :x1="178" :y1="75" :x2="214" :y2="75" color="#f4c14a" :width="2.2" flow />
<rect x="220" y="40" width="150" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="1.8" />
<text x="295" y="70" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Compute</text>
<text x="295" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">fixed-size value</text>
</g>

<g class="sc-in" style="--d:.2s">
<ScArrow :x1="378" :y1="75" :x2="414" :y2="75" color="#93a6bd" :width="2.2" />
<!-- traveling pair -->
<rect x="420" y="28" width="180" height="94" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.6" />
<text x="510" y="56" text-anchor="middle" fill="#93a6bd" style="font-size: 11px" font-weight="700" letter-spacing="1">TRAVEL TOGETHER</text>
<rect x="438" y="70" width="70" height="36" rx="8" fill="rgba(125,211,252,0.15)" stroke="#7dd3fc" stroke-width="1.4" />
<text x="473" y="93" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">Data</text>
<rect x="522" y="70" width="60" height="36" rx="8" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" stroke-width="1.4" />
<text x="552" y="93" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">Σ</text>
</g>

<g class="sc-in" style="--d:.32s">
<ScArrow :x1="608" :y1="75" :x2="644" :y2="75" color="#93a6bd" :width="2.2" />
<rect x="650" y="40" width="150" height="70" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="725" y="70" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Recompute</text>
<text x="725" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">&amp; compare</text>
</g>

<!-- branches -->
<g class="sc-in" style="--d:.46s">
<ScArrow :x1="700" :y1="118" :x2="560" :y2="168" color="#34d399" :width="2" />
<rect x="360" y="170" width="280" height="72" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="1.8" />
<text x="500" y="200" text-anchor="middle" fill="#a7f3d0" style="font-size: 16px" font-weight="800">Match: likely intact</text>
<text x="500" y="224" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">not a mathematical certainty</text>
</g>

<g class="sc-in" style="--d:.58s">
<ScArrow :x1="750" :y1="118" :x2="820" :y2="168" color="#fb7185" :width="2" />
<rect x="680" y="170" width="220" height="72" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.8" />
<text x="790" y="200" text-anchor="middle" fill="#fecaca" style="font-size: 15px" font-weight="800">Mismatch</text>
<text x="790" y="224" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">reject · retry · replica</text>
</g>
</svg>

<!--
<div dir="rtl">

ایده‌ی کار خیلی ساده است. نویسنده یا فرستنده از روی داده یک مقدار با اندازه‌ی ثابت حساب می‌کند؛ بعد آن مقدار را کنار داده ذخیره می‌کند یا همراهش می‌فرستد. خواننده یا گیرنده دوباره همان محاسبه را روی داده‌ی دریافتی انجام می‌دهد و نتیجه را با مقدار ذخیره‌شده یا ارسالی مقایسه می‌کند.

اگر برابر بودند، داده با احتمال بالا سالم است. اگر نبودند، داده در مسیر یا در ذخیره‌سازی عوض شده؛ پس باید ردش کنید، دوباره بفرستید، یا از یک ⁨Replica⁩ی دیگر بخوانید.

کلمه‌ی «با احتمال بالا» را جدی بگیرید. چون خروجی اندازه‌ی ثابتی دارد، از نظر ریاضی ممکن است دو ورودی متفاوت به یک ⁨Checksum⁩ برسند. پس تطبیق یعنی «احتمالاً سالم»، نه «قطعاً و برای همیشه یکسان». در اسلاید بعد دقیقاً همین تفکیک تشخیص و تعمیر را باز می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: How It Works
---

<div class="sc-kicker">Limits</div>

# Detection Is Not Repair

<div class="sc-lead">A checksum finds damage; recovery needs another good copy or path.</div>

<svg viewBox="0 0 920 268" class="sc-svg mt-1">
<!-- collision -->
<g class="sc-in" style="--d:.1s">
<rect x="20" y="20" width="430" height="230" rx="16" fill="rgba(251,113,133,0.07)" stroke="#fb7185" stroke-width="1.8" />
<text x="235" y="52" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800" letter-spacing="1">COLLISION</text>

<rect x="48" y="74" width="150" height="56" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="123" y="108" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="700">Block A</text>
<rect x="48" y="150" width="150" height="56" rx="10" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="1.6" />
<text x="123" y="184" text-anchor="middle" fill="#e9d5ff" style="font-size: 14px" font-weight="700">Block B ≠ A</text>

<path d="M210 102 L280 134 L210 178" fill="none" stroke="#93a6bd" stroke-width="2" />
<rect x="286" y="112" width="140" height="56" rx="12" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2" />
<text x="356" y="146" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Same Σ</text>
</g>

<!-- recovery -->
<g class="sc-in" style="--d:.28s">
<rect x="470" y="20" width="430" height="230" rx="16" fill="rgba(52,211,153,0.07)" stroke="#34d399" stroke-width="1.8" />
<text x="685" y="52" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800" letter-spacing="1">RECOVERY PATH</text>

<rect x="500" y="86" width="140" height="64" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="1.8" />
<text x="570" y="114" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Healthy copy</text>
<text x="570" y="134" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">replica / backup</text>

<ScArrow :x1="650" :y1="118" :x2="720" :y2="118" color="#34d399" :width="2.4" flow />

<rect x="728" y="86" width="146" height="64" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="801" y="124" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Restore</text>

<text x="685" y="200" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="600">Retransmit · replica · backup</text>
<text x="685" y="226" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">ECC can correct certain errors</text>
</g>
</svg>

<!--
<div dir="rtl">

چون خروجی ⁨Checksum⁩ اندازه‌ی ثابتی دارد، فضای همه‌ی ورودی‌های ممکن خیلی بزرگ‌تر از فضای خروجی است. پس از نظر ریاضی ⁨Collision⁩ اجتناب‌ناپذیر است: دو بلوک متفاوت می‌توانند به یک مقدار برسند. طراحی خوب احتمال برخورد تصادفی را بسیار کوچک می‌کند، ولی صفر مطلق نیست.

نکته‌ی دوم این است که تشخیص با تعمیر فرق دارد. ⁨Checksum⁩ به شما می‌گوید داده مشکوک است. برای بازیابی معمولاً باید داده را دوباره بفرستید، از یک ⁨Replica⁩ی سالم بخوانید، یا از ⁨Backup⁩ استفاده کنید. خودِ مقدار چک به‌تنهایی داده را دوباره نمی‌سازد.

در پرانتز بگویم که ⁨ECC⁩ یا کدهای تصحیح خطا می‌توانند بعضی خطاهای خاص را بدون کپی جداگانه اصلاح کنند؛ ولی آن‌ها سازوکار متفاوتی هستند و نباید با یک ⁨Checksum⁩ تشخیصی ساده یکی فرض شوند. در اسلاید بعد می‌بینیم چرا حتی یک جمع بایتی ساده هم خیلی از تغییرها را از دست می‌دهد.

</div>
-->

---
layout: default
class: sc
section: Weak Checks
---

<div class="sc-kicker">Naive Sums</div>

# A Byte Sum Can Miss Changes

<div class="sc-lead">Addition is cheap — and blind to several real corruptions.</div>

<svg viewBox="0 0 920 268" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="24" y="16" width="872" height="48" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="48" y="46" fill="#93a6bd" style="font-size: 16px" font-weight="700" class="sc-mono">10 + 20 + 30 = 60</text>
<text x="860" y="46" text-anchor="end" fill="#93a6bd" style="font-size: 14px" font-weight="600">baseline</text>
</g>

<g class="sc-in" style="--d:.18s">
<rect x="24" y="76" width="872" height="48" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="1.6" />
<text x="48" y="106" fill="#a7f3d0" style="font-size: 16px" font-weight="700" class="sc-mono">10 + 21 + 30 = 61</text>
<text x="860" y="106" text-anchor="end" fill="#a7f3d0" style="font-size: 15px" font-weight="800">✓ detected</text>
</g>

<g class="sc-in" style="--d:.28s">
<rect x="24" y="136" width="872" height="48" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.6" />
<text x="48" y="166" fill="#fecaca" style="font-size: 16px" font-weight="700" class="sc-mono">30 + 20 + 10 = 60</text>
<text x="860" y="166" text-anchor="end" fill="#fecaca" style="font-size: 15px" font-weight="800">✗ missed · reorder</text>
</g>

<g class="sc-in" style="--d:.38s">
<rect x="24" y="196" width="872" height="48" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.6" />
<text x="48" y="226" fill="#fecaca" style="font-size: 16px" font-weight="700" class="sc-mono">11 + 19 + 30 = 60</text>
<text x="860" y="226" text-anchor="end" fill="#fecaca" style="font-size: 15px" font-weight="800">✗ missed · cancel</text>
</g>
</svg>

<div class="mt-2 text-center" style="font-size: 1.05rem; color: #93a6bd">
<span class="sc-chip" style="font-size: 0.9rem">Parity: one flip detected; two can be missed</span>
</div>

<!--
<div dir="rtl">

ساده‌ترین ایده‌ای که به ذهن می‌رسد جمع بایت‌هاست. اگر مجموع عوض شود، می‌فهمیم چیزی تغییر کرده. در ردیف دوم، یکی از بایت‌ها از بیست به بیست‌ویک می‌رود و مجموع شصت‌ویک می‌شود؛ پس تشخیص می‌دهیم.

ولی ردیف سوم ترتیب را عوض می‌کند: سی به‌علاوه‌ی بیست به‌علاوه‌ی ده هنوز شصت است. جمع نسبت به جابه‌جایی ترتیب کور است.

ردیف چهارم بدتر است: یکی یکی زیاد می‌شود و دیگری یکی کم؛ اثرها همدیگر را خنثی می‌کنند و مجموع دوباره شصت می‌ماند. پس دو تغییر واقعی می‌توانند کاملاً پنهان بمانند.

⁨Parity⁩ هم محدودیت مشابهی دارد: یک بیت برعکس‌شده را معمولاً می‌بیند، ولی دو بیت برعکس‌شده می‌توانند از چنگش در بروند. برای همین پروتکل‌ها و سیستم‌های جدی سراغ سازوکارهای قوی‌تری می‌روند. بعدی همان ⁨Internet Checksum⁩ است که هنوز بر پایه‌ی جمع کار می‌کند، ولی کمی دقیق‌تر طراحی شده.

</div>
-->

---
layout: default
class: sc
section: Internet Checksum
---

<div class="sc-kicker">IP · TCP · UDP</div>

# The Internet Checksum

<div class="sc-lead"><b>16-bit words → one's-complement sum → invert bits</b></div>

<svg viewBox="0 0 920 268" class="sc-svg mt-1">
<!-- IPv4 band -->
<g class="sc-in" style="--d:.1s">
<rect x="20" y="16" width="430" height="140" rx="16" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-width="1.8" />
<text x="40" y="44" fill="#fde68a" style="font-size: 13px" font-weight="800" letter-spacing="1">IPv4 · HEADER ONLY</text>
<rect x="40" y="62" width="280" height="70" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="180" y="92" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-weight="700">IPv4 header fields</text>
<text x="180" y="114" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">payload not covered here</text>
<rect x="332" y="70" width="96" height="54" rx="10" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" stroke-width="1.6" />
<text x="380" y="102" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Σ hdr</text>
</g>

<!-- TCP/UDP band -->
<g class="sc-in" style="--d:.24s">
<rect x="470" y="16" width="430" height="140" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="1.8" />
<text x="490" y="44" fill="#99f6e4" style="font-size: 13px" font-weight="800" letter-spacing="1">TCP / UDP · BROADER COVERAGE</text>
<rect x="490" y="62" width="390" height="70" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="685" y="92" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Headers + payloads + IP-layer info</text>
<text x="685" y="114" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">pseudo-header fields included</text>
</g>

<!-- router TTL note -->
<g class="sc-in" style="--d:.4s">
<rect x="20" y="176" width="880" height="76" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.6" />
<text x="48" y="208" fill="#d5e0ee" style="font-size: 15px" font-weight="700">Router: TTL changes → IPv4 header checksum is updated</text>
<text x="48" y="234" fill="#fb7185" style="font-size: 14px" font-weight="600">Weakness of addition remains — word swaps can be missed · IPv6 has no IP header checksum</text>
</g>
</svg>

<!--
<div dir="rtl">

⁨Internet Checksum⁩ برای محاسبه‌ی ارزان طراحی شده: داده را به کلمه‌های شانزده‌بیتی می‌بُرد، با جمع ⁨One's Complement⁩ جمع می‌زند، و بیت‌ها را معکوس می‌کند. هزینه‌ی محاسباتی‌اش پایین است و همین باعث شد در مسیرهای داغ شبکه جا بیفتد.

در ⁨IPv4⁩ این چک فقط هدر را می‌پوشاند، نه ⁨Payload⁩ را. روتر وقتی ⁨TTL⁩ را کم می‌کند، باید ⁨Header Checksum⁩ را هم به‌روز کند. در ⁨TCP⁩ و ⁨UDP⁩ پوشش وسیع‌تر است: هدرها، داده، و اطلاعات لایه‌ی ⁨IP⁩ هم در محاسبه می‌آیند.

ولی چون هنوز بر پایه‌ی جمع است، ضعف‌هایی مثل از دست رفتن بعضی جابه‌جایی‌های کلمه باقی می‌ماند. و یادتان باشد ⁨IPv6⁩ اصلاً ⁨IP Header Checksum⁩ ندارد؛ اعتماد را به لایه‌های بالاتر و سازوکارهای دیگر سپرده است. در اسلاید بعد می‌رویم سراغ ⁨CRC⁩ که موقعیت بیت برایش مهم است.

</div>
-->

---
layout: default
class: sc
section: CRC
---

<div class="sc-kicker">Position-Sensitive Protection</div>

# CRC: Position Matters

<div class="sc-lead"><b>Bits + fixed polynomial → remainder</b> · built for accidental damage.</div>

<svg viewBox="0 0 920 268" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<!-- bit positions -->
<text x="40" y="36" fill="#93a6bd" style="font-size: 12px" font-weight="700" letter-spacing="1">BIT STREAM</text>
<rect x="40" y="52" width="44" height="44" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" /><text x="62" y="80" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800" class="sc-mono">1</text><rect x="92" y="52" width="44" height="44" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" /><text x="114" y="80" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800" class="sc-mono">0</text><rect x="144" y="52" width="44" height="44" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" /><text x="166" y="80" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800" class="sc-mono">1</text><rect x="196" y="52" width="44" height="44" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" /><text x="218" y="80" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800" class="sc-mono">1</text><rect x="248" y="52" width="44" height="44" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" /><text x="270" y="80" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800" class="sc-mono">0</text><rect x="300" y="52" width="44" height="44" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" /><text x="322" y="80" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800" class="sc-mono">0</text><rect x="352" y="52" width="44" height="44" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" /><text x="374" y="80" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800" class="sc-mono">1</text><rect x="404" y="52" width="44" height="44" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" /><text x="426" y="80" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800" class="sc-mono">0</text>
<text x="40" y="124" fill="#93a6bd" style="font-size: 12px">position changes the remainder</text>
</g>

<g class="sc-in" style="--d:.22s">
<ScArrow :x1="460" :y1="74" :x2="520" :y2="74" color="#f4c14a" :width="2.4" flow />
<rect x="530" y="40" width="170" height="70" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
<text x="615" y="70" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Polynomial</text>
<text x="615" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">→ remainder</text>
<ScArrow :x1="710" :y1="74" :x2="760" :y2="74" color="#f4c14a" :width="2.2" />
<rect x="768" y="48" width="120" height="54" rx="12" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" stroke-width="2" />
<text x="828" y="82" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="800">CRC</text>
</g>

<g class="sc-in" style="--d:.36s">
<rect x="20" y="150" width="280" height="96" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="160" y="184" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-weight="700">Ethernet / Wi-Fi</text>
<text x="160" y="212" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">frame CRC</text>

<rect x="320" y="150" width="280" height="96" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="460" y="184" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-weight="700">ZIP / PNG</text>
<text x="460" y="212" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">file integrity</text>

<rect x="620" y="150" width="280" height="96" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="760" y="184" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-weight="700">Kafka / storage</text>
<text x="760" y="212" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">CRC-32C</text>
</g>
</svg>

<div class="mt-1 flex gap-3 justify-center flex-wrap">
<span class="sc-chip good" style="font-size: 0.85rem">CRC-32: single-bit errors; bursts up to 32 bits with a suitable polynomial</span>
<span class="sc-chip" style="font-size: 0.85rem">Random undetected ≈ 1 / 2³²</span>
</div>

<!--
<div dir="rtl">

⁨CRC⁩ یا ⁨Cyclic Redundancy Check⁩ داده را مثل یک عدد دودویی بزرگ می‌بیند و باقی‌مانده‌ی تقسیم بر یک چندجمله‌ای ثابت را نگه می‌دارد. لازم نیست اینجا تقسیم چندجمله‌ای را از پایه استخراج کنیم؛ ایده‌ی کلیدی این است که موقعیت بیت‌ها در نتیجه اثر دارد، برخلاف جمع ساده‌ی بایت‌ها.

یک ⁨Burst Error⁩ یعنی چند بیت پشت‌سرهم آسیب ببینند. با چندجمله‌ای مناسب، ⁨CRC-32⁩ برای خطاهای تک‌بیتی و برای ⁨Burst⁩هایی تا سی‌و‌دو بیت طراحی شده که آن‌ها را بگیرد. احتمال این‌که یک خرابی تصادفی از چنگ یک ⁨CRC⁩ سی‌و‌دو بیتی در برود، حدود یک در دو به توان سی‌و‌دو است.

به همین دلیل در فریم‌های ⁨Ethernet⁩ و ⁨Wi-Fi⁩، در فایل‌هایی مثل ⁨ZIP⁩ و ⁨PNG⁩، و در سیستم‌هایی مثل ⁨Kafka⁩ یا لایه‌های ذخیره‌سازی با ⁨CRC-32C⁩ زیاد دیده می‌شود. سریع است و اغلب سخت‌افزاری شتاب می‌گیرد. ولی یادتان باشد: ⁨CRC⁩ برای خطای تصادفی است، نه برای مهاجمی که عمداً داده را طوری عوض کند که همان ⁨CRC⁩ بماند.

</div>
-->

---
layout: default
class: sc
section: CRC
---

<div class="sc-kicker">Link vs End-to-End</div>

# A Valid Link CRC Can Hide Earlier Corruption

<div class="sc-lead">Protection regenerated on the next hop does not prove the original bytes survived.</div>

<svg viewBox="0 0 920 268" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="70" width="150" height="90" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
<text x="95" y="110" text-anchor="middle" fill="#bae6fd" style="font-size: 16px" font-weight="800">Sender</text>
<text x="95" y="136" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">original bytes</text>
</g>

<g class="sc-in" style="--d:.18s">
<ScArrow :x1="178" :y1="115" :x2="250" :y2="115" color="#34d399" :width="2.4" flow label="Link 1" :ly="-16" />
<text x="214" y="150" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">CRC valid</text>
</g>

<g class="sc-in" style="--d:.28s">
<rect x="258" y="50" width="200" height="130" rx="16" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="2" />
<text x="358" y="88" text-anchor="middle" fill="#fecaca" style="font-size: 16px" font-weight="800">Router memory</text>
<text x="358" y="118" text-anchor="middle" fill="#fb7185" style="font-size: 18px" font-weight="800">bit flip</text>
<text x="358" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">after link check</text>
</g>

<g class="sc-in" style="--d:.4s">
<ScArrow :x1="466" :y1="115" :x2="560" :y2="115" color="#34d399" :width="2.4" flow label="Link 2" :ly="-16" />
<text x="513" y="150" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">new CRC over bad data</text>
</g>

<g class="sc-in" style="--d:.5s">
<rect x="568" y="70" width="160" height="90" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" />
<text x="648" y="110" text-anchor="middle" fill="#fecaca" style="font-size: 16px" font-weight="800">Receiver</text>
<text x="648" y="136" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">CRC valid ✗</text>
</g>

<g class="sc-in" style="--d:.62s">
<rect x="750" y="86" width="150" height="58" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="825" y="122" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Looks fine</text>
</g>
</svg>

<!--
<div dir="rtl">

این سناریو خیلی مهم است و بعضی وقت‌ها نادیده گرفته می‌شود. روی لینک اول، ⁨CRC⁩ فریم معتبر است؛ یعنی روی همان جهش شبکه آسیب ندیده. بعد بسته وارد حافظه‌ی روتر می‌شود و آنجا یک بیت برمی‌گردد.

وقتی روتر فریم را برای لینک بعدی می‌سازد، ⁨CRC⁩ تازه‌ای روی همان داده‌ی خراب حساب می‌کند. لینک دوم هم سالم می‌رسد و گیرنده‌ی نهایی ⁨CRC⁩ معتبر می‌بیند. از دید هر لینک همه‌چیز درست است؛ ولی بایت‌های اصلی زنده نمانده‌اند.

نتیجه: معتبر بودن حفاظتِ لینک خروجی به این معنی نیست که داده از مبدأ تا مقصد سالم مانده. برای همین باید فراتر از لینک فکر کنیم. اسلاید بعد دقیقاً همین لایه‌های انت‌به‌انتها را کنار هم می‌گذارد.

</div>
-->

---
layout: default
class: sc
section: End-to-End
---

<div class="sc-kicker">Beyond the Link</div>

# Verify Beyond the Link

<div class="sc-lead">Different layers catch different failures — none replaces every other check.</div>

<svg viewBox="0 0 920 268" class="sc-svg mt-1">
<!-- stack -->
<g class="sc-in" style="--d:.1s">
<rect x="60" y="30" width="800" height="48" rx="12" fill="rgba(251,146,60,0.12)" stroke="#fb923c" stroke-width="1.6" />
<text x="90" y="60" fill="#fdba74" style="font-size: 16px" font-weight="800">Application</text>
<text x="820" y="60" text-anchor="end" fill="#d5e0ee" style="font-size: 14px" font-weight="600">verify critical final bytes</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="60" y="90" width="800" height="48" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="90" y="120" fill="#c7d2fe" style="font-size: 16px" font-weight="800">TLS</text>
<text x="820" y="120" text-anchor="end" fill="#d5e0ee" style="font-size: 14px" font-weight="600">authenticated tag · reject modified records</text>
</g>
<g class="sc-in" style="--d:.3s">
<rect x="60" y="150" width="800" height="48" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.6" />
<text x="90" y="180" fill="#99f6e4" style="font-size: 16px" font-weight="800">TCP</text>
<text x="820" y="180" text-anchor="end" fill="#d5e0ee" style="font-size: 14px" font-weight="600">end-to-end checksum · only 16 bits</text>
</g>
<g class="sc-in" style="--d:.4s">
<rect x="60" y="210" width="800" height="48" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="90" y="240" fill="#fde68a" style="font-size: 16px" font-weight="800">Link</text>
<text x="820" y="240" text-anchor="end" fill="#d5e0ee" style="font-size: 14px" font-weight="600">frame CRC · hop by hop</text>
</g>
</svg>

<!--
<div dir="rtl">

اینجا اصل ⁨End-to-End⁩ را می‌بینیم. حفاظت لینک فقط همان جهش را می‌بیند. ⁨TCP⁩ یک ⁨Checksum⁩ انت‌به‌انتها دارد، ولی فقط شانزده بیت است و برای بعضی تهدیدها ضعیف محسوب می‌شود.

⁨TLS⁩ یک برچسب احراز هویت‌شده دارد و رکوردهای تغییرکرده را رد می‌کند؛ نقشش محرمانگی و یکپارچگی کانال است. ولی این لزوماً به این معنا نیست که هر نیاز یکپارچگیِ سطح اپلیکیشن را جایگزین می‌کند.

برای بایت‌های نهاییِ حیاتی، خودِ اپلیکیشن هم باید تأیید کند که همان چیزی را دارد که انتظار داشته. هر لایه نقش خودش را دارد؛ روی هم، مسیر را از مبدأ تا مصرف نهایی بهتر می‌پوشانند. حالا بیایید ⁨CRC⁩ را کنار ⁨Hash⁩ رمزنگاری‌شده بگذاریم.

</div>
-->

---
layout: default
class: sc
section: Hashing
---

<div class="sc-kicker">Accident vs Adversary</div>

# CRC vs. Cryptographic Hash

<div class="sc-lead">Different design goals — bit length alone does not define the job.</div>

<svg viewBox="0 0 920 268" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<rect x="24" y="20" width="430" height="228" rx="16" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-width="2" />
<text x="239" y="58" text-anchor="middle" fill="#fde68a" style="font-size: 22px" font-weight="800">CRC-32</text>
<text x="239" y="96" text-anchor="middle" fill="#eaf0f8" style="font-size: 16px" font-weight="700">Accidental corruption</text>
<text x="239" y="130" text-anchor="middle" fill="#93a6bd" style="font-size: 15px">Fast · often hardware-assisted</text>
<text x="239" y="168" text-anchor="middle" fill="#93a6bd" style="font-size: 14px">Not for deliberate tampering</text>
<rect x="70" y="190" width="338" height="40" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="1.4" />
<text x="239" y="216" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="700">Use: frames, files, storage blocks</text>
</g>

<g class="sc-in" style="--d:.26s">
<rect x="466" y="20" width="430" height="228" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="2" />
<text x="681" y="58" text-anchor="middle" fill="#99f6e4" style="font-size: 22px" font-weight="800">SHA-256</text>
<text x="681" y="96" text-anchor="middle" fill="#eaf0f8" style="font-size: 16px" font-weight="700">256-bit content fingerprint</text>
<text x="681" y="130" text-anchor="middle" fill="#93a6bd" style="font-size: 15px">Designed for collision resistance</text>
<text x="681" y="168" text-anchor="middle" fill="#fb7185" style="font-size: 14px">MD5 / SHA-1: not for security-dependent CR</text>
<rect x="512" y="190" width="338" height="40" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="1.4" />
<text x="681" y="216" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="700">Downloads · Git · Docker · CAS</text>
</g>
</svg>

<!--
<div dir="rtl">

هدف طراحی این دو خانواده یکی نیست. ⁨CRC-32⁩ برای فساد تصادفی ساخته شده و خیلی سریع است. ⁨SHA-256⁩ یک اثرانگشت محتوایی دویست‌وپنجاه‌وشش بیتی است و برای مقاومت در برابر ⁨Collision⁩ طراحی شده؛ هزینه‌ی محاسباتی‌اش نسبت به ⁨CRC⁩ بالاتر است.

نباید صرفاً از روی تعداد بیت نتیجه بگیریم که چیزی «امن» است. ⁨MD5⁩ و ⁨SHA-1⁩ دیگر برای کاربردهایی که به مقاومت امنیتی در برابر برخورد وابسته‌اند مناسب نیستند.

نمونه‌های آشنا از کاربرد اثرانگشت محتوایی در منبع همین‌جا آمده‌اند: ⁨Digest⁩ فایل‌های دانلودی، اشیای ⁨Git⁩، ⁨Digest⁩ ایمیج‌های ⁨Docker⁩، و ذخیره‌سازی محتوا-محور یا ⁨Content-Addressed Storage⁩. ولی یک ⁨Hash⁩ مطابق به‌تنهایی مبدأ را ثابت نمی‌کند؛ اسلاید بعد همین را باز می‌کند.

</div>
-->

---
layout: default
class: sc
section: Trust
---

<div class="sc-kicker">Integrity vs Authenticity</div>

# A Matching Hash Is Not Proof of Origin

<div class="sc-lead">You still need a trusted expected value, a shared secret, or a key pair.</div>

<svg viewBox="0 0 920 268" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<rect x="16" y="24" width="288" height="220" rx="16" fill="rgba(125,211,252,0.08)" stroke="#7dd3fc" stroke-width="1.8" />
<circle cx="160" cy="78" r="28" fill="rgba(125,211,252,0.18)" stroke="#7dd3fc" stroke-width="2" />
<text x="160" y="84" text-anchor="middle" fill="#bae6fd" style="font-size: 18px" font-weight="800">Σ</text>
<text x="160" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size: 16px" font-weight="800">Hash + digest</text>
<text x="160" y="172" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Trusted expected digest</text>
<text x="160" y="204" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">→ verify content</text>
</g>

<g class="sc-in" style="--d:.24s">
<rect x="316" y="24" width="288" height="220" rx="16" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-width="1.8" />
<circle cx="460" cy="78" r="28" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" stroke-width="2" />
<text x="460" y="84" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">HMAC</text>
<text x="460" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size: 16px" font-weight="800">HMAC + secret</text>
<text x="460" y="172" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Shared key holder</text>
<text x="460" y="204" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">→ verify a key holder</text>
</g>

<g class="sc-in" style="--d:.38s">
<rect x="616" y="24" width="288" height="220" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="1.8" />
<circle cx="760" cy="78" r="28" fill="rgba(94,234,212,0.18)" stroke="#5eead4" stroke-width="2" />
<text x="760" y="84" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">SIGN</text>
<text x="760" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size: 16px" font-weight="800">Signature + keys</text>
<text x="760" y="172" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Public key pair</text>
<text x="760" y="204" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">→ publicly verifiable</text>
</g>
</svg>

<!--
<div dir="rtl">

اگر فقط یک فایل و یک ⁨Hash⁩ کنار هم داشته باشید، مهاجم می‌تواند هر دو را با هم عوض کند: فایل جعلی به‌علاوه‌ی ⁨Hash⁩ مطابق همان فایل. برای تأیید محتوا به یک ⁨Digest⁩ مورد انتظارِ قابل‌اعتماد نیاز دارید که از مسیر جداگانه‌ای آمده باشد.

⁨HMAC⁩ با یک راز مشترک نشان می‌دهد کسی که کلید را دارد پیام را ساخته یا تأیید کرده؛ ولی هر دارنده‌ی کلید می‌تواند همان کار را بکند، و تأیید عمومی برای غریبه‌ها ساده نیست.

امضای دیجیتال با جفت کلید این را جلوتر می‌برد: با کلید عمومی می‌توان مبدأ را به‌صورت عمومی بررسی کرد، بدون این‌که راز امضاکننده را بدانید. پس تطبیق ⁨Hash⁩ یعنی محتوا، نه لزوماً اصالت مبدأ. حالا این‌ها را در یک ماتریس انتخاب کنار هم می‌چینیم.

</div>
-->

---
layout: default
class: sc
section: Threat Model
---

<div class="sc-kicker">Decision Guide</div>

# Choose by Threat Model

<div class="sc-lead">Move from accidental damage → deliberate tampering → authentication.</div>

<svg viewBox="0 0 920 268" class="sc-svg mt-1">
<!-- group 1 accidental -->
<g class="sc-in" style="--d:.08s">
<rect x="16" y="12" width="440" height="244" rx="16" fill="rgba(244,193,74,0.06)" stroke="#f4c14a" stroke-width="1.6" />
<text x="36" y="42" fill="#fde68a" style="font-size: 12px" font-weight="800" letter-spacing="1">ACCIDENTAL DAMAGE</text>

<rect x="32" y="58" width="408" height="52" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.3" />
<text x="48" y="90" fill="#eaf0f8" style="font-size: 15px" font-weight="700">Parity — cheap single-bit check</text>

<rect x="32" y="122" width="408" height="52" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.3" />
<text x="48" y="154" fill="#eaf0f8" style="font-size: 15px" font-weight="700">CRC-32C — accidental corruption</text>

<rect x="32" y="186" width="408" height="52" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.3" />
<text x="48" y="218" fill="#eaf0f8" style="font-size: 14px" font-weight="700">xxHash / CRC-64 — longer non-crypto FP</text>
</g>

<!-- group 2 identity/auth -->
<g class="sc-in" style="--d:.24s">
<rect x="464" y="12" width="440" height="244" rx="16" fill="rgba(94,234,212,0.06)" stroke="#5eead4" stroke-width="1.6" />
<text x="484" y="42" fill="#99f6e4" style="font-size: 12px" font-weight="800" letter-spacing="1">IDENTITY &amp; ORIGIN</text>

<rect x="480" y="58" width="408" height="52" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.3" />
<text x="496" y="90" fill="#eaf0f8" style="font-size: 14px" font-weight="700">SHA-256 + trusted digest — content identity</text>

<rect x="480" y="122" width="408" height="52" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.3" />
<text x="496" y="154" fill="#eaf0f8" style="font-size: 15px" font-weight="700">HMAC — shared-key origin</text>

<rect x="480" y="186" width="408" height="52" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.3" />
<text x="496" y="218" fill="#eaf0f8" style="font-size: 15px" font-weight="700">Signature — publicly verifiable origin</text>
</g>
</svg>

<!--
<div dir="rtl">

انتخاب ابزار را از مدل تهدید شروع کنید، نه از عادت. اگر نگران نویز و خطای سخت‌افزاری هستید، ⁨Parity⁩ ارزان‌ترین چک تک‌بیتی است؛ ⁨CRC-32C⁩ انتخاب رایج برای فساد تصادفی؛ و ⁨xxHash⁩ یا ⁨CRC-64⁩ اثرانگشت غیررمزنگاری بلندتر می‌دهند.

اگر هویت محتوا مهم است، ⁨SHA-256⁩ به‌علاوه‌ی یک ⁨Digest⁩ مورد اعتماد را بخواهید. اگر باید بدانید دارنده‌ی یک کلید مشترک دخیل بوده، ⁨HMAC⁩؛ و اگر تأیید عمومی مبدأ لازم است، امضا.

هزینه‌ی محاسباتی را هم در نظر بگیرید: ⁨SHA-256⁩ نسبت به ⁨CRC-32C⁩ گران‌تر است. برای مسیرهای داغِ تشخیص خطای تصادفی معمولاً ⁨CRC⁩ کافی و به‌صرفه‌تر است؛ قدرت بیشتر را جایی بگذارید که تهدید واقعاً عوض شده. بعد از انتخاب الگوریتم، نوبت دانه‌بندی است.

</div>
-->

---
layout: default
class: sc
section: Granularity
---

<div class="sc-kicker">Repair Precision</div>

# Checksum Granularity Changes Recovery

<div class="sc-lead">What you can locate and replace depends on what you checksum.</div>

<svg viewBox="0 0 920 268" class="sc-svg mt-1">
<!-- whole file -->
<g class="sc-in" style="--d:.1s">
<text x="40" y="36" fill="#93a6bd" style="font-size: 12px" font-weight="700" letter-spacing="1">ONE CHECKSUM / 10 GB FILE</text>
<rect x="40" y="52" width="840" height="56" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" />
<text x="460" y="86" text-anchor="middle" fill="#fecaca" style="font-size: 18px" font-weight="800">Know something is wrong</text>
<rect x="780" y="62" width="84" height="36" rx="8" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" stroke-width="1.5" />
<text x="822" y="86" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Σ</text>
</g>

<!-- chunks -->
<g class="sc-in" style="--d:.28s">
<text x="40" y="150" fill="#93a6bd" style="font-size: 12px" font-weight="700" letter-spacing="1">PER-CHUNK CHECKSUMS</text>
<rect x="40" y="166" width="152" height="56" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.8" />
<text x="116" y="200" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Chunk 1</text>
<rect x="208" y="166" width="152" height="56" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.8" />
<text x="284" y="200" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Chunk 2</text>
<rect x="376" y="166" width="152" height="56" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.8" />
<text x="452" y="200" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">Chunk 3</text>
<rect x="544" y="166" width="152" height="56" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.8" />
<text x="620" y="200" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Chunk 4</text>
<rect x="712" y="166" width="152" height="56" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.8" />
<text x="788" y="200" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Chunk 5</text>

</g>

<g class="sc-in" style="--d:.44s">
<text x="460" y="250" text-anchor="middle" fill="#93a6bd" style="font-size: 14px" font-weight="600">Locate and replace the damaged chunk · smaller chunks → more checksums and work</text>
</g>
</svg>

<!--
<div dir="rtl">

فرض کنید یک فایل ده گیگابایتی فقط یک ⁨Checksum⁩ دارد. اگر چک شکست بخورد، فقط می‌فهمید «چیزی خراب است». نمی‌دانید کدام بخش؛ پس شاید مجبور شوید کل فایل را دوباره بگیرید.

اگر همان فایل را به تکه‌ها بشکنید و برای هر تکه چک جداگانه داشته باشید، می‌توانید تکه‌ی آسیب‌دیده را پیدا کنید و فقط همان را از ⁨Replica⁩ یا ارسال مجدد جایگزین کنید. دقتِ تعمیر بالا می‌رود.

البته دانه‌ی ریزتر یعنی ⁨Checksum⁩های بیشتر، فضای متادیتای بیشتر، و کار تأیید بیشتر موقع خواندن. این یک بده‌بستان کلاسیک بین دقت بازیابی و هزینه‌ی ذخیره‌سازی/محاسبه است. در اسلاید بعد می‌بینیم ⁨HDFS⁩ چطور با تکه‌های کوچک جلو می‌رود.

</div>
-->

---
layout: default
class: sc
section: Storage Systems
---

<div class="sc-kicker">HDFS</div>

# HDFS: Verify Small Chunks

<div class="sc-lead"><b>Traditionally: checksum per 512-byte chunk</b> · verify on read · failover to replica.</div>

<svg viewBox="0 0 920 268" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<ScGlyph kind="user" :x="90" :y="120" :scale="0.85" label="Client" :labelSize="13" />
</g>

<g class="sc-in" style="--d:.2s">
<ScArrow :x1="130" :y1="120" :x2="220" :y2="120" color="#93a6bd" :width="2.2" flow />
<!-- replica A bad -->
<rect x="230" y="40" width="220" height="160" rx="16" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="2" />
<text x="340" y="74" text-anchor="middle" fill="#fecaca" style="font-size: 15px" font-weight="800">Replica A</text>
<rect x="258" y="96" width="164" height="48" rx="10" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-width="1.5" />
<text x="340" y="126" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="700">512 B chunk · mismatch</text>
<text x="340" y="174" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">report corrupt copy</text>
</g>

<g class="sc-in" style="--d:.36s">
<ScArrow :x1="340" :y1="210" :x2="340" :y2="236" color="#fb7185" :width="2" :points="[[340,210],[520,210],[520,120]]" />
</g>

<g class="sc-in" style="--d:.44s">
<rect x="560" y="40" width="220" height="160" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="2" />
<text x="670" y="74" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">Replica B</text>
<rect x="588" y="96" width="164" height="48" rx="10" fill="rgba(52,211,153,0.16)" stroke="#34d399" stroke-width="1.5" />
<text x="670" y="126" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="700">Same chunk · match</text>
<text x="670" y="174" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">healthy redundancy</text>
</g>

<g class="sc-in" style="--d:.56s">
<ScArrow :x1="790" :y1="120" :x2="880" :y2="120" color="#34d399" :width="2.2" />
<text x="860" y="150" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">OK</text>
</g>
</svg>

<!--
<div dir="rtl">

در مدل سنتی ⁨HDFS⁩، برای تکه‌هایی در حدود پانصد‌ودوازده بایت یک ⁨Checksum⁩ نگه داشته می‌شود. موقع خواندن، کلاینت یا لایه‌ی ذخیره‌سازی دوباره حساب می‌کند و با مقدار ذخیره‌شده مقایسه می‌کند.

اگر تطبیق نکند، آن کپی را خراب گزارش می‌کند و سراغ ⁨Replica⁩ی دیگری می‌رود. اینجا نقش‌ها جدا هستند: ⁨Checksum⁩ تشخیص می‌دهد؛ کپی سالم بازیابی می‌کند. بدون افزونگی، تشخیص به‌تنهایی فایل را درست نمی‌کند.

پس ترکیب چک‌های ریزدانه با چند نسخه‌ی داده، هم محل آسیب را محدود می‌کند و هم مسیر تعمیر را باز می‌گذارد. حالا ببینیم ⁨ZFS⁩ ایده‌ی جایگذاری ⁨Checksum⁩ را چطور جلوتر می‌برد.

</div>
-->

---
layout: default
class: sc
section: Storage Systems
---

<div class="sc-kicker">ZFS</div>

# ZFS: Store the Expected Checksum in the Parent

<div class="sc-lead">Parent metadata pointer carries the expected block checksum.</div>

<svg viewBox="0 0 920 268" class="sc-svg mt-1">
<!-- good model -->
<g class="sc-in" style="--d:.1s">
<rect x="20" y="16" width="430" height="236" rx="16" fill="rgba(52,211,153,0.07)" stroke="#34d399" stroke-width="1.8" />
<text x="235" y="48" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800" letter-spacing="1">PARENT HOLDS EXPECTED Σ</text>

<rect x="90" y="70" width="290" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="1.8" />
<text x="235" y="100" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Parent pointer</text>
<text x="235" y="122" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">expected checksum inside</text>

<ScArrow :x1="235" :y1="148" :x2="235" :y2="178" color="#34d399" :width="2.2" />

<rect x="90" y="184" width="290" height="50" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="235" y="215" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="700">Child data block</text>
</g>

<!-- wrong block -->
<g class="sc-in" style="--d:.28s">
<rect x="470" y="16" width="430" height="236" rx="16" fill="rgba(251,113,133,0.07)" stroke="#fb7185" stroke-width="1.8" />
<text x="685" y="48" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800" letter-spacing="1">ADJACENT Σ CAN LOOK FINE</text>

<rect x="520" y="78" width="330" height="120" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="685" y="118" text-anchor="middle" fill="#fecaca" style="font-size: 16px" font-weight="800">Wrong block returned</text>
<text x="685" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Its own nearby checksum may still match</text>
<text x="685" y="176" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Parent expected Σ does not</text>
</g>
</svg>

<!--
<div dir="rtl">

جایگذاری ⁨Checksum⁩ مهم است. در ⁨ZFS⁩، اشاره‌گر متادیتای والد، ⁨Checksum⁩ مورد انتظارِ بلوک فرزند را داخل خودش نگه می‌دارد. وقتی بلوک خوانده می‌شود، مقدار محاسبه‌شده با همان انتظارِ والد مقایسه می‌شود.

این کمک می‌کند مواردی مثل برگشت بلوک اشتباه یا ⁨Misdirected Write⁩ را ببینید. اگر ⁨Checksum⁩ فقط کنار خودِ بلوک ذخیره شده باشد، ممکن است یک بلوکِ غلطِ کامل، همراه با چکِ سازگارِ خودش برگردد و همه‌چیز به‌ظاهر معتبر به نظر برسد.

وقتی افزونگی سالم وجود داشته باشد، سیستم می‌تواند از کپی درست تعمیر کند. تشخیص از روی انتظارِ والد می‌آید؛ تعمیر از روی نسخه‌ی سالم. اسلاید بعد سراغ پایگاه‌داده و ⁨Object Storage⁩ می‌رود.

</div>
-->

---
layout: default
class: sc
section: Databases & Objects
---

<div class="sc-kicker">Practical Checks</div>

# Checks in Databases and Object Storage

<div class="sc-lead">Report bad data early — do not keep writing on a corrupted foundation.</div>

<svg viewBox="0 0 920 268" class="sc-svg mt-1">
<g class="sc-in" style="--d:.1s">
<rect x="16" y="30" width="288" height="208" rx="16" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-width="1.8" />
<text x="160" y="70" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800" letter-spacing="1">CRASH RECOVERY</text>
<text x="160" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size: 17px" font-weight="800">PostgreSQL WAL</text>
<text x="160" y="158" text-anchor="middle" fill="#93a6bd" style="font-size: 14px">Detect invalid or</text>
<text x="160" y="184" text-anchor="middle" fill="#93a6bd" style="font-size: 14px">incomplete records</text>
</g>

<g class="sc-in" style="--d:.24s">
<rect x="316" y="30" width="288" height="208" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="1.8" />
<text x="460" y="70" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800" letter-spacing="1">PAGE READ</text>
<text x="460" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size: 17px" font-weight="800">Database pages</text>
<text x="460" y="158" text-anchor="middle" fill="#93a6bd" style="font-size: 14px">Report bad data</text>
<text x="460" y="184" text-anchor="middle" fill="#93a6bd" style="font-size: 14px">instead of using it</text>
</g>

<g class="sc-in" style="--d:.38s">
<rect x="616" y="30" width="288" height="208" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="1.8" />
<text x="760" y="70" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800" letter-spacing="1">OBJECT UPLOAD</text>
<text x="760" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size: 17px" font-weight="800">S3 upload</text>
<text x="760" y="158" text-anchor="middle" fill="#93a6bd" style="font-size: 14px">Verify a client-</text>
<text x="760" y="184" text-anchor="middle" fill="#93a6bd" style="font-size: 14px">provided checksum</text>
</g>
</svg>

<!--
<div dir="rtl">

در بازیابی پس از خرابی، ⁨PostgreSQL WAL⁩ می‌تواند رکوردهای نامعتبر یا ناقص را تشخیص بدهد. گزارش‌کردن فساد بهتر از ادامه‌ی کار روی داده‌ی خراب است؛ چون ادامه دادن می‌تواند آسیب را به لایه‌های بعدی پخش کند.

برای صفحه‌های پایگاه‌داده هم همین منطق برقرار است: داده‌ی بد را گزارش کنید، نه این‌که بی‌سروصدا مصرفش کنید. بعضی پایگاه‌داده‌ها اگر داده‌ی لازم برای بازیابی خراب باشد، حتی ممکن است از بالا آمدن سر باز بزنند.

در ⁨Object Storage⁩ مثل مسیر آپلود ⁨S3⁩، کلاینت می‌تواند یک ⁨Checksum⁩ بفرستد و سرویس آن را تأیید کند تا شیء آسیب‌دیده وارد انبار نشود. حالا برویم سراغ فسادِ سرد که فقط با خواندن اضطراری پیدا نمی‌شود.

</div>
-->

---
layout: default
class: sc
section: Scrubbing
---

<div class="sc-kicker">Latent Errors</div>

# Scrubbing Finds Cold Corruption

<div class="sc-lead">Periodically read → verify → repair if a healthy copy exists.</div>

<svg viewBox="0 0 920 268" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<text x="40" y="36" fill="#93a6bd" style="font-size: 12px" font-weight="700" letter-spacing="1">SCHEDULED SCAN · RARELY ACCESSED BLOCKS</text>
<rect x="40" y="56" width="96" height="70" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="88" y="98" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">B1</text>
<rect x="150" y="56" width="96" height="70" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="198" y="98" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">B2</text>
<rect x="260" y="56" width="96" height="70" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="308" y="98" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">B3</text>
<rect x="370" y="56" width="96" height="70" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.6" />
<text x="418" y="98" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="700">B4</text>
<rect x="480" y="56" width="96" height="70" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="528" y="98" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">B5</text>
<rect x="590" y="56" width="96" height="70" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="638" y="98" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">B6</text>
<rect x="700" y="56" width="96" height="70" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="748" y="98" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">B7</text>
<rect x="810" y="56" width="96" height="70" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="858" y="98" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">B8</text>

</g>

<g class="sc-in" style="--d:.28s">
<ScArrow :x1="418" :y1="140" :x2="418" :y2="168" color="#fb7185" :width="2.2" />
<rect x="280" y="176" width="280" height="70" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
<text x="420" y="208" text-anchor="middle" fill="#a7f3d0" style="font-size: 16px" font-weight="800">Replace from redundancy</text>
<text x="420" y="232" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">when a healthy copy exists</text>
</g>

<g class="sc-in" style="--d:.42s">
<rect x="600" y="176" width="280" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="740" y="208" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Test-restore backups</text>
<text x="740" y="232" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">owning a backup ≠ verified</text>
</g>
</svg>

<!--
<div dir="rtl">

داده‌ای که به‌ندرت خوانده می‌شود می‌تواند بی‌سروصدا خراب شود و تا اولین خواندنِ فوریِ حیاتی کسی خبردار نشود. ⁨Scrubbing⁩ یعنی دوره‌ای بخوانید، تأیید کنید، و اگر نسخه‌ی سالمی هست تعمیر کنید.

منتظر اولین خواندن اضطراری نمانید؛ چون درست وقتی به داده نیاز دارید ممکن است بفهمید هر دو کپی یا تنها کپی آسیب دیده. هدف این است که فسادِ سرد را وقتی هنوز فرصت تعمیر دارید پیدا کنید.

برای پشتیبان‌ها هم همین منطق صادق است: فقط داشتن ⁨Backup⁩ کافی نیست. باید بازیابی را آزمایش کنید تا مطمئن شوید آنچه ذخیره کرده‌اید واقعاً قابل‌استفاده است. بعد می‌رسیم به طراحی یکپارچگی از ابتدا تا انتها.

</div>
-->

---
layout: default
class: sc
section: Pipeline
---

<div class="sc-kicker">End-to-End Integrity</div>

# Design Integrity End to End

<div class="sc-lead">Preserve an expected value across producer → consumer stages.</div>

<svg viewBox="0 0 920 268" class="sc-svg mt-1">
<g class="sc-in" style="--d:.10s">
<rect x="20" y="70" width="160" height="70" rx="14" fill="rgba(21,35,56,0.95)" stroke="#7dd3fc" stroke-width="2" />
<text x="100" y="112" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">Producer</text>
</g>
<g class="sc-in" style="--d:.18s">
<rect x="200" y="70" width="160" height="70" rx="14" fill="rgba(21,35,56,0.95)" stroke="#f4c14a" stroke-width="2" />
<text x="280" y="112" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Upload</text>
</g>
<g class="sc-in" style="--d:.26s">
<rect x="380" y="70" width="160" height="70" rx="14" fill="rgba(21,35,56,0.95)" stroke="#a5b4fc" stroke-width="2" />
<text x="460" y="112" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Storage</text>
</g>
<g class="sc-in" style="--d:.34s">
<rect x="560" y="70" width="160" height="70" rx="14" fill="rgba(21,35,56,0.95)" stroke="#d8b4fe" stroke-width="2" />
<text x="640" y="112" text-anchor="middle" fill="#e9d5ff" style="font-size: 15px" font-weight="800">Replication</text>
</g>
<g class="sc-in" style="--d:.42s">
<rect x="740" y="70" width="160" height="70" rx="14" fill="rgba(21,35,56,0.95)" stroke="#5eead4" stroke-width="2" />
<text x="820" y="112" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">Consumer</text>
</g>
<ScArrow :x1="180" :y1="105" :x2="200" :y2="105" color="#93a6bd" :width="2" /><ScArrow :x1="360" :y1="105" :x2="380" :y2="105" color="#93a6bd" :width="2" /><ScArrow :x1="540" :y1="105" :x2="560" :y2="105" color="#93a6bd" :width="2" /><ScArrow :x1="720" :y1="105" :x2="740" :y2="105" color="#93a6bd" :width="2" />

<g class="sc-in" style="--d:.55s">
<rect x="20" y="170" width="160" height="70" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.5" />
<text x="100" y="212" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Compute digest</text>

<rect x="200" y="170" width="160" height="70" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.5" />
<text x="280" y="212" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Verify</text>

<rect x="380" y="170" width="160" height="70" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.5" />
<text x="460" y="212" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Verify on read</text>

<rect x="560" y="170" width="160" height="70" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.5" />
<text x="640" y="212" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Verify chunks</text>

<rect x="740" y="170" width="160" height="70" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.5" />
<text x="820" y="212" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Verify final bytes</text>
</g>
</svg>

<!--
<div dir="rtl">

اگر فقط وسط مسیر را چک کنید، فسادهای قبل یا بعد از آن نقطه می‌توانند پنهان بمانند. طراحی یکپارچه‌ی انت‌به‌انتها یعنی مقدار مورد انتظار را از نزدیکِ تولید تا نزدیکِ مصرف نهایی حفظ و در ایستگاه‌های مهم دوباره تأیید کنید.

تولیدکننده ⁨Digest⁩ را حساب می‌کند؛ هنگام آپلود تأیید می‌شود؛ ذخیره‌سازی موقع خواندن دوباره چک می‌کند؛ تکه‌ها در تکثیر بررسی می‌شوند؛ و مصرف‌کننده بایت‌های نهایی را هم تأیید می‌کند.

با این چیدمان، سرویس‌های میانی، شبکه‌ها و دیسک‌ها کمتر می‌توانند فساد را بی‌سروصدا از دست بدهند. ولی تشخیص کافی نیست؛ اسلاید بعد می‌گوید وقتی چک شکست می‌خورد چه باید کرد.

</div>
-->

---
layout: default
class: sc
section: Response
---

<div class="sc-kicker">Operational Follow-through</div>

# A Failed Check Needs a Response

<div class="sc-lead">Detection without action still leaves corrupt data in play.</div>

<svg viewBox="0 0 920 268" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="300" y="20" width="320" height="64" rx="14" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="2" />
<text x="460" y="60" text-anchor="middle" fill="#fecaca" style="font-size: 18px" font-weight="800">Checksum mismatch</text>
</g>

<g class="sc-in" style="--d:.22s">
<ScArrow :x1="380" :y1="92" :x2="200" :y2="130" color="#93a6bd" :width="2" />
<ScArrow :x1="430" :y1="92" :x2="380" :y2="130" color="#93a6bd" :width="2" />
<ScArrow :x1="490" :y1="92" :x2="540" :y2="130" color="#93a6bd" :width="2" />
<ScArrow :x1="540" :y1="92" :x2="720" :y2="130" color="#93a6bd" :width="2" />
</g>

<g class="sc-in" style="--d:.34s">
<rect x="40" y="140" width="200" height="100" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="140" y="186" text-anchor="middle" fill="#bae6fd" style="font-size: 16px" font-weight="800">Retry transfer</text>
<text x="140" y="214" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">recovery</text>

<rect x="260" y="140" width="200" height="100" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="1.8" />
<text x="360" y="186" text-anchor="middle" fill="#a7f3d0" style="font-size: 16px" font-weight="800">Read replica</text>
<text x="360" y="214" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">recovery</text>

<rect x="480" y="140" width="200" height="100" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.8" />
<text x="580" y="178" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Mark unavailable</text>
<text x="580" y="206" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">contain damage</text>

<rect x="700" y="140" width="200" height="100" rx="14" fill="rgba(216,180,254,0.1)" stroke="#d8b4fe" stroke-width="1.8" />
<text x="800" y="178" text-anchor="middle" fill="#e9d5ff" style="font-size: 15px" font-weight="800">Metrics + alert</text>
<text x="800" y="206" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">observability</text>
</g>
</svg>

<!--
<div dir="rtl">

اگر چک شکست بخورد و سیستم همان داده‌ی خراب را بی‌سروصدا مصرف کند، کل ایده‌ی تشخیص بی‌معنی می‌شود. باید پاسخ مشخص داشته باشید: ارسال را دوباره امتحان کنید، از ⁨Replica⁩ی دیگر بخوانید، شیء را غیرقابل‌دسترس علامت بزنید، و متریک و هشدار ثبت کنید.

شاخه‌ی مشاهده‌پذیری را دست‌کم نگیرید. ناهماهنگی‌های تکراری می‌توانند به یک دیسک بد، یک مسیر شبکه‌ی مشکل‌دار، یا یک باگ سیستمی اشاره کنند. تشخیصِ تکی یک رخداد را مدیریت می‌کند؛ الگوها منبع را لو می‌دهند.

تا اینجا درباره‌ی یک شیء یا یک مسیر حرف زدیم. وقتی دو ⁨Replica⁩ی خیلی بزرگ دارید و می‌خواهید ارزان بفهمید کجا فرق دارند، نوبت ⁨Merkle Tree⁩ است.

</div>
-->

---
layout: default
class: sc
section: Scale
---

<div class="sc-kicker">Replica Comparison</div>

# Merkle Trees: Compare Large Replicas

<div class="sc-lead"><b>Leaf hash: data range</b> · <b>Parent hash: child hashes</b> · compare roots, then descend.</div>

<svg viewBox="0 0 920 268" class="sc-svg mt-1">
<!-- Replica A -->
<g class="sc-in" style="--d:.1s">
<text x="230" y="28" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700" letter-spacing="1">REPLICA A</text>
<!-- root -->
<rect x="180" y="40" width="100" height="36" rx="8" fill="rgba(52,211,153,0.16)" stroke="#34d399" stroke-width="1.8" />
<text x="230" y="64" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Root</text>
<!-- parents -->
<rect x="90" y="100" width="90" height="32" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="135" y="122" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">H01</text>
<rect x="280" y="100" width="90" height="32" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="325" y="122" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">H23</text>
<line x1="230" y1="76" x2="135" y2="100" stroke="#2a3f5c" stroke-width="1.5" />
<line x1="230" y1="76" x2="325" y2="100" stroke="#2a3f5c" stroke-width="1.5" />
<!-- leaves -->
<rect x="55" y="160" width="80" height="36" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.4" />
<text x="95" y="184" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">R0</text>
<line x1="95" y1="160" x2="135" y2="132" stroke="#2a3f5c" stroke-width="1.2" />
<rect x="150" y="160" width="80" height="36" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.4" />
<text x="190" y="184" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">R1</text>
<line x1="190" y1="160" x2="135" y2="132" stroke="#2a3f5c" stroke-width="1.2" />
<rect x="245" y="160" width="80" height="36" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.4" />
<text x="285" y="184" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">R2</text>
<line x1="285" y1="160" x2="325" y2="132" stroke="#2a3f5c" stroke-width="1.2" />
<rect x="340" y="160" width="80" height="36" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.4" />
<text x="380" y="184" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">R3</text>
<line x1="380" y1="160" x2="325" y2="132" stroke="#2a3f5c" stroke-width="1.2" />

<text x="230" y="230" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Ranges R0–R3</text>
</g>

<!-- Replica B with mismatch -->
<g class="sc-in" style="--d:.28s">
<text x="690" y="28" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700" letter-spacing="1">REPLICA B</text>
<rect x="640" y="40" width="100" height="36" rx="8" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-width="1.8" />
<text x="690" y="64" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">Root ≠</text>

<rect x="550" y="100" width="90" height="32" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="595" y="122" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">H01</text>
<rect x="740" y="100" width="90" height="32" rx="8" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-width="1.8" />
<text x="785" y="122" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">H23</text>
<line x1="690" y1="76" x2="595" y2="100" stroke="#2a3f5c" stroke-width="1.5" />
<line x1="690" y1="76" x2="785" y2="100" stroke="#fb7185" stroke-width="2" />

<rect x="515" y="160" width="80" height="36" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.4" />
<text x="555" y="184" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">R0</text>
<rect x="610" y="160" width="80" height="36" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.4" />
<text x="650" y="184" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">R1</text>
<rect x="705" y="160" width="80" height="36" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.4" />
<text x="745" y="184" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">R2</text>
<rect x="800" y="160" width="80" height="36" rx="8" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-width="1.8" />
<text x="840" y="184" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">R3</text>
<line x1="555" y1="160" x2="595" y2="132" stroke="#2a3f5c" stroke-width="1.2" />
<line x1="650" y1="160" x2="595" y2="132" stroke="#2a3f5c" stroke-width="1.2" />
<line x1="745" y1="160" x2="785" y2="132" stroke="#2a3f5c" stroke-width="1.2" />
<line x1="840" y1="160" x2="785" y2="132" stroke="#fb7185" stroke-width="2" />
<text x="690" y="230" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Descend only mismatched branch</text>
</g>

<!-- compare arrow -->
<g class="sc-in" style="--d:.4s">
<ScArrow :x1="300" :y1="58" :x2="620" :y2="58" color="#f4c14a" :width="2.2" label="compare" :ly="-14" />
</g>
</svg>

<!--
<div dir="rtl">

مقایسه‌ی مستقیم میلیون‌ها رکورد بین دو ⁨Replica⁩ پرهزینه است. در ⁨Merkle Tree⁩، هر برگ ⁨Hash⁩ یک بازه‌ی داده است؛ هر والد ⁨Hash⁩ی از ⁨Hash⁩ فرزندانش. دو نسخه اول ریشه‌ها را مقایسه می‌کنند.

اگر ریشه یکی بود، با یک مقایسه می‌فهمید همه‌چیز یکی است. اگر نبود، فقط به سمت شاخه‌ی ناهماهنگ پایین می‌روید و بازه‌های متفاوت را پیدا می‌کنید. کار همگام‌سازی از «همه را چک کن» به «فقط محدوده‌ی خراب را پیدا کن» تبدیل می‌شود.

نمونه‌ی منبع برای این الگو ⁨Cassandra⁩ است. ایده‌ی کلی در سیستم‌های توزیع‌شده‌ی مشابه برای تعمیر ضدآنتروپی هم دیده می‌شود. اسلاید بعد کاربرد نزدیک دیگری از ⁨Hash⁩ محتوا را نشان می‌دهد: تشخیص تغییر برای انتقال کمتر.

</div>
-->

---
layout: default
class: sc
section: Change Detection
---

<div class="sc-kicker">Deduplicated Transfer</div>

# Content Hashes Reveal Changes

<div class="sc-lead">Send only what changed — when the fingerprint is content-derived.</div>

<svg viewBox="0 0 920 268" class="sc-svg mt-1">
<!-- before/after chunks -->
<g class="sc-in" style="--d:.1s">
<text x="40" y="36" fill="#93a6bd" style="font-size: 12px" font-weight="700" letter-spacing="1">BEFORE</text>
<rect x="40" y="52" width="130" height="56" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="105" y="86" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="700">C1</text>
<rect x="190" y="52" width="130" height="56" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="255" y="86" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="700">C2</text>
<rect x="340" y="52" width="130" height="56" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="405" y="86" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="700">C3</text>
<rect x="490" y="52" width="130" height="56" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="555" y="86" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="700">C4</text>

</g>

<g class="sc-in" style="--d:.26s">
<text x="40" y="150" fill="#93a6bd" style="font-size: 12px" font-weight="700" letter-spacing="1">AFTER · UPLOAD CHANGED CHUNKS</text>
<rect x="40" y="166" width="130" height="56" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="1.5" />
<text x="105" y="200" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="700">C1</text>
<rect x="190" y="166" width="130" height="56" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
<text x="255" y="200" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="700">C2 changed</text>
<rect x="340" y="166" width="130" height="56" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
<text x="405" y="200" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="700">C3 changed</text>
<rect x="490" y="166" width="130" height="56" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="1.5" />
<text x="555" y="200" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="700">C4</text>

</g>

<g class="sc-in" style="--d:.42s">
<rect x="660" y="70" width="240" height="152" rx="16" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="780" y="110" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">HTTP resource</text>
<text x="780" y="148" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Content-derived ETag</text>
<text x="780" y="180" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">check whether it changed</text>
<text x="780" y="206" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">not always content-based</text>
</g>
</svg>

<!--
<div dir="rtl">

وقتی برای هر تکه یک ⁨Hash⁩ محتوایی دارید، همگام‌سازی فایل یا پشتیبان می‌تواند فقط تکه‌های عوض‌شده را بفرستد. تکه‌هایی که اثرانگشتشان یکی مانده نیازی به ارسال دوباره ندارند؛ کار انتقال کم می‌شود.

در ⁨HTTP⁩ هم یک ⁨ETag⁩ مشتق از محتوا می‌تواند بگوید منبع عوض شده یا نه. ولی باید این قید را حفظ کنیم: ⁨ETag⁩ ممکن است محتوا-محور باشد، نه همیشه. بعضی پیاده‌سازی‌ها از شناسه‌های دیگر استفاده می‌کنند.

پس ⁨Hash⁩ محتوا هم برای یکپارچگی به‌کار می‌آید و هم برای تشخیص تغییر و حذف کار تکراری. در اسلاید آخر سه سؤال طراحی را جمع می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">Takeaway</div>

# Three System-Design Questions

<div class="sc-lead">Ask these of every path that moves or stores bytes.</div>

<svg viewBox="0 0 920 268" class="sc-svg mt-1">
<!-- path -->
<g class="sc-in" style="--d:.08s">
<rect x="20" y="30" width="120" height="54" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="80" y="64" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Producer</text>
<ScArrow :x1="148" :y1="57" :x2="200" :y2="57" color="#93a6bd" :width="2" />
<rect x="208" y="30" width="120" height="54" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="268" y="64" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Network</text>
<ScArrow :x1="336" :y1="57" :x2="388" :y2="57" color="#93a6bd" :width="2" />
<rect x="396" y="30" width="120" height="54" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="456" y="64" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">Storage</text>
<ScArrow :x1="524" :y1="57" :x2="576" :y2="57" color="#93a6bd" :width="2" />
<rect x="584" y="30" width="120" height="54" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="1.8" />
<text x="644" y="64" text-anchor="middle" fill="#e9d5ff" style="font-size: 14px" font-weight="800">Replicas</text>
<ScArrow :x1="712" :y1="57" :x2="764" :y2="57" color="#93a6bd" :width="2" />
<rect x="772" y="30" width="128" height="54" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
<text x="836" y="64" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Consumer</text>
</g>

<!-- three questions -->
<g class="sc-in" style="--d:.24s">
<rect x="20" y="120" width="288" height="120" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.8" />
<text x="164" y="168" text-anchor="middle" fill="#fecaca" style="font-size: 15px" font-weight="800">1. Where can</text>
<text x="164" y="196" text-anchor="middle" fill="#fecaca" style="font-size: 15px" font-weight="800">corruption happen?</text>
</g>
<g class="sc-in" style="--d:.36s">
<rect x="316" y="120" width="288" height="120" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.8" />
<text x="460" y="168" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">2. How will we</text>
<text x="460" y="196" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">detect it?</text>
</g>
<g class="sc-in" style="--d:.48s">
<rect x="612" y="120" width="288" height="120" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="1.8" />
<text x="756" y="168" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">3. What happens when</text>
<text x="756" y="196" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">verification fails?</text>
</g>
</svg>

<!--
<div dir="rtl">

برگردیم به مسیر تولیدکننده تا مصرف‌کننده. همین سه سؤال جمع‌بندی کل جلسه‌اند: فساد کجا می‌تواند رخ بدهد؟ چطور تشخیصش می‌دهیم؟ و وقتی تأیید شکست می‌خورد چه می‌کنیم؟

برای سؤال اول، نویز شبکه، حافظه‌ی میانی، ⁨Bit Rot⁩ و ⁨Misdirected Writes⁩ را به یاد بیاورید. برای سؤال دوم، از ⁨Parity⁩ و ⁨CRC⁩ برای خطای تصادفی تا ⁨SHA-256⁩ با ⁨Digest⁩ مورد اعتماد، و چک‌های انت‌به‌انتها در لایه‌های مختلف را انتخاب کنید؛ با این قیدها که تطبیق ⁨Checksum⁩ تضمین قطعی یکسانی نیست، ⁨CRC⁩ جلوی مهاجم را نمی‌گیرد، و ⁨Hash⁩ بدون مقدار مورد انتظارِ قابل‌اعتماد مبدأ را ثابت نمی‌کند.

برای سؤال سوم، ارسال مجدد، خواندن از ⁨Replica⁩، علامت‌زدنِ غیرقابل‌دسترس، هشدار، ⁨Scrubbing⁩، و در مقیاس بزرگ‌تر مقایسه‌ی درختی را داشته باشید. تعمیر همیشه به یک کپی سالم یا سازوکار بازیابی جداگانه نیاز دارد.

از خودتان بپرسید: در سیستمی که همین حالا روی آن کار می‌کنید، این سه سؤال کجا هنوز بی‌جواب مانده‌اند؟ ممنون که تا پایان این جلسه همراه بودید.

</div>
-->
