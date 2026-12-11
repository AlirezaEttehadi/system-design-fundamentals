---
theme: default
title: TCP vs UDP
info: |
  TCP vs UDP — System Design Fundamentals, Session 12.
  A Persian-narrated educational video covering TCP, UDP, and QUIC: transport trade-offs,
  reliability and ordering, flow and congestion control, datagrams, HTTP/3, and how to choose.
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
  ogTitle: TCP vs UDP
  ogDescription: Reliability, latency, and the transport choice
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 12</div>
<h1 style="font-size: 3.6rem; line-height: 1.02">TCP vs UDP</h1>
<div class="mt-3 text-xl muted leading-snug">Reliability, latency, and the transport choice</div>
<div class="mt-5 flex flex-col gap-2.5 text-sm">
<div class="flex items-center gap-2.5">
<span class="sc-chip teal" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">TCP</span>
<span style="color: #d5e0ee">Complete, ordered byte stream</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip gold" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">UDP</span>
<span style="color: #d5e0ee">Independent, timely datagrams</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip good" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">QUIC</span>
<span style="color: #d5e0ee">Reliability and streams over UDP</span>
</div>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 480 340" class="sc-svg">
<g class="sc-in" style="--d:.1s">
<ScGlyph kind="user" :x="70" :y="100" :scale="0.78" label="App" :labelSize="13" />
</g>
<g class="sc-in" style="--d:.25s">
<path d="M118 78 C210 30, 270 30, 360 78" fill="none" stroke="#5eead4" stroke-width="2.6" />
<path d="M118 122 C210 170, 270 170, 360 122" fill="none" stroke="#f4c14a" stroke-width="2.6" />
<text x="240" y="48" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Reliable path</text>
<text x="240" y="188" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Timely path</text>
</g>
<g class="sc-in" style="--d:.4s">
<ScGlyph kind="app" :x="410" :y="100" :scale="0.78" label="Peer" :labelSize="13" />
</g>
<g class="sc-in" style="--d:.55s">
<rect x="70" y="230" width="340" height="72" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.6" />
<text x="240" y="260" text-anchor="middle" fill="#93a6bd" style="font-size: 11px" font-weight="700" letter-spacing="1.2">TRANSPORT CHOICE</text>
<text x="240" y="284" text-anchor="middle" fill="#eaf0f8" style="font-size: 16px" font-weight="700">TCP · UDP · QUIC</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام، خوش اومدید به جلسه‌ی دوازدهم ⁦System Design Fundamentals⁩. جلسه‌های قبل لایه‌های شبکه و آدرس‌های ⁦IP⁩ رو دیدیم. حالا می‌رسیم به لایه‌ی حمل، همون ⁦Transport⁩. این‌جا انتخاب بین ⁦TCP⁩ و ⁦UDP⁩ و ⁦QUIC⁩ واقعاً شروع می‌شه.

سؤال این ویدیو ساده‌ست، ولی جوابش طراحی سیستم رو شکل می‌ده. وقتی داده دیر می‌رسه یا گم می‌شه، اپلیکیشن باید چیکار کنه؟ صبر کنه تا همه‌چیز کامل و مرتب تحویل بشه، یا با داده‌ی تازه جلو بره و از دست رفتن رو قبول کنه؟

توی این جلسه می‌بینیم هر پروتکل چه تضمینی می‌ده، چه هزینه‌ای می‌گیره، و کجا ⁦QUIC⁩ تصویر رو عوض می‌کنه. قرار نیست یکی رو برنده‌ی مطلق بدونیم. فقط می‌خوایم اینو بدونید: انتخاب ⁦Transport⁩ یعنی انتخاب رفتار سیستم وقتی یه چیزی خراب می‌شه.

</div>
-->

---
layout: default
class: sc
section: Foundations
---

<div class="sc-kicker">Stack Position</div>

# Where Transport Fits

<div class="sc-lead"><b>IP</b> finds the machine; a <b>port</b> finds the application — both TCP and UDP use ports.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<rect x="20" y="18" width="520" height="58" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="40" y="54" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Application</text>
<text x="520" y="54" text-anchor="end" fill="#e0e7ff" style="font-size: 14px" font-weight="600">HTTP · DNS · database protocols</text>

<rect x="20" y="90" width="520" height="58" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="1.8" />
<text x="40" y="126" fill="#fde68a" style="font-size: 15px" font-weight="800">Transport</text>
<text x="520" y="126" text-anchor="end" fill="#fef3c7" style="font-size: 14px" font-weight="600">TCP | UDP</text>

<rect x="20" y="162" width="520" height="58" rx="12" fill="rgba(94,234,212,0.13)" stroke="#5eead4" stroke-width="1.8" />
<text x="40" y="198" fill="#99f6e4" style="font-size: 15px" font-weight="800">Network</text>
<text x="520" y="198" text-anchor="end" fill="#ccfbf1" style="font-size: 14px" font-weight="600">IP</text>

<rect x="580" y="28" width="320" height="186" rx="16" fill="rgba(16,27,43,0.92)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="740" y="58" text-anchor="middle" fill="#7dd3fc" style="font-size: 13px" font-weight="800">ONE MACHINE</text>
<rect x="610" y="78" width="260" height="36" rx="9" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" stroke-width="1.4" />
<text x="740" y="101" text-anchor="middle" fill="#e0e7ff" style="font-size: 13px" font-weight="700">HTTPS :443</text>
<rect x="610" y="126" width="260" height="36" rx="9" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="1.4" />
<text x="740" y="149" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">PostgreSQL :5432</text>
<rect x="610" y="174" width="260" height="24" rx="8" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.2" />
<text x="740" y="191" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="600">IP → machine · port → application</text>
</svg>

<!--
<div dir="rtl">

بذارید اول ببینیم ⁦Transport⁩ کجای پشته‌ی شبکه می‌شینه. لایه‌ی ⁦Application⁩ چیزهایی مثل ⁦HTTP⁩ و ⁦DNS⁩ و پروتکل‌های دیتابیس رو نگه می‌داره. زیرش ⁦Transport⁩ می‌شینه. این‌جا معمولاً بین ⁦TCP⁩ و ⁦UDP⁩ انتخاب می‌کنید. پایین‌تر، لایه‌ی ⁦Network⁩ با ⁦IP⁩ کار می‌کنه.

نقش‌ها جداست. ⁦IP⁩ بسته رو به یه ماشین می‌رسونه. ولی روی همون ماشین ممکنه چند تا سرویس همزمان بالا باشه. ⁦Port⁩ می‌گه بسته مال کدوم اپلیکیشنه. هم ⁦TCP⁩ و هم ⁦UDP⁩ از ⁦Port⁩ استفاده می‌کنن. مثلاً ⁦HTTPS⁩ معمولاً روی ۴۴۳ گوش می‌ده و ⁦PostgreSQL⁩ روی ۵۴۳۲. بدون ⁦Port⁩، فقط رسیدن به ماشین کافی نیست.

</div>
-->

---
layout: default
class: sc
section: Foundations
---

<div class="sc-kicker">Design Question</div>

# The Core Trade-off

<div class="sc-lead">Protocol choice follows <b>application needs</b> — not a blanket claim that one protocol is faster.</div>

<svg viewBox="0 0 920 236" class="sc-svg mt-1">
<rect x="20" y="20" width="420" height="196" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="1.8" />
<text x="230" y="52" text-anchor="middle" fill="#99f6e4" style="font-size: 16px" font-weight="800">Complete, ordered bytes</text>
<rect x="60" y="78" width="56" height="36" rx="8" fill="rgba(94,234,212,0.2)" stroke="#5eead4" stroke-width="1.4" />
<text x="88" y="101" text-anchor="middle" fill="#ccfbf1" style="font-size: 14px" font-weight="700">1</text>
<rect x="130" y="78" width="56" height="36" rx="8" fill="rgba(94,234,212,0.2)" stroke="#5eead4" stroke-width="1.4" />
<text x="158" y="101" text-anchor="middle" fill="#ccfbf1" style="font-size: 14px" font-weight="700">2</text>
<rect x="200" y="78" width="56" height="36" rx="8" fill="rgba(248,113,113,0.18)" stroke="#f87171" stroke-width="1.4" stroke-dasharray="5 4" />
<text x="228" y="101" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="700">3</text>
<rect x="270" y="78" width="56" height="36" rx="8" fill="rgba(147,166,189,0.12)" stroke="#93a6bd" stroke-width="1.3" />
<text x="298" y="101" text-anchor="middle" fill="#93a6bd" style="font-size: 14px" font-weight="700">4</text>
<text x="230" y="150" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" font-weight="600">Wait → recover → deliver in order</text>
<text x="230" y="186" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Every byte matters</text>

<text x="460" y="118" text-anchor="middle" fill="#f4c14a" style="font-size: 28px" font-weight="800">↔</text>

<rect x="500" y="20" width="400" height="196" rx="16" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-width="1.8" />
<text x="700" y="52" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="800">Fresh, timely data</text>
<rect x="540" y="78" width="56" height="36" rx="8" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" stroke-width="1.4" />
<text x="568" y="101" text-anchor="middle" fill="#fef3c7" style="font-size: 14px" font-weight="700">1</text>
<rect x="610" y="78" width="56" height="36" rx="8" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" stroke-width="1.4" />
<text x="638" y="101" text-anchor="middle" fill="#fef3c7" style="font-size: 14px" font-weight="700">2</text>
<rect x="680" y="78" width="56" height="36" rx="8" fill="rgba(248,113,113,0.12)" stroke="#f87171" stroke-width="1.3" stroke-dasharray="5 4" />
<text x="708" y="101" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">lost</text>
<rect x="750" y="78" width="56" height="36" rx="8" fill="rgba(244,193,74,0.28)" stroke="#f4c14a" stroke-width="1.6" />
<text x="778" y="101" text-anchor="middle" fill="#fef3c7" style="font-size: 14px" font-weight="700">4</text>
<text x="700" y="150" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" font-weight="600">Keep moving with what arrived</text>
<text x="700" y="186" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Late may be useless</text>
</svg>

<div class="sc-card mt-2" style="padding: 0.7rem 1rem; text-align: center">
<div class="sc-card-title" style="font-size: 1.1rem; color: #f4c14a">What must happen when data is late or lost?</div>
</div>

<!--
<div dir="rtl">

هسته‌ی این مقایسه یه ⁦trade-off⁩ ساده‌ست. بعضی اپلیکیشن‌ها بایت کامل و مرتب می‌خوان. بعضی‌ها داده‌ی تازه و به‌موقع می‌خوان. سؤال درست اینه که وقتی داده دیر می‌رسه یا گم می‌شه، سیستم شما باید چیکار کنه. «کدوم پروتکل سریع‌تره؟» سؤال طراحی نیست.

اگه فایل دارید، یا نتیجه‌ی ⁦SQL⁩، یا بدنه‌ی ⁦HTTP⁩، معمولاً ارزشش رو داره که صبر کنید تا بازیابی بشه. اگه صوت زنده دارید یا وضعیت لحظه‌ای بازی، داده‌ی دیررس ممکنه دیگه به درد نخوره. پس پروتکل رو از نیاز اپلیکیشن انتخاب می‌کنیم. یه حرف کلی که یکی همیشه سریع‌تره، جواب این سؤال نیست.

</div>
-->

---
layout: default
class: sc
section: TCP
---

<div class="sc-kicker">Connection Setup</div>

# TCP Starts with a Handshake

<div class="sc-lead">Three steps create shared state before the useful byte stream begins.</div>

<svg viewBox="0 0 920 268" class="sc-svg mt-1">
<text x="120" y="36" text-anchor="middle" fill="#7dd3fc" style="font-size: 15px" font-weight="800">Client</text>
<text x="800" y="36" text-anchor="middle" fill="#a5b4fc" style="font-size: 15px" font-weight="800">Server</text>
<line x1="120" y1="48" x2="120" y2="250" stroke="#2a3f5c" stroke-width="2" />
<line x1="800" y1="48" x2="800" y2="250" stroke="#2a3f5c" stroke-width="2" />

<g v-click="1">
<ScArrow :x1="130" :y1="78" :x2="790" :y2="78" color="#5eead4" :width="2.4" flow label="SYN (seq=x)" :ly="-14" :labelSize="14" />
</g>
<g v-click="2">
<ScArrow :x1="790" :y1="128" :x2="130" :y2="128" color="#f4c14a" :width="2.4" flow label="SYN-ACK (seq=y, ack=x+1)" :ly="-14" :labelSize="14" />
</g>
<g v-click="3">
<ScArrow :x1="130" :y1="178" :x2="790" :y2="178" color="#a5b4fc" :width="2.4" flow label="ACK (seq=x+1, ack=y+1)" :ly="-14" :labelSize="14" />
</g>
<g v-click="4">
<rect x="280" y="214" width="360" height="40" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="1.8" />
<text x="460" y="240" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">Connection established</text>
</g>
</svg>

<!--
<div dir="rtl">

⁦TCP⁩ قبل از این‌که داده‌ی مفید بفرسته، با یه ⁦Handshake⁩ سه‌مرحله‌ای وضعیت اتصال رو می‌سازه. کلاینت یه ⁦SYN⁩ می‌فرسته، با شماره‌ی توالی اولیه‌ی خودش، مثلاً ⁦seq=x⁩. سرور با ⁦SYN-ACK⁩ جواب می‌ده. هم شماره‌ی خودش رو می‌گه، ⁦seq=y⁩، هم دریافت کلاینت رو با ⁦ack=x+1⁩ تأیید می‌کنه. کلاینت هم با ⁦ACK⁩ نهایی، دریافت سرور رو با ⁦ack=y+1⁩ تأیید می‌کنه.

از این لحظه دو طرف یه ⁦Connection⁩ با وضعیت مشترک دارن. این ⁦Setup⁩ یه هزینه داره. قبل از بایت‌های مفید باید این رفت‌وبرگشت‌ها انجام بشه. توی عمل، تکنیک‌هایی مثل استفاده‌ی مجدد از اتصال می‌تونن هزینه‌ی عملی ⁦Setup⁩ رو کم کنن. ولی یه عدد ثابت صرفه‌جویی رو تضمین نمی‌کنن.

</div>
-->

---
layout: default
class: sc
section: TCP
---

<div class="sc-kicker">Loss Recovery</div>

# TCP Recovers Missing Data

<div class="sc-lead"><b>Sequence numbers</b> and <b>acknowledgments</b> let TCP detect gaps, retransmit, and deliver a complete stream.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<text x="80" y="34" text-anchor="middle" fill="#7dd3fc" style="font-size: 14px" font-weight="800">Sender</text>
<text x="840" y="34" text-anchor="middle" fill="#a5b4fc" style="font-size: 14px" font-weight="800">Receiver</text>
<line x1="80" y1="44" x2="80" y2="230" stroke="#2a3f5c" stroke-width="2" />
<line x1="840" y1="44" x2="840" y2="230" stroke="#2a3f5c" stroke-width="2" />

<ScArrow :x1="90" :y1="70" :x2="830" :y2="70" color="#5eead4" :width="2.2" flow label="seq=1000, len=500" :ly="-12" :labelSize="13" />
<path d="M90 118 C280 90, 560 150, 700 130" fill="none" stroke="#f87171" stroke-width="2.2" stroke-dasharray="6 5" />
<text x="430" y="108" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">seq=1500, len=500  ·  LOST</text>
<ScArrow :x1="90" :y1="150" :x2="830" :y2="150" color="#5eead4" :width="2.2" flow label="seq=2000, len=500" :ly="-12" :labelSize="13" />
<ScArrow :x1="830" :y1="190" :x2="90" :y2="190" color="#f4c14a" :width="2.2" flow label="ACK 1500  (gap detected)" :ly="-12" :labelSize="13" />
<ScArrow :x1="90" :y1="226" :x2="830" :y2="226" color="#34d399" :width="2.4" flow label="Retransmit seq=1500 → then ACK 2500" :ly="-12" :labelSize="13" />
</svg>

<div class="sc-chips mt-2">
<span class="sc-chip teal" style="font-size: 0.9rem">Detect gap</span>
<span class="sc-chip gold" style="font-size: 0.9rem">Retransmit</span>
<span class="sc-chip good" style="font-size: 0.9rem">Deliver complete stream</span>
</div>

<!--
<div dir="rtl">

بعد از این‌که اتصال برقرار شد، ⁦TCP⁩ بایت‌ها رو با ⁦Sequence Number⁩ دنبال می‌کنه. گیرنده با ⁦Acknowledgment⁩ می‌گه تا کجا داده‌ی مرتب رسیده. اگه یه ⁦Segment⁩ گم بشه، شکاف دیده می‌شه. فرستنده دوباره می‌فرسته و در نهایت ⁦Stream⁩ کامل به اپلیکیشن می‌رسه.

مثال کوتاه اسلاید رو ببینید. یه قطعه با ⁦seq=1000, len=500⁩ می‌رسه. قطعه‌ی بعدی گم می‌شه. قطعه‌ی بعدتر می‌رسه. گیرنده فاصله رو می‌فهمه، فرستنده دوباره می‌فرسته، و وقتی شکاف پر شد جریان کامل تحویل داده می‌شه. همه‌ی این کار زیر لایه‌ی اپلیکیشن انجام می‌شه. اپ فقط یه جریان کامل می‌بینه.

</div>
-->

---
layout: default
class: sc
section: TCP
---

<div class="sc-kicker">Ordering Cost</div>

# Order Has a Waiting Cost

<div class="sc-lead">Network arrival is not the same as <b>in-order delivery</b> to the application.</div>

<svg viewBox="0 0 920 248" class="sc-svg mt-1">
<text x="460" y="28" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" font-weight="700">BYTES ON THE WIRE / IN THE RECEIVER</text>
<rect x="40" y="48" width="70" height="44" rx="10" fill="rgba(94,234,212,0.2)" stroke="#5eead4" stroke-width="1.6" />
<text x="75" y="76" text-anchor="middle" fill="#ccfbf1" style="font-size: 16px" font-weight="800">1</text>
<rect x="130" y="48" width="70" height="44" rx="10" fill="rgba(94,234,212,0.2)" stroke="#5eead4" stroke-width="1.6" />
<text x="165" y="76" text-anchor="middle" fill="#ccfbf1" style="font-size: 16px" font-weight="800">2</text>
<rect x="220" y="48" width="70" height="44" rx="10" fill="rgba(248,113,113,0.16)" stroke="#f87171" stroke-width="1.8" stroke-dasharray="5 4" />
<text x="255" y="76" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">3?</text>
<rect x="310" y="48" width="70" height="44" rx="10" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" stroke-width="1.6" />
<text x="345" y="76" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="800">4</text>
<rect x="400" y="48" width="70" height="44" rx="10" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" stroke-width="1.6" />
<text x="435" y="76" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="800">5</text>
<rect x="490" y="48" width="70" height="44" rx="10" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" stroke-width="1.6" />
<text x="525" y="76" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="800">6</text>

<rect x="600" y="42" width="280" height="120" rx="14" fill="rgba(21,35,56,0.95)" stroke="#f4c14a" stroke-width="1.6" />
<text x="740" y="70" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">RECEIVER BUFFER</text>
<text x="740" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Later bytes wait here</text>
<text x="740" y="128" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="600">4 · 5 · 6 held for gap</text>

<rect x="40" y="180" width="840" height="48" rx="12" fill="rgba(248,113,113,0.1)" stroke="#f87171" stroke-width="1.6" />
<text x="460" y="210" text-anchor="middle" fill="#fecaca" style="font-size: 15px" font-weight="700">Application waits for the missing bytes · TCP stream head-of-line blocking</text>
</svg>

<!--
<div dir="rtl">

این‌جا دو تا چیز رو از هم جدا کنیم. رسیدن بسته به گیرنده روی شبکه، با تحویل مرتب به اپلیکیشن فرق داره. ممکنه بایت‌های ۴ و ۵ و ۶ زودتر برسن. ولی چون ۳ گم شده، گیرنده‌ی ⁦TCP⁩ اون‌ها رو توی بافر نگه می‌داره و اپلیکیشن هنوز منتظر می‌مونه. به این می‌گیم ⁦Head-of-line blocking⁩ توی ⁦Stream⁩ مربوط به ⁦TCP⁩.

این صبر بی‌دلیل نیست. برای فایل، نتیجه‌ی ⁦SQL⁩، یا بدنه‌ی ⁦HTTP⁩، ترتیب و کامل بودن مهمه. تحویل درهم معمولاً بدتر از یه کم تأخیر برای پر شدن شکافه. پس ⁦Ordering⁩ یه هزینه‌ی انتظار داره. ولی برای خیلی از ترافیک‌های بک‌اند همون چیزیه که می‌خوایم.

</div>
-->

---
layout: default
class: sc
section: TCP
---

<div class="sc-kicker">Receiver Capacity</div>

# Flow Control Protects the Receiver

<div class="sc-lead">The advertised <b>receive window</b> limits how much data can be outstanding.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<ScGlyph kind="user" :x="90" :y="110" :scale="0.85" label="Fast sender" :labelSize="13" />
<ScGlyph kind="app" :x="830" :y="110" :scale="0.85" label="Slow receiver" :labelSize="13" />
<ScArrow :x1="140" :y1="100" :x2="770" :y2="100" color="#5eead4" :width="2.6" flow label="Data in flight" :ly="-14" :labelSize="14" />
<rect x="250" y="150" width="420" height="78" rx="14" fill="rgba(21,35,56,0.95)" stroke="#f4c14a" stroke-width="1.7" />
<text x="460" y="180" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">RECEIVE WINDOW</text>
<text x="460" y="208" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="600">Available buffer space · smaller window → less data in flight</text>
</svg>

<div class="sc-grid-3 mt-2">
<div class="sc-card" style="padding: 0.7rem 1rem">
<div class="sc-card-title" style="font-size: 1.05rem; color: #5eead4">Receive window</div>
<div class="sc-card-sub" style="font-size: 0.9rem">Advertised by the receiver</div>
</div>
<div class="sc-card" style="padding: 0.7rem 1rem">
<div class="sc-card-title" style="font-size: 1.05rem; color: #f4c14a">Buffer space</div>
<div class="sc-card-sub" style="font-size: 0.9rem">How much it can still accept</div>
</div>
<div class="sc-card" style="padding: 0.7rem 1rem">
<div class="sc-card-title" style="font-size: 1.05rem; color: #a5b4fc">In flight</div>
<div class="sc-card-sub" style="font-size: 0.9rem">Shrunk when the window shrinks</div>
</div>
</div>

<!--
<div dir="rtl">

حتی اگه شبکه سالم باشه، یه گیرنده‌ی کند می‌تونه زیر فشار یه فرستنده‌ی سریع غرق بشه. ⁦TCP⁩ برای این مشکل ⁦Flow Control⁩ داره. گیرنده یه ⁦Receive Window⁩ اعلام می‌کنه که نشون می‌ده چقدر فضای بافر آزاد داره.

هرچی این پنجره کوچیک‌تر بشه، داده‌ی در حال انتقال، همون ⁦Data in flight⁩، هم کمتر می‌شه. یعنی فرستنده قبل از این‌که گیرنده‌ی کند پر بشه، سرعتش رو با ظرفیت واقعی گیرنده هماهنگ می‌کنه. این مکانیزم از گیرنده محافظت می‌کنه. محافظت از کل شبکه بحث دیگه‌ایه، به اسم ⁦Congestion Control⁩.

</div>
-->

---
layout: default
class: sc
section: TCP
---

<div class="sc-kicker">Network Health</div>

# Congestion Control Protects the Network

<div class="sc-lead"><b>Flow control</b> protects the receiver; <b>congestion control</b> protects the shared path.</div>

<svg viewBox="0 0 920 236" class="sc-svg mt-1">
<rect x="20" y="20" width="420" height="196" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="1.8" />
<text x="230" y="54" text-anchor="middle" fill="#99f6e4" style="font-size: 16px" font-weight="800">Flow control</text>
<ScGlyph kind="app" :x="230" :y="120" :scale="0.8" label="Receiver buffer" :labelSize="13" />
<text x="230" y="188" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="600">Limit = receive window</text>

<rect x="480" y="20" width="420" height="196" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="1.8" />
<text x="690" y="54" text-anchor="middle" fill="#fecdd3" style="font-size: 16px" font-weight="800">Congestion control</text>
<ScGlyph kind="lb" :x="690" :y="120" :scale="0.8" label="Shared network path" :labelSize="13" />
<text x="690" y="188" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="600">Congestion window adapts</text>
</svg>

<div class="sc-chips mt-2">
<span class="sc-chip good" style="font-size: 0.88rem">Healthy path → increase</span>
<span class="sc-chip bad" style="font-size: 0.88rem">Congestion signals → reduce</span>
<span class="sc-chip gold" style="font-size: 0.88rem">Examples: Reno · CUBIC · BBR</span>
</div>

<!--
<div dir="rtl">

⁦Congestion⁩ یعنی مسیر مشترک شبکه بیشتر از ظرفیتش بار می‌بینه. صف‌ها پر می‌شن، تأخیر بالا می‌ره، و بسته‌ها ممکنه دور ریخته بشن. ⁦TCP⁩ با ⁦Congestion Window⁩ به این وضعیت واکنش نشون می‌ده. وقتی مسیر سالم به نظر می‌رسه پنجره رو بزرگ‌تر می‌کنه، و وقتی سیگنال ازدحام می‌بینه کمش می‌کنه.

فرق کلیدی اینه. ⁦Flow Control⁩ از بافر گیرنده محافظت می‌کنه. ⁦Congestion Control⁩ از خود شبکه. الگوریتم‌هایی مثل ⁦Reno⁩ و ⁦CUBIC⁩ و ⁦BBR⁩ نمونه‌هایی از این سازوکارن. قرار نیست همه دقیقاً یکسان رفتار کنن. مهم اینه که بدونید دو تا مکانیزم، دو تا هدف جدا دارن.

</div>
-->

---
layout: default
class: sc
section: TCP
---

<div class="sc-kicker">Stream Semantics</div>

# TCP Is a Byte Stream

<div class="sc-lead">Ordered bytes, <b>not</b> message boundaries — the application must frame its own messages.</div>

<svg viewBox="0 0 920 236" class="sc-svg mt-1">
<text x="160" y="34" text-anchor="middle" fill="#7dd3fc" style="font-size: 13px" font-weight="800">THREE WRITES</text>
<rect x="40" y="50" width="80" height="40" rx="9" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="80" y="76" text-anchor="middle" fill="#e0f2fe" style="font-size: 13px" font-weight="700">W1</text>
<rect x="130" y="50" width="80" height="40" rx="9" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="170" y="76" text-anchor="middle" fill="#e0f2fe" style="font-size: 13px" font-weight="700">W2</text>
<rect x="220" y="50" width="80" height="40" rx="9" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="260" y="76" text-anchor="middle" fill="#e0f2fe" style="font-size: 13px" font-weight="700">W3</text>

<ScArrow :x1="320" :y1="70" :x2="420" :y2="70" color="#f4c14a" :width="2.3" />
<rect x="430" y="42" width="220" height="56" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.7" />
<text x="540" y="76" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">TCP BYTE STREAM</text>

<ScArrow :x1="660" :y1="70" :x2="740" :y2="70" color="#a5b4fc" :width="2.3" />
<text x="830" y="34" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">READS ≠ WRITES</text>
<rect x="750" y="50" width="70" height="40" rx="9" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="785" y="76" text-anchor="middle" fill="#e0e7ff" style="font-size: 12px" font-weight="700">R big</text>
<rect x="830" y="50" width="70" height="40" rx="9" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="865" y="76" text-anchor="middle" fill="#e0e7ff" style="font-size: 12px" font-weight="700">R small</text>

<rect x="40" y="140" width="840" height="76" rx="14" fill="rgba(21,35,56,0.94)" stroke="#2a3f5c" stroke-width="1.6" />
<text x="460" y="172" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" font-weight="700">APPLICATION FRAMING</text>
<text x="460" y="198" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-weight="700">length prefix  |  delimiter  |  structured format</text>
</svg>

<!--
<div dir="rtl">

⁦TCP⁩ برای شما مرز پیام نگه نمی‌داره. فقط یه جریان مرتب از بایت‌ها می‌ده. یعنی سه بار ⁦Write⁩ لزوماً سه بار ⁦Read⁩ جداگانه نمی‌سازه. ممکنه چند تا پیام توی یه خواندن قاطی بشن، یا یه پیام توی چند تا خواندن خرد بشه.

برای همین پروتکل اپلیکیشن باید خودش ⁦Framing⁩ تعریف کنه. مثلاً ⁦Length Prefix⁩، یه ⁦Delimiter⁩، یا یه قالب ساخت‌یافته. بدون این قرارداد، گیرنده نمی‌دونه یه پیام کجا تموم می‌شه و پیام بعدی از کجا شروع می‌شه. این محدودیت ⁦TCP⁩ نیست. این مدل ⁦Byte Stream⁩ ـه.

</div>
-->

---
layout: default
class: sc
section: TCP
---

<div class="sc-kicker">Guarantee Limits</div>

# TCP's Guarantee Has Limits

<div class="sc-lead">Bytes delivered still does <b>not</b> prove that a business operation succeeded.</div>

<svg viewBox="0 0 920 236" class="sc-svg mt-1">
<rect x="20" y="18" width="540" height="200" rx="16" fill="rgba(16,27,43,0.92)" stroke="#fb7185" stroke-width="1.8" />
<text x="290" y="48" text-anchor="middle" fill="#fecdd3" style="font-size: 14px" font-weight="800">AMBIGUOUS OUTCOME</text>
<ScGlyph kind="db" :x="120" :y="110" :scale="0.75" label="Commit done" :labelSize="12" />
<path d="M180 100 C280 70, 360 70, 460 100" fill="none" stroke="#f87171" stroke-width="2.2" stroke-dasharray="6 5" />
<text x="320" y="78" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">response lost</text>
<ScGlyph kind="user" :x="500" :y="110" :scale="0.75" label="Client unsure" :labelSize="12" />
<text x="290" y="188" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="600">Timeouts · retries · idempotency keys · duplicate handling</text>

<rect x="590" y="18" width="310" height="90" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="1.6" />
<text x="745" y="52" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">FIN</text>
<text x="745" y="80" text-anchor="middle" fill="#d1fae5" style="font-size: 13px" font-weight="600">Graceful close</text>
<rect x="590" y="128" width="310" height="90" rx="14" fill="rgba(248,113,113,0.1)" stroke="#f87171" stroke-width="1.6" />
<text x="745" y="162" text-anchor="middle" fill="#fecaca" style="font-size: 15px" font-weight="800">RST</text>
<text x="745" y="190" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="600">Abrupt close</text>
</svg>

<!--
<div dir="rtl">

یه هشدار مهم. تحویل بایت‌ها روی ⁦TCP⁩ یعنی موفقیت عملیات کسب‌وکار نیست. فرض کنید تراکنش توی دیتابیس ⁦Commit⁩ شده، ولی پاسخ توی راه گم می‌شه. کلاینت ⁦Timeout⁩ می‌بینه و نمی‌دونه کار انجام شده یا نه.

برای همین به ⁦Timeout⁩ و ⁦Retry⁩ و ⁦Idempotency Key⁩ و مدیریت ⁦Duplicate⁩ نیاز دارید. بستن اتصال هم به‌تنهایی کافی نیست. ⁦FIN⁩ یعنی بستن آروم. ⁦RST⁩ یعنی قطع ناگهانی. هیچ‌کدوم به‌تنهایی ثابت نمی‌کنن عملیات تجاری موفق بوده. لایه‌ی اپلیکیشن هنوز باید ابهام نتیجه رو هندل کنه.

</div>
-->

---
layout: default
class: sc
section: TCP
---

<div class="sc-kicker">Fit</div>

# Where TCP Fits

<div class="sc-lead">Choose TCP when you need <b>reliable, ordered</b> backend traffic.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<rect x="20" y="20" width="210" height="210" rx="16" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.7" />
<text x="125" y="58" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Web</text>
<text x="125" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="600">HTTP/1.1</text>
<text x="125" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="600">HTTP/2</text>
<text x="125" y="160" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="600">traditional HTTPS</text>

<rect x="250" y="20" width="210" height="210" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.7" />
<text x="355" y="58" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">Operations</text>
<text x="355" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="600">SSH</text>
<text x="355" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="600">SMTP · IMAP</text>

<rect x="480" y="20" width="210" height="210" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.7" />
<text x="585" y="58" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Databases</text>
<text x="585" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="600">PostgreSQL</text>
<text x="585" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="600">MySQL</text>

<rect x="710" y="20" width="190" height="210" rx="16" fill="rgba(216,180,254,0.1)" stroke="#d8b4fe" stroke-width="1.7" />
<text x="805" y="58" text-anchor="middle" fill="#e9d5ff" style="font-size: 15px" font-weight="800">Services</text>
<text x="805" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="600">standard gRPC</text>
<text x="805" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="600">over HTTP/2</text>
</svg>

<!--
<div dir="rtl">

پس ⁦TCP⁩ کجا خوب جفت می‌شه؟ هرجا ⁦Reliability⁩ و ⁦Ordering⁩ برای ترافیک بک‌اند مهم باشه. وب سنتی با ⁦HTTP/1.1⁩ و ⁦HTTP/2⁩ و ⁦HTTPS⁩ کلاسیک. ابزارهای عملیاتی مثل ⁦SSH⁩ و ⁦SMTP⁩ و ⁦IMAP⁩. دیتابیس‌هایی مثل ⁦PostgreSQL⁩ و ⁦MySQL⁩. و سرویس‌هایی که ⁦gRPC⁩ استاندارد رو روی ⁦HTTP/2⁩ اجرا می‌کنن.

برای ⁦API⁩ ها، آپلود فایل، تراکنش دیتابیس و ارتباط داخلی سرویس‌ها، معمولاً می‌خوایم بایت‌ها کامل و مرتب برسن. این دقیقاً همون قراردادی‌ـه که ⁦TCP⁩ براش ساخته شده. بعداً می‌بینیم کجا این قرارداد کافی نیست، یا هزینه‌اش زیاد می‌شه.

</div>
-->

---
layout: default
class: sc
section: UDP
---

<div class="sc-kicker">Datagram Model</div>

# UDP Sends Datagrams

<div class="sc-lead">Connectionless delivery: independent datagrams, no built-in recovery or reordering.</div>

<svg viewBox="0 0 920 248" class="sc-svg mt-1">
<ScGlyph kind="user" :x="80" :y="110" :scale="0.8" label="Sender" :labelSize="13" />
<ScGlyph kind="app" :x="840" :y="110" :scale="0.8" label="Receiver" :labelSize="13" />
<rect x="180" y="50" width="58" height="36" rx="8" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" stroke-width="1.5" />
<text x="209" y="74" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">A</text>
<rect x="280" y="50" width="58" height="36" rx="8" fill="rgba(248,113,113,0.14)" stroke="#f87171" stroke-width="1.5" stroke-dasharray="5 4" />
<text x="309" y="74" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="800">B lost</text>
<rect x="380" y="50" width="58" height="36" rx="8" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" stroke-width="1.5" />
<text x="409" y="74" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">C</text>
<rect x="480" y="140" width="58" height="36" rx="8" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="509" y="164" text-anchor="middle" fill="#e0e7ff" style="font-size: 14px" font-weight="800">D</text>
<rect x="580" y="90" width="58" height="36" rx="8" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="609" y="114" text-anchor="middle" fill="#e0e7ff" style="font-size: 14px" font-weight="800">E</text>
<text x="460" y="210" text-anchor="middle" fill="#93a6bd" style="font-size: 14px" font-weight="700">No handshake · no automatic retransmit · no TCP-style flow control</text>
</svg>

<div class="sc-chips mt-2">
<span class="sc-chip gold" style="font-size: 0.88rem">No connection handshake</span>
<span class="sc-chip teal" style="font-size: 0.88rem">Independent datagrams</span>
<span class="sc-chip bad" style="font-size: 0.88rem">Loss / reorder stay visible</span>
</div>

<!--
<div dir="rtl">

⁦UDP⁩ مدل ⁦Connectionless⁩ داره. قبل از ارسال، ⁦Handshake⁩ اتصال مثل ⁦TCP⁩ نمی‌سازه. هر ⁦Datagram⁩ مستقل فرستاده می‌شه. اگه یکی گم بشه یا خارج از ترتیب برسه، خود ⁦UDP⁩ اون رو بازیابی یا مرتب نمی‌کنه. ⁦Flow Control⁩ به سبک ⁦TCP⁩ هم نداره.

⁦Connectionless⁩ یعنی اپلیکیشن مالک بازیابی و ترتیبه. این ضعف مطلق نیست. یه طراحی آگاهانه‌ست برای وقتی که می‌خواید کنترل رو بالاتر نگه دارید، یا تازگی داده از کامل بودن مهم‌تر باشه. بعداً می‌بینیم چه امکاناتی هنوز داخل ⁦UDP⁩ هست.

</div>
-->

---
layout: default
class: sc
section: UDP
---

<div class="sc-kicker">Still Useful</div>

# What UDP Still Provides

<div class="sc-lead">UDP is minimal — not featureless. Ports, boundaries, length, and a checksum still matter.</div>

<svg viewBox="0 0 920 248" class="sc-svg mt-1">
<rect x="30" y="24" width="420" height="200" rx="16" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-width="1.8" />
<text x="240" y="58" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="800">UDP header: 8 bytes</text>
<rect x="60" y="84" width="90" height="48" rx="9" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="1.4" />
<text x="105" y="113" text-anchor="middle" fill="#fef3c7" style="font-size: 12px" font-weight="700">Src port</text>
<rect x="160" y="84" width="90" height="48" rx="9" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="1.4" />
<text x="205" y="113" text-anchor="middle" fill="#fef3c7" style="font-size: 12px" font-weight="700">Dst port</text>
<rect x="260" y="84" width="90" height="48" rx="9" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="1.4" />
<text x="305" y="113" text-anchor="middle" fill="#fef3c7" style="font-size: 12px" font-weight="700">Length</text>
<rect x="360" y="84" width="60" height="48" rx="9" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="1.4" />
<text x="390" y="113" text-anchor="middle" fill="#fef3c7" style="font-size: 12px" font-weight="700">Sum</text>
<text x="240" y="180" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="600">Ports · datagram boundaries · length · checksum</text>

<rect x="480" y="24" width="410" height="200" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="1.8" />
<text x="685" y="58" text-anchor="middle" fill="#99f6e4" style="font-size: 16px" font-weight="800">TCP base header: 20 bytes</text>
<text x="685" y="96" text-anchor="middle" fill="#ccfbf1" style="font-size: 14px" font-weight="600">before options</text>
<text x="685" y="150" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Checksum:</text>
<text x="685" y="180" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" font-weight="600">mandatory in IPv6</text>
<text x="685" y="202" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" font-weight="600">optional in IPv4, commonly used</text>
</svg>

<!--
<div dir="rtl">

نباید ⁦UDP⁩ رو بی‌امکانات حساب کنیم. هنوز ⁦Port⁩ می‌ده، مرز ⁦Datagram⁩ می‌ده، ⁦Length⁩ می‌ده، و ⁦Checksum⁩ می‌ده. هدرش فقط ۸ بایت ـه. هدر پایه‌ی ⁦TCP⁩ قبل از ⁦Options⁩ برابر ۲۰ بایت ـه.

قانون ⁦Checksum⁩ هم یه قید داره. توی ⁦IPv6⁩ اجباری‌ـه. توی ⁦IPv4⁩ اختیاری‌ـه، هرچند توی عمل معمولاً استفاده می‌شه. پس ⁦UDP⁩ مینیمال ـه، خالی نیست. فقط بازیابی، مرتب‌سازی و کنترل جریان رو به لایه‌های بالاتر می‌سپره.

</div>
-->

---
layout: default
class: sc
section: UDP
---

<div class="sc-kicker">Above the Datagram</div>

# Reliability Can Live Above UDP

<div class="sc-lead">Applications can add only the behaviors they need — or adopt a higher-level protocol such as QUIC.</div>

<svg viewBox="0 0 920 248" class="sc-svg mt-1">
<rect x="60" y="20" width="800" height="54" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.7" />
<text x="460" y="54" text-anchor="middle" fill="#e0e7ff" style="font-size: 15px" font-weight="700">Application building blocks</text>

<rect x="60" y="90" width="150" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.5" />
<text x="135" y="120" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Sequence #</text>
<text x="135" y="142" text-anchor="middle" fill="#93a6bd" style="font-size: 11px" font-weight="600">loss / reorder</text>

<rect x="230" y="90" width="150" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.5" />
<text x="305" y="120" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Timestamps</text>
<text x="305" y="142" text-anchor="middle" fill="#93a6bd" style="font-size: 11px" font-weight="600">staleness</text>

<rect x="400" y="90" width="150" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="475" y="120" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Acks</text>
<text x="475" y="142" text-anchor="middle" fill="#93a6bd" style="font-size: 11px" font-weight="600">important msgs</text>

<rect x="570" y="90" width="150" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.5" />
<text x="645" y="120" text-anchor="middle" fill="#fecdd3" style="font-size: 13px" font-weight="800">FEC</text>
<text x="645" y="142" text-anchor="middle" fill="#93a6bd" style="font-size: 11px" font-weight="600">media repair</text>

<rect x="740" y="90" width="120" height="70" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="1.5" />
<text x="800" y="120" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="800">Rate / crypto</text>
<text x="800" y="142" text-anchor="middle" fill="#93a6bd" style="font-size: 11px" font-weight="600">control</text>

<rect x="60" y="180" width="800" height="48" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.6" />
<text x="460" y="210" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="700">UDP foundation · encryption options named: DTLS · SRTP · QUIC</text>
</svg>

<!--
<div dir="rtl">

قابل‌اعتماد بودن می‌تونه بالای ⁦UDP⁩ زندگی کنه. برای تشخیص ⁦Loss⁩ یا ⁦Reordering⁩ از ⁦Sequence Number⁩ استفاده می‌کنید. برای کهنگی داده از ⁦Timestamp⁩. برای پیام‌های مهم از ⁦Acknowledgment⁩. و توی رسانه‌ها گاهی از ⁦Forward Error Correction⁩. کنترل نرخ و رمزنگاری هم می‌تونن همین بالا اضافه بشن.

یعنی ⁦UDP⁩ به‌تنهایی ⁦Reliability⁩ نمی‌سازه. ولی به اپلیکیشن اجازه می‌ده فقط همون رفتارهایی رو اضافه کنه که واقعاً لازم داره. یا به جاش یه پروتکل بالاتر مثل ⁦QUIC⁩ رو انتخاب کنه. برای رمزنگاری، منبع این درس از ⁦DTLS⁩ و ⁦SRTP⁩ و ⁦QUIC⁩ اسم می‌بره.

</div>
-->

---
layout: default
class: sc
section: UDP
---

<div class="sc-kicker">Freshness First</div>

# When Freshness Wins

<div class="sc-lead">Late data may be <b>less useful</b> than missing data.</div>

<svg viewBox="0 0 920 236" class="sc-svg mt-1">
<rect x="40" y="30" width="260" height="170" rx="16" fill="rgba(248,113,113,0.08)" stroke="#f87171" stroke-width="1.7" />
<text x="170" y="70" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">OLD PACKET</text>
<text x="170" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size: 28px" font-weight="800">t-2</text>
<text x="170" y="160" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" font-weight="600">Arrives too late</text>

<text x="360" y="120" text-anchor="middle" fill="#f4c14a" style="font-size: 36px" font-weight="800">→</text>

<rect x="420" y="30" width="260" height="170" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="1.7" />
<text x="550" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">FRESH AUDIO</text>
<text x="550" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size: 28px" font-weight="800">now</text>
<text x="550" y="160" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" font-weight="600">Keep the call moving</text>

<rect x="710" y="30" width="170" height="170" rx="16" fill="rgba(21,35,56,0.94)" stroke="#2a3f5c" stroke-width="1.6" />
<text x="795" y="80" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700">ALSO FITS</text>
<text x="795" y="118" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="700">Games</text>
<text x="795" y="144" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="700">WebRTC media</text>
<text x="795" y="170" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="700">DNS / discovery</text>
</svg>

<div class="sc-chips mt-2">
<span class="sc-chip gold" style="font-size: 0.86rem">Voice / video</span>
<span class="sc-chip teal" style="font-size: 0.86rem">Online games</span>
<span class="sc-chip" style="font-size: 0.86rem">Loss-tolerant telemetry</span>
</div>

<!--
<div dir="rtl">

جایی که تازگی برنده می‌شه رو با مثال تماس صوتی ببینید. یه بسته‌ی قدیمی صدا که دیر برسه، معمولاً کمتر از یه بسته‌ی تازه‌ی بعدی به درد می‌خوره. بهتره تماس جلو بره، تا این‌که برای بازیابی یه فریم کهنه منتظر بمونید.

برای همین صوت و ویدیو، بازی‌های آنلاین، رسانه‌ی ⁦WebRTC⁩، بعضی پرسش‌های ⁦DNS⁩، کشف محلی، و تله‌متری که ⁦Loss⁩ رو تحمل می‌کنه سراغ این مدل می‌رن. البته رویدادهای حیاتی بازی هنوز ⁦Reliability⁩ می‌خوان. تازگی برای همه‌چیز کافی نیست و پیام‌های بحرانی باید جدا و مطمئن هندل بشن.

</div>
-->

---
layout: default
class: sc
section: UDP
---

<div class="sc-kicker">Teaching Illustration</div>

# Same Loss, Different Delivery

<div class="sc-lead">Illustration only: six pieces sent; <b>#3 lost</b>. Not a benchmark or fixed network outcome.</div>

<svg viewBox="0 0 920 268" class="sc-svg mt-1">
<text x="230" y="28" text-anchor="middle" fill="#5eead4" style="font-size: 15px" font-weight="800">TCP</text>
<g v-click="1">
<rect x="40" y="46" width="44" height="34" rx="8" fill="rgba(94,234,212,0.2)" stroke="#5eead4" stroke-width="1.4" /><text x="62" y="68" text-anchor="middle" fill="#ccfbf1" style="font-size: 13px" font-weight="800">1</text>
<rect x="94" y="46" width="44" height="34" rx="8" fill="rgba(94,234,212,0.2)" stroke="#5eead4" stroke-width="1.4" /><text x="116" y="68" text-anchor="middle" fill="#ccfbf1" style="font-size: 13px" font-weight="800">2</text>
<rect x="148" y="46" width="44" height="34" rx="8" fill="rgba(248,113,113,0.16)" stroke="#f87171" stroke-width="1.5" stroke-dasharray="4 3" /><text x="170" y="68" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">3</text>
<rect x="202" y="46" width="44" height="34" rx="8" fill="rgba(147,166,189,0.12)" stroke="#93a6bd" stroke-width="1.3" /><text x="224" y="68" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" font-weight="800">4</text>
<rect x="256" y="46" width="44" height="34" rx="8" fill="rgba(147,166,189,0.12)" stroke="#93a6bd" stroke-width="1.3" /><text x="278" y="68" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" font-weight="800">5</text>
<rect x="310" y="46" width="44" height="34" rx="8" fill="rgba(147,166,189,0.12)" stroke="#93a6bd" stroke-width="1.3" /><text x="332" y="68" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" font-weight="800">6</text>
</g>
<g v-click="2">
<text x="230" y="110" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Recover #3 · later bytes wait for in-order delivery</text>
<rect x="148" y="126" width="44" height="34" rx="8" fill="rgba(52,211,153,0.18)" stroke="#34d399" stroke-width="1.6" /><text x="170" y="148" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="800">3'</text>
</g>

<line x1="460" y1="40" x2="460" y2="230" stroke="#2a3f5c" stroke-width="1.6" />

<text x="700" y="28" text-anchor="middle" fill="#f4c14a" style="font-size: 15px" font-weight="800">UDP</text>
<g v-click="1">
<rect x="520" y="46" width="44" height="34" rx="8" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" stroke-width="1.4" /><text x="542" y="68" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">1</text>
<rect x="574" y="46" width="44" height="34" rx="8" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" stroke-width="1.4" /><text x="596" y="68" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">2</text>
<rect x="628" y="46" width="44" height="34" rx="8" fill="rgba(248,113,113,0.16)" stroke="#f87171" stroke-width="1.5" stroke-dasharray="4 3" /><text x="650" y="68" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">3</text>
<rect x="682" y="46" width="44" height="34" rx="8" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" stroke-width="1.4" /><text x="704" y="68" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">4</text>
<rect x="736" y="46" width="44" height="34" rx="8" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" stroke-width="1.4" /><text x="758" y="68" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">5</text>
<rect x="790" y="46" width="44" height="34" rx="8" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" stroke-width="1.4" /><text x="812" y="68" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">6</text>
</g>
<g v-click="3">
<text x="700" y="120" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">No automatic recovery</text>
<text x="700" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="600">Received datagrams stay independent</text>
<text x="700" y="176" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="600">No promise every other piece arrives or stays ordered</text>
</g>

<rect x="40" y="210" width="840" height="40" rx="12" fill="rgba(21,35,56,0.94)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="460" y="236" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="600">Same illustrative loss · different delivery contracts</text>
</svg>

<!--
<div dir="rtl">

این اسلاید یه ⁦Illustration⁩ آموزشی‌ـه. بنچمارک نیست و نتیجه‌ی ثابت شبکه رو هم ادعا نمی‌کنه. شش قطعه فرستاده می‌شه و قطعه‌ی شماره‌ی ۳ گم می‌شه. توی ⁦TCP⁩ پروتکل می‌کوشه ۳ رو بازیابی کنه و بایت‌های بعدی برای تحویل مرتب منتظر می‌مونن.

توی ⁦UDP⁩ بازیابی خودکار وجود نداره و ⁦Datagram⁩ هایی که رسیدن مستقل می‌مونن. این مقایسه رفتار دو تا قرارداد تحویل رو نشون می‌ده. ⁦UDP⁩ همیشه بقیه‌ی قطعه‌ها رو نمی‌رسونه و ترتیبشون رو هم حفظ نمی‌کنه. یه برتری سرعت اندازه‌گیری‌شده رو هم ثابت نمی‌کنه.

</div>
-->

---
layout: default
class: sc
section: QUIC
---

<div class="sc-kicker">Modern Web Path</div>

# HTTP/3 Runs on QUIC

<div class="sc-lead">QUIC builds transport features above UDP and powers HTTP/3.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<rect x="40" y="18" width="420" height="50" rx="11" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.7" />
<text x="250" y="50" text-anchor="middle" fill="#e0e7ff" style="font-size: 16px" font-weight="800">HTTP/3</text>
<rect x="40" y="78" width="420" height="70" rx="11" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.7" />
<text x="250" y="108" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">QUIC</text>
<text x="250" y="132" text-anchor="middle" fill="#d1fae5" style="font-size: 12px" font-weight="600">reliability · flow &amp; congestion control · encryption · streams</text>
<rect x="40" y="158" width="420" height="42" rx="11" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.7" />
<text x="250" y="185" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">UDP</text>
<rect x="40" y="210" width="420" height="32" rx="11" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.7" />
<text x="250" y="231" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">IP</text>

<rect x="520" y="60" width="360" height="130" rx="16" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.7" />
<text x="700" y="110" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" font-weight="700">COMPARE</text>
<text x="700" y="150" text-anchor="middle" fill="#eaf0f8" style="font-size: 16px" font-weight="700">HTTP/1.1 &amp; HTTP/2 → TCP</text>
</svg>

<!--
<div dir="rtl">

⁦HTTP/3⁩ روی ⁦QUIC⁩ اجرا می‌شه. برخلاف ⁦HTTP/1.1⁩ و ⁦HTTP/2⁩ که روی ⁦TCP⁩ می‌شینن، این پشته چهار لایه رو نشون می‌ده. ⁦HTTP/3⁩، بعد ⁦QUIC⁩، بعد ⁦UDP⁩، و در نهایت ⁦IP⁩.

⁦QUIC⁩ ویژگی‌های حمل لازم رو بالای ⁦UDP⁩ می‌سازه. ⁦Reliability⁩، کنترل جریان و ازدحام، رمزنگاری، و ⁦Stream⁩ ها. پس ⁦HTTP/3⁩ فقط یه اسم جدید برای وب نیست. اپلیکیشن وب از یه ⁦Transport⁩ متفاوت استفاده می‌کنه که خودش روی ⁦Datagram⁩ های ⁦UDP⁩ بنا شده.

</div>
-->

---
layout: default
class: sc
section: QUIC
---

<div class="sc-kicker">Setup &amp; Streams</div>

# QUIC Changes Setup and Streams

<div class="sc-lead">Transport and TLS 1.3 are integrated; independent streams reduce cross-stream stalling.</div>

<svg viewBox="0 0 920 248" class="sc-svg mt-1">
<rect x="20" y="18" width="430" height="210" rx="16" fill="rgba(248,113,113,0.07)" stroke="#f87171" stroke-width="1.7" />
<text x="235" y="48" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">HTTP/2 over one TCP stream</text>
<rect x="50" y="74" width="370" height="28" rx="8" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" stroke-width="1.3" />
<text x="235" y="93" text-anchor="middle" fill="#e0e7ff" style="font-size: 12px" font-weight="700">Stream A · B · C share one byte stream</text>
<rect x="50" y="118" width="90" height="28" rx="8" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="1.3" /><text x="95" y="137" text-anchor="middle" fill="#ccfbf1" style="font-size: 12px" font-weight="700">A</text>
<rect x="150" y="118" width="90" height="28" rx="8" fill="rgba(248,113,113,0.16)" stroke="#f87171" stroke-width="1.4" stroke-dasharray="4 3" /><text x="195" y="137" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">B lost</text>
<rect x="250" y="118" width="90" height="28" rx="8" fill="rgba(147,166,189,0.14)" stroke="#93a6bd" stroke-width="1.3" /><text x="295" y="137" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700">C waits</text>
<text x="235" y="190" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="700">One loss can stall the others</text>

<rect x="470" y="18" width="430" height="210" rx="16" fill="rgba(52,211,153,0.07)" stroke="#34d399" stroke-width="1.7" />
<text x="685" y="48" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">QUIC independent streams</text>
<rect x="500" y="74" width="110" height="70" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="1.4" />
<text x="555" y="114" text-anchor="middle" fill="#ccfbf1" style="font-size: 14px" font-weight="800">A ok</text>
<rect x="630" y="74" width="110" height="70" rx="10" fill="rgba(248,113,113,0.12)" stroke="#f87171" stroke-width="1.4" />
<text x="685" y="114" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">B waits</text>
<rect x="760" y="74" width="110" height="70" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="1.4" />
<text x="815" y="114" text-anchor="middle" fill="#ccfbf1" style="font-size: 14px" font-weight="800">C ok</text>
<text x="685" y="190" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="700">Loss on one need not stall others</text>
</svg>

<!--
<div dir="rtl">

⁦QUIC⁩ دو تا تغییر مهم می‌آره. اول، ⁦Transport⁩ و ⁦TLS 1.3⁩ یکی می‌شن. در نتیجه برای برپایی اتصال امن ممکنه رفت‌وبرگشت‌های کمتری لازم باشه. دوم، ⁦Stream⁩ های مستقل داره.

توی ⁦HTTP/2⁩ روی یه ⁦Stream⁩ بایتی ⁦TCP⁩، اگه یه بخش گم بشه می‌تونه بقیه‌ی جریان‌های منطقی رو هم متوقف کنه. توی ⁦QUIC⁩، ⁦Loss⁩ روی یه ⁦Stream⁩ لزوماً بقیه‌ی ⁦Stream⁩ ها رو متوقف نمی‌کنه. ⁦Loss⁩ هنوز مهمه. فقط ⁦Head-of-line blocking⁩ به سبک ⁦Stream⁩ واحد ⁦TCP⁩ این‌جا فرق داره.

</div>
-->

---
layout: default
class: sc
section: QUIC
---

<div class="sc-kicker">Operations</div>

# QUIC Has Deployment Caveats

<div class="sc-lead">A fit to evaluate — not an unconditional upgrade.</div>

<svg viewBox="0 0 920 248" class="sc-svg mt-1">
<ScGlyph kind="user" :x="90" :y="90" :scale="0.78" label="Client" :labelSize="12" />
<rect x="180" y="50" width="160" height="80" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="260" y="85" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Wi‑Fi</text>
<text x="260" y="110" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="600">path A</text>
<text x="370" y="90" text-anchor="middle" fill="#f4c14a" style="font-size: 22px" font-weight="800">→</text>
<rect x="400" y="50" width="160" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="480" y="85" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Cellular</text>
<text x="480" y="110" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="600">path B</text>
<ScGlyph kind="app" :x="680" :y="90" :scale="0.78" label="Server" :labelSize="12" />
<text x="385" y="160" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="700">Connection migration can keep the session</text>

<rect x="120" y="184" width="680" height="46" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.6" />
<text x="460" y="213" text-anchor="middle" fill="#fecdd3" style="font-size: 14px" font-weight="700">Some networks block or degrade UDP · monitor · roll out carefully · fall back to TCP-based HTTP</text>
</svg>

<!--
<div dir="rtl">

⁦QUIC⁩ یه مزیت عملی جالب داره به اسم ⁦Connection Migration⁩. وقتی کلاینت از ⁦Wi-Fi⁩ به ⁦Cellular⁩ می‌ره، اتصال می‌تونه حفظ بشه. ولی استقرارش همیشه ساده نیست. بعضی شبکه‌ها ⁦UDP⁩ رو مسدود می‌کنن یا تضعیفش می‌کنن.

پس باید مانیتور کنید، با احتیاط ⁦Roll out⁩ کنید، و مسیر ⁦Fallback⁩ به ⁦HTTP⁩ مبتنی بر ⁦TCP⁩ رو داشته باشید. ⁦QUIC⁩ یه گزینه‌ست که باید ارزیابی‌ش کنید. یه ارتقای بی‌قیدوشرط نیست که همه‌جا بهتر کار کنه.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Choose TCP</div>

# Choose TCP for Complete, Ordered Bytes

<div class="sc-lead">Four questions that usually point to TCP.</div>

<div class="sc-grid-2 mt-3">
<div class="sc-card" style="padding: 1rem 1.15rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-card-title" style="font-size: 1.2rem; color: #99f6e4">Every byte matters</div>
<div class="sc-card-sub" style="font-size: 0.95rem">Payment APIs, database transactions, file uploads</div>
</div>
<div class="sc-card" style="padding: 1rem 1.15rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-card-title" style="font-size: 1.2rem; color: #fde68a">Order matters</div>
<div class="sc-card-sub" style="font-size: 0.95rem">SQL results, HTTP bodies, command streams</div>
</div>
<div class="sc-card" style="padding: 1rem 1.15rem; border-color: rgba(165,180,252,0.45)">
<div class="sc-card-title" style="font-size: 1.2rem; color: #c7d2fe">Stream-oriented protocol</div>
<div class="sc-card-sub" style="font-size: 0.95rem">gRPC over HTTP/2, SSH sessions</div>
</div>
<div class="sc-card" style="padding: 1rem 1.15rem; border-color: rgba(52,211,153,0.45)">
<div class="sc-card-title" style="font-size: 1.2rem; color: #a7f3d0">Mature firewall / proxy fit</div>
<div class="sc-card-sub" style="font-size: 0.95rem">Broad compatibility on existing paths</div>
</div>
</div>

<!--
<div dir="rtl">

اگه هر بایت مهمه، ترتیب مهمه، پروتکل‌تون ⁦Stream-oriented⁩ ـه، و سازگاری با ⁦Firewall⁩ و ⁦Proxy⁩ های بالغ براتون حیاتی‌ـه، معمولاً می‌رید سمت ⁦TCP⁩. مثال‌های درس همین‌جان. ⁦API⁩ های پرداخت، تراکنش دیتابیس، آپلود فایل، ⁦gRPC⁩ و ⁦SSH⁩.

این معیارها رو مثل چهار تا سؤال تصمیم‌گیری ببینید. وقتی جواب‌ها به کامل بودن و ترتیب اشاره می‌کنن، قرارداد ⁦Byte Stream⁩ مربوط به ⁦TCP⁩ همچنان انتخاب طبیعی و قابل دفاعه.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Choose Deliberately</div>

# Choose UDP or QUIC Deliberately

<div class="sc-lead">Separate raw UDP needs from QUIC’s added guarantees and deployment requirements.</div>

<svg viewBox="0 0 920 248" class="sc-svg mt-1">
<rect x="40" y="30" width="380" height="190" rx="16" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-width="1.8" />
<text x="230" y="70" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="800">Native UDP</text>
<text x="230" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="600">Freshness</text>
<text x="230" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="600">Datagrams</text>
<text x="230" y="170" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="600">App-controlled recovery</text>

<text x="460" y="130" text-anchor="middle" fill="#93a6bd" style="font-size: 28px" font-weight="800">/</text>

<rect x="500" y="30" width="380" height="190" rx="16" fill="rgba(52,211,153,0.08)" stroke="#34d399" stroke-width="1.8" />
<text x="690" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size: 16px" font-weight="800">QUIC / HTTP/3</text>
<text x="690" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="600">Encrypted HTTP</text>
<text x="690" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="600">Setup · mobility · streams</text>
<text x="690" y="178" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="600">Need reliable UDP/443 + TCP fallback</text>
</svg>

<!--
<div dir="rtl">

انتخاب ⁦UDP⁩ یا ⁦QUIC⁩ باید عمدی باشه. اگه به تازگی، ⁦Datagram⁩، یا بازیابی تحت کنترل خود اپلیکیشن نیاز دارید، ⁦UDP⁩ خام می‌تونه درست باشه. اگه می‌خواید ⁦HTTP⁩ رمزشده، ⁦Setup⁩ بهتر، ⁦Mobility⁩ و ⁦Stream⁩ های مستقل داشته باشید، مسیر ⁦QUIC⁩ و ⁦HTTP/3⁩ مطرح می‌شه.

برای ⁦HTTP/3⁩ باید دسترسی قابل‌اتکا به ⁦UDP/443⁩ و ⁦Fallback⁩ مبتنی بر ⁦TCP⁩ رو هم در نظر بگیرید. تضمین‌های اضافه‌ی ⁦QUIC⁩ رایگان نیستن. استقرار و مانیتورینگ مخصوص خودشون رو می‌خوان.

</div>
-->

---
layout: default
class: sc
section: Workloads
---

<div class="sc-kicker">Domain Patterns</div>

# Web, Databases, and DNS

<div class="sc-lead">Same transport question, different answers by domain.</div>

<div class="sc-grid-3 mt-3">
<div class="sc-card" style="padding: 1.1rem 1rem; min-height: 210px">
<div class="sc-card-title" style="font-size: 1.25rem; color: #a5b4fc">Web</div>
<div class="sc-card-sub" style="font-size: 1rem; margin-top: 0.8rem; line-height: 1.45">HTTP/2 over TCP<br/>HTTP/3 over QUIC</div>
</div>
<div class="sc-card" style="padding: 1.1rem 1rem; min-height: 210px">
<div class="sc-card-title" style="font-size: 1.25rem; color: #f4c14a">Databases</div>
<div class="sc-card-sub" style="font-size: 1rem; margin-top: 0.8rem; line-height: 1.45">Ordered bytes<br/>Pooling · timeouts · retries</div>
</div>
<div class="sc-card" style="padding: 1.1rem 1rem; min-height: 210px">
<div class="sc-card-title" style="font-size: 1.25rem; color: #5eead4">DNS</div>
<div class="sc-card-sub" style="font-size: 1rem; margin-top: 0.8rem; line-height: 1.45">Traditionally UDP<br/>TCP and encrypted options also exist</div>
</div>
</div>

<!--
<div dir="rtl">

هر دامنه جواب متفاوتی می‌ده. وب امروز هم ⁦HTTP/2⁩ روی ⁦TCP⁩ رو داره، هم ⁦HTTP/3⁩ روی ⁦QUIC⁩ رو. دیتابیس‌ها معمولاً بایت مرتب می‌خوان و توی لایه‌ی اپلیکیشن به ⁦Pooling⁩ و ⁦Timeout⁩ و ⁦Retry⁩ تکیه می‌کنن.

⁦DNS⁩ به‌صورت سنتی روی ⁦UDP⁩ بوده، ولی فقط ⁦UDP⁩ نیست. مسیرهای ⁦TCP⁩ و گزینه‌های رمزشده مثل ⁦DNS over TLS⁩، ⁦HTTPS⁩ و حتی ⁦QUIC⁩ هم وجود دارن. این گزینه‌ها رو توی هر محیطی یکسان فرض نکنید. انتخاب به نیاز حریم خصوصی، سازگاری و محدودیت شبکه بستگی داره.

</div>
-->

---
layout: default
class: sc
section: Workloads
---

<div class="sc-kicker">Live Systems</div>

# Media and Games

<div class="sc-lead">Replaceable updates differ from critical events that need reliable handling.</div>

<svg viewBox="0 0 920 248" class="sc-svg mt-1">
<rect x="30" y="24" width="420" height="200" rx="16" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-width="1.8" />
<text x="240" y="58" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="800">Live media</text>
<rect x="70" y="90" width="70" height="36" rx="8" fill="rgba(147,166,189,0.14)" stroke="#93a6bd" stroke-width="1.3" /><text x="105" y="114" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700">old</text>
<rect x="160" y="90" width="70" height="36" rx="8" fill="rgba(248,113,113,0.12)" stroke="#f87171" stroke-width="1.3" stroke-dasharray="4 3" /><text x="195" y="114" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">lost</text>
<rect x="250" y="90" width="70" height="36" rx="8" fill="rgba(52,211,153,0.16)" stroke="#34d399" stroke-width="1.5" /><text x="285" y="114" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">fresh</text>
<text x="240" y="170" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="600">jitter buffers · concealment · FEC</text>
<text x="240" y="196" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="600">congestion control for timely playback</text>

<rect x="480" y="24" width="410" height="200" rx="16" fill="rgba(165,180,252,0.08)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="685" y="58" text-anchor="middle" fill="#c7d2fe" style="font-size: 16px" font-weight="800">Game state</text>
<text x="685" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="600">Frequent state updates</text>
<text x="685" y="150" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="700">Inventory / purchase</text>
<text x="685" y="180" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="600">need reliable app handling or channel</text>
</svg>

<!--
<div dir="rtl">

توی رسانه، هدف ⁦Playback⁩ به‌موقع ـه. ⁦Jitter Buffer⁩ و ⁦Concealment⁩ و ⁦FEC⁩ و ⁦Congestion Control⁩ کمک می‌کنن تجربه زنده بمونه. به‌روزرسانی‌هایی که می‌شه جاشون رو گرفت می‌تونن از دست برن، چون نسخه‌ی تازه‌تر جاشون رو می‌گیره.

توی بازی هم به‌روزرسانی مکرر وضعیت اغلب تازگی می‌خواد. ولی تغییر موجودی یا خرید یه رویداد حیاتیه و هندلینگ مطمئن می‌خواد، یا توی لایه‌ی اپلیکیشن یا روی یه کانال ⁦Reliable⁩ دیگه. پس یه پروتکل واحد برای همه‌ی پیام‌های بازی کافی نیست. نوع شکست هر پیام رو جدا ببینید.

</div>
-->

---
layout: default
class: sc
section: Workloads
---

<div class="sc-kicker">Same Rule</div>

# AI Workloads Follow the Same Rule

<div class="sc-lead">Correctness and compatibility still decide the transport — not the AI label.</div>

<svg viewBox="0 0 920 248" class="sc-svg mt-1">
<rect x="30" y="30" width="270" height="180" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="1.7" />
<text x="165" y="70" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">API request</text>
<text x="165" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="600">Most AI APIs</text>
<text x="165" y="150" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="600">TCP-based HTTPS</text>
<text x="165" y="180" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="600">auth · correctness</text>

<rect x="325" y="30" width="270" height="180" rx="16" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-width="1.7" />
<text x="460" y="70" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Streamed response</text>
<text x="460" y="118" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="600">HTTP chunking · SSE</text>
<text x="460" y="148" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="600">WebSockets · gRPC</text>
<text x="460" y="178" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="600">or HTTP/3</text>

<rect x="620" y="30" width="270" height="180" rx="16" fill="rgba(165,180,252,0.08)" stroke="#a5b4fc" stroke-width="1.7" />
<text x="755" y="70" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Real-time input</text>
<text x="755" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="600">Internal control: TCP/gRPC</text>
<text x="755" y="160" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="600">Media / telemetry may differ</text>
</svg>

<!--
<div dir="rtl">

بارهای کاری ⁦AI⁩ از همون قاعده پیروی می‌کنن. بیشتر ⁦API⁩ های ⁦AI⁩ روی ⁦HTTPS⁩ مبتنی بر ⁦TCP⁩ هستن، چون صحت و احراز هویت و سازگاری مهمن. برای پاسخ استریم‌شده می‌شه از ⁦HTTP chunking⁩، ⁦SSE⁩، ⁦WebSockets⁩، ⁦gRPC⁩ یا ⁦HTTP/3⁩ استفاده کرد.

کنترل داخلی معمولاً روی ⁦TCP⁩ و ⁦gRPC⁩ می‌مونه. رسانه‌ی بلادرنگ یا تله‌متری که ⁦Loss⁩ رو تحمل می‌کنه ممکنه مسیر دیگه‌ای بخواد. برچسب ⁦AI⁩ به‌تنهایی ⁦Transport⁩ رو عوض نمی‌کنه. نوع شکست داده‌ست که تصمیم رو می‌سازه.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Takeaway</div>

# The Decision Is About Failure

<div class="sc-lead">Pick the contract that matches what happens when data is late, lost, duplicated, reordered, or processed twice.</div>

<svg viewBox="0 0 920 220" class="sc-svg mt-1">
<rect x="20" y="16" width="280" height="120" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.7" />
<text x="160" y="55" text-anchor="middle" fill="#99f6e4" style="font-size: 16px" font-weight="800">TCP</text>
<text x="160" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="600">Reliable, ordered</text>
<text x="160" y="118" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="600">byte stream</text>

<rect x="320" y="16" width="280" height="120" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.7" />
<text x="460" y="55" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="800">UDP</text>
<text x="460" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="600">Independent</text>
<text x="460" y="118" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="600">datagrams</text>

<rect x="620" y="16" width="280" height="120" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="1.7" />
<text x="760" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size: 16px" font-weight="800">QUIC</text>
<text x="760" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="600">Reliability + streams</text>
<text x="760" y="118" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="600">over UDP</text>

<rect x="20" y="156" width="880" height="52" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.7" />
<text x="460" y="188" text-anchor="middle" fill="#fecdd3" style="font-size: 15px" font-weight="800">What if data is late, lost, duplicated, reordered, or processed twice?</text>
</svg>

<!--
<div dir="rtl">

جمع‌بندی کوتاهه. ⁦TCP⁩ یه ⁦Byte Stream⁩ قابل‌اطمینان و مرتب می‌ده، ولی موفقیت عملیات کسب‌وکار رو ثابت نمی‌کنه. ⁦UDP⁩ دیتاگرام‌های مستقل می‌فرسته و خودش ⁦Reliability⁩ اضافه نمی‌کنه. ⁦QUIC⁩ قابلیت ⁦Reliability⁩ و ⁦Stream⁩ های مستقل رو بالای ⁦UDP⁩ می‌سازه، ولی همه‌جا و بی‌قیدوشرط بهتر نیست. و ⁦DNS⁩ هم فقط ⁦UDP⁩ نیست.

سؤال نهایی طراحی همون چیزیه که اول پرسیدیم. اگه داده دیر برسه، گم بشه، تکراری بشه، جابه‌جا برسه، یا دو بار پردازش بشه، سیستم شما باید چه رفتاری داشته باشه؟ ⁦Transport⁩ رو از روی این شکست‌ها انتخاب کنید. شهرت پروتکل به‌تنهایی کافی نیست. ممنون که تا آخر همراه بودید.

</div>
-->
