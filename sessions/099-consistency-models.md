---
theme: default
title: Consistency Models in Distributed Systems
info: |
  Consistency Models in Distributed Systems — System Design Fundamentals, Session 99.
  A Persian-narrated educational video covering replication contracts, linearizability,
  sequential consistency, serializability, eventual consistency and conflict policies,
  causal and PRAM consistency, client/session guarantees, production knobs and
  implementation patterns, choosing models from failure modes, and mixing guarantees
  in one system.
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
  ogTitle: Consistency Models in Distributed Systems
  ogDescription: What can a read return after a write?
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 99</div>
<h1 style="font-size: 2.35rem; line-height: 1.08">Consistency Models</h1>
<div class="mt-4 text-xl muted leading-snug">What can a read return<br>after a write?</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="user" :x="55" :y="160" :scale="0.48" label="Client" :labelSize="11" />
    <ScArrow :x1="82" :y1="160" :x2="145" :y2="160" color="#5eead4" :width="2" label="Write" :ly="-14" labelColor="#99f6e4" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScGlyph kind="db" :x="185" :y="160" :scale="0.52" label="Primary" :labelSize="11" state="ok" />
    <text x="185" y="210" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">X = 5 · OK</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="215" :y1="130" :x2="300" :y2="70" color="#a5b4fc" :width="2" />
    <ScArrow :x1="215" :y1="160" :x2="300" :y2="160" color="#a5b4fc" :width="2" />
    <ScArrow :x1="215" :y1="190" :x2="300" :y2="250" color="#a5b4fc" :width="2" />
  </g>
  <g class="sc-in" style="--d:.4s">
    <ScGlyph kind="db" :x="340" :y="60" :scale="0.42" label="Copy A" :labelSize="10" />
    <ScGlyph kind="cache" :x="340" :y="160" :scale="0.42" label="Cache" :labelSize="10" />
    <ScGlyph kind="storage" :x="340" :y="255" :scale="0.42" label="Index" :labelSize="10" />
  </g>
  <g class="sc-in" style="--d:.52s">
    <text x="420" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:11px">what may</text>
    <text x="420" y="176" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">a read see?</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام، خوش اومدید به جلسه‌ی نود و نهم از System Design Fundamentals. امروز می‌خوایم راجع به Consistency Models حرف بزنیم. مدل‌های سازگاری توی سیستم‌های توزیع‌شده.

سؤال مرکزی خیلی ساده‌ست. بعد از اینکه یه write موفق می‌شه، یه read بعدی مجازِ چی برگردونه؟ این همون قراردادی‌ـه که مدل سازگاری مشخص می‌کنه. دقت کنید: اینجا درباره‌ی صحت کسب‌وکار حرف نمی‌زنیم. سیستم ذخیره‌سازی می‌گه کدوم تاریخچه‌های خوندن و نوشتن مجازن. اپلیکیشن همچنان می‌تونه یه مقدار کسب‌وکاری غلط بنویسه.

توی حدود دوازده تا پونزده دقیقه‌ی بعدی، از replication و طیف ضمانت‌ها شروع می‌کنیم، می‌ریم سراغ linearizability، تراکنش‌ها، eventual consistency، علیت، ضمانت‌های نشست، و انتخاب عملی مدل. بذارید از اینکه چرا کپی داده اصلاً قرارداد می‌سازه شروع کنیم.

</div>
-->

---
layout: default
class: sc
section: Contract
---

<div class="sc-kicker">Replication</div>

# Replication Creates a Contract

<div class="sc-lead">Copies improve availability and locality — and raise a visibility question for every later read.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="db" :x="120" :y="130" :scale="0.7" label="Primary database" :labelSize="13" state="ok" />
    <text x="120" y="195" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">source of truth</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="165" :y1="90" :x2="280" :y2="45" color="#a5b4fc" :width="2" />
    <ScArrow :x1="170" :y1="120" :x2="280" :y2="100" color="#a5b4fc" :width="2" />
    <ScArrow :x1="170" :y1="145" :x2="280" :y2="160" color="#a5b4fc" :width="2" />
    <ScArrow :x1="165" :y1="170" :x2="280" :y2="220" color="#a5b4fc" :width="2" />
    <ScArrow :x1="155" :y1="185" :x2="400" :y2="255" color="#a5b4fc" :width="2" />
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="290" y="18" width="175" height="52" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="377" y="50" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">Read replicas</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="290" y="80" width="175" height="52" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="377" y="112" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="700">Caches</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <rect x="290" y="142" width="175" height="52" rx="12" fill="rgba(167,139,250,0.12)" stroke="#a78bfa" />
    <text x="377" y="174" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="700">Search / vector indexes</text>
  </g>
  <g class="sc-in" style="--d:.44s">
    <rect x="290" y="204" width="175" height="52" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="377" y="236" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="700">Analytics</text>
  </g>
  <g class="sc-in" style="--d:.5s">
    <rect x="520" y="90" width="220" height="100" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="630" y="130" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Regional copies</text>
    <text x="630" y="158" text-anchor="middle" fill="#93a6bd" style="font-size:12px">failover · locality</text>
  </g>
  <g class="sc-in" style="--d:.58s">
    <text x="820" y="140" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">After a write:</text>
    <text x="820" y="165" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">what may a</text>
    <text x="820" y="185" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">later read return?</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سیستم‌های توزیع‌شده داده رو توی جاهای زیادی نگه می‌دارن. پایگاه اصلی، replicaهای خوندن، cache، ایندکس جستجو و برداری، استریم رویداد، فروشگاه تحلیلی، و کلاسترهای منطقه‌ای برای failover. Replication می‌تونه availability، ظرفیت خوندن، نزدیکی جغرافیایی، و تحمل خطا رو بهتر کنه.

ولی هر کپی یه سؤال قراردادی می‌سازه. بعد از اینکه نوشتن تأیید شد، خوندن بعدی از کدوم کپی، چه مقداری رو ممکنه ببینه؟ مدل سازگاری دقیقاً همین قرارداد رو تعریف می‌کنه. توی اسلاید بعدی یه مثال مشخص از تأخیر replication می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Lag
---

<div class="sc-kicker">Replication Lag</div>

# One Write, Different Replica States

<div class="sc-lead"><span class="sc-mono">Write X = 5</span> — not every node has caught up yet.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="user" :x="70" :y="120" :scale="0.5" label="Client" :labelSize="12" />
    <ScArrow :x1="100" :y1="120" :x2="200" :y2="120" color="#5eead4" :width="2.4" label="Write X = 5" :ly="-16" labelColor="#99f6e4" :labelSize="13" />
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="210" y="40" width="160" height="160" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
    <text x="290" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Node 1</text>
    <text x="290" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:22px" font-weight="800">X = 5</text>
    <text x="290" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:12px">applied</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="400" y="40" width="160" height="160" rx="16" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" />
    <text x="480" y="85" text-anchor="middle" fill="#fda4af" style="font-size:15px" font-weight="800">Node 2</text>
    <text x="480" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:22px" font-weight="800">X = 3</text>
    <text x="480" y="165" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">still lagging</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="590" y="40" width="160" height="160" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
    <text x="670" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Node 3</text>
    <text x="670" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:22px" font-weight="800">X = 5</text>
    <text x="670" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:12px">received</text>
  </g>
  <g class="sc-in" style="--d:.48s">
    <rect x="210" y="220" width="540" height="40" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="480" y="246" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">What may a read return?  ·  stale · wait · route · fail</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

Replication تأخیر می‌سازه، پارتیشن میاره، نوشتن همزمان می‌سازه، و نماهای مشتق‌شده رو از منبع حقیقت عقب می‌ندازه. توی این مثال کلاینت X = 5 رو می‌نویسه. Node 1 اعمال می‌کنه و Node 3 هم اون رو دریافت کرده. ولی Node 2 هنوز X = 3 داره.

حالا اگه از Node 2 بخونیم، سیستم چیکار کنه؟ ممکنه داده‌ی کهنه برگردونه، منتظر بمونه، خوندن رو جای دیگه بفرسته، یا اگه تازگی قابل‌اثبات نباشه خطا بده. مدل‌های مختلف این انتخاب رو متفاوت جواب می‌دن. اسلاید بعدی هزینه‌ی هماهنگی قوی‌تر رو می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Trade-offs
---

<div class="sc-kicker">Trade-offs</div>

# Coordination Has a Cost

<div class="sc-lead">Stronger guarantees are not free — weaker ones move the hard work elsewhere.</div>

<div class="sc-grid-2 mt-3">
  <div class="sc-card good sc-in" style="--d:.08s">
    <div class="sc-card-title" style="color:#a7f3d0; font-size:1.15rem">Stronger guarantees</div>
    <div class="sc-card-sub" style="font-size:0.95rem; margin-top:0.5rem; line-height:1.45">More coordination</div>
    <div class="sc-list pros mt-3" style="gap:0.35rem">
      <div class="item" style="font-size:0.88rem">Acknowledged writes more reliably visible</div>
      <div class="item" style="font-size:0.88rem">Invariants easier to reason about</div>
      <div class="item" style="font-size:0.88rem">Cost: latency · partition constraints · hot-key throughput</div>
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; border-color: rgba(244,193,74,0.4); background: rgba(244,193,74,0.08)">
    <div class="sc-card-title" style="color:#fde68a; font-size:1.15rem">Weaker guarantees</div>
    <div class="sc-card-sub" style="font-size:0.95rem; margin-top:0.5rem; line-height:1.45">More stale or conflicting views</div>
    <div class="sc-list mt-3" style="gap:0.35rem">
      <div class="item" style="font-size:0.88rem">Better locality · writes during partial failure</div>
      <div class="item" style="font-size:0.88rem">Cost: reconciliation · freshness handling elsewhere</div>
      <div class="item" style="font-size:0.88rem">Choose the weakest model that still protects correctness</div>
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

هماهنگی قوی‌تر می‌تونه نوشتن‌های تأییدشده رو قابل‌اعتمادتر قابل‌مشاهده کنه و استدلال درباره‌ی invariantها رو ساده‌تر کنه. ولی اغلب تأخیر رو بالا می‌بره، توی پارتیشن عملیات رو محدود می‌کنه، روی کلیدها یا shardهای داغ توان عملیاتی رو کم می‌کنه، و replication، failover و تست رو پیچیده‌تر می‌کنه.

هماهنگی ضعیف‌تر می‌تونه نزدیکی جغرافیایی رو بهتر کنه و توی خرابی جزئی اجازه‌ی نوشتن بده. ولی ممکنه نماهای کهنه یا با ترتیب متفاوت نشون بده و تشخیص تعارض، آشتی، یا مدیریت تازگی رو به بخش‌های دیگه‌ی سیستم منتقل کنه. قانون عملی: ضعیف‌ترین مدلی رو انتخاب کنید که هنوز صحت محصول رو محافظت کنه. هیچ مدلی همه‌جا «بهترین» نیست.

</div>
-->

---
layout: default
class: sc
section: Spectrum
---

<div class="sc-kicker">Overview · Simplified</div>

# A Spectrum of Guarantees

<div class="sc-lead">A teaching aid — not all models are strictly comparable.</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-2">
  <defs>
    <linearGradient id="spec" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#5eead4" stop-opacity="0.35"/>
      <stop offset="55%" stop-color="#f4c14a" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="#fb7185" stop-opacity="0.4"/>
    </linearGradient>
  </defs>
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="70" width="840" height="70" rx="16" fill="url(#spec)" stroke="#2a3f5c" />
    <text x="80" y="112" fill="#99f6e4" style="font-size:12px" font-weight="700">Eventual</text>
    <text x="200" y="112" fill="#bae6fd" style="font-size:11px" font-weight="700">Monotonic</text>
    <text x="310" y="112" fill="#bae6fd" style="font-size:11px" font-weight="700">RYW</text>
    <text x="420" y="112" fill="#fde68a" style="font-size:12px" font-weight="700">Causal</text>
    <text x="560" y="112" fill="#fdba74" style="font-size:12px" font-weight="700">Sequential</text>
    <text x="720" y="112" fill="#fda4af" style="font-size:12px" font-weight="700">Linearizable</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <text x="80" y="50" fill="#93a6bd" style="font-size:13px">Less coordination</text>
    <text x="760" y="50" fill="#93a6bd" style="font-size:13px">More coordination</text>
    <ScArrow :x1="220" :y1="45" :x2="700" :y2="45" color="#6d829b" :width="1.6" />
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="160" y="170" width="280" height="70" rx="12" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-dasharray="5 4" />
    <text x="300" y="200" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Session / client guarantees</text>
    <text x="300" y="222" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Monotonic Reads · Read-Your-Writes</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="520" y="170" width="300" height="70" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="670" y="200" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">System-wide models</text>
    <text x="670" y="222" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Causal · Sequential · Linearizable</text>
  </g>
  <g class="sc-in" style="--d:.48s">
    <text x="460" y="268" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Simplified spectrum — use carefully</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

این طیف یه ابزار آموزشی تقریبیه، رتبه‌بندی سخت‌گیرانه نیست. Read-Your-Writes و Monotonic Reads ضمانت‌های کلاینت یا نشست‌ان. Linearizability ضمانتی در سطح سیستمه. همه‌ی مدل‌ها دقیقاً روی یه خط قابل‌مقایسه نیستن.

یه سر طیف معمولاً هماهنگی کمتر می‌خواد و سر دیگه هماهنگی بیشتر. توی ادامه‌ی ویدیو از قوی‌ترین‌ها شروع می‌کنیم، Linearizability، و بعد به مدل‌های ضعیف‌تر و ضمانت‌های نشست می‌رسیم.

</div>
-->

---
layout: default
class: sc
section: Linearizability
---

<div class="sc-kicker">Strong · Real-Time Order</div>

# Linearizability: Respect Real Time

<div class="sc-lead">Each operation appears atomic at one point between request and response.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <text x="40" y="40" fill="#93a6bd" style="font-size:13px">Client A</text>
    <rect x="100" y="22" width="280" height="36" rx="10" fill="rgba(94,234,212,0.15)" stroke="#5eead4" />
    <text x="240" y="45" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="700">Write X = 1 → OK</text>
    <circle cx="360" cy="40" r="7" fill="#f4c14a" />
    <text x="380" y="45" fill="#fde68a" style="font-size:12px" font-weight="700">linearization point</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <text x="40" y="110" fill="#93a6bd" style="font-size:13px">Client B</text>
    <line x1="100" y1="110" x2="400" y2="110" stroke="#2a3f5c" stroke-width="2" stroke-dasharray="4 4" />
    <rect x="420" y="92" width="220" height="36" rx="10" fill="rgba(167,139,250,0.15)" stroke="#a78bfa" />
    <text x="530" y="115" text-anchor="middle" fill="#ddd6fe" style="font-size:14px" font-weight="700">Read X → X = 1</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <line x1="100" y1="160" x2="820" y2="160" stroke="#6d829b" stroke-width="1.5" />
    <text x="100" y="180" fill="#6d829b" style="font-size:11px">time →</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="100" y="200" width="340" height="42" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="270" y="227" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Completed writes precede later reads</text>
  </g>
  <g class="sc-in" style="--d:.48s">
    <rect x="470" y="200" width="340" height="42" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="640" y="227" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Operations appear atomic</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

توی Linearizability هر عملیات جوری به نظر می‌رسه که توی یه نقطه‌ی زمانی بین درخواست و پاسخ، اتمیک اثر کرده. اگه یه نوشتن قبل از شروع یه خوندن تموم شده باشه، اون خوندن باید همون نوشتن یا حالتی جدیدتر رو برگردونه. ترتیب واقعی زمان حفظ می‌شه.

پیاده‌سازی‌های رایج منبع شامل leader، consensus، quorum، یا تأیید تازگی leaderـه. خوندن ناامن از follower نباید این ضمانت رو بشکنه. این مدل برای قفل توزیع‌شده، متادیتای انتخاب رهبر، موجودی حساب، رزرو موجودی، سهمیه، تغییر مجوز، رکورد idempotency، و انتقال وضعیت گردش‌کار مناسبه. توی محصول‌های AI هم برای صورت‌حساب مصرف، محدودیت نرخ، کنترل دسترسی، نسخه‌ی سیاست، وضعیت انتشار مدل، و مالکیت انحصاری کار می‌تونه مهم باشه. لزوماً برای هر توصیه‌گر، جستجوی embedding، یا شمارنده‌ی تحلیلی نه.

</div>
-->

---
layout: default
class: sc
section: Sequential
---

<div class="sc-kicker">Strong · Program Order</div>

# Sequential Consistency: Preserve Each Client’s Order

<div class="sc-lead">One global sequential order — real-time order across clients is not required.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <text x="40" y="45" fill="#93a6bd" style="font-size:13px" font-weight="700">P1</text>
    <rect x="80" y="22" width="200" height="40" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="180" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Write X = 1</text>
    <rect x="320" y="22" width="200" height="40" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="420" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Read Y = 0</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <text x="40" y="115" fill="#93a6bd" style="font-size:13px" font-weight="700">P2</text>
    <rect x="80" y="92" width="200" height="40" rx="10" fill="rgba(167,139,250,0.14)" stroke="#a78bfa" />
    <text x="180" y="118" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="700">Write Y = 1</text>
    <rect x="320" y="92" width="200" height="40" rx="10" fill="rgba(167,139,250,0.14)" stroke="#a78bfa" />
    <text x="420" y="118" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="700">Read X = 1</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="40" y="160" width="840" height="90" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="195" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Valid sequential order</text>
    <text x="460" y="225" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">P1: Write X=1 → P1: Read Y=0 → P2: Write Y=1 → P2: Read X=1</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

Sequential Consistency می‌گه عملیات‌ها توی یه ترتیب سراسری پشت‌سرهم ظاهر می‌شن که ترتیب برنامه‌ی هر کلاینت رو حفظ می‌کنه. ولی لازم نیست ترتیب واقعی زمان بین کلاینت‌های مختلف حفظ بشه. این مدل از Linearizability ضعیف‌تره.

توی مثال منبع، این ترتیب معتبره. P1 مقدار X = 1 رو می‌نویسه، بعد Y = 0 رو می‌خونه. بعد P2 مقدار Y = 1 رو می‌نویسه و X = 1 رو می‌خونه. اگه نوشتن P2 واقعاً قبل از شروع خوندن P1 تموم شده بود، همین نتیجه برای Linearizability غیرمجاز می‌شد. چون ترتیب واقعی زمان نقض می‌شه. پس تفاوت کلیدی، احترام به زمان واقعیه.

</div>
-->

---
layout: default
class: sc
section: Transactions
---

<div class="sc-kicker">Transactions</div>

# Serializable vs. Strictly Serializable

<div class="sc-lead">Transactions add multi-object invariants — real-time order is the extra axis.</div>

<div class="sc-table mt-3" style="font-size:0.95rem">
  <table>
    <thead>
      <tr>
        <th>Model</th>
        <th>Scope</th>
        <th>Real-time order</th>
      </tr>
    </thead>
    <tbody>
      <tr class="sc-in" style="--d:.08s">
        <td style="color:#fda4af; font-weight:700">Linearizability</td>
        <td>Single-object operations</td>
        <td style="color:#a7f3d0; font-weight:700">Yes</td>
      </tr>
      <tr class="sc-in" style="--d:.16s">
        <td style="color:#bae6fd; font-weight:700">Serializability</td>
        <td>Transactions</td>
        <td style="color:#fde68a; font-weight:700">Not necessarily</td>
      </tr>
      <tr class="sc-in" style="--d:.24s">
        <td style="color:#99f6e4; font-weight:700">Strict serializability</td>
        <td>Transactions</td>
        <td style="color:#a7f3d0; font-weight:700">Yes</td>
      </tr>
    </tbody>
  </table>
</div>

<div class="sc-chips mt-4">
  <span class="sc-chip gold">Financial transfers</span>
  <span class="sc-chip">Seat booking</span>
  <span class="sc-chip teal">Scarce inventory</span>
  <span class="sc-chip">Order placement</span>
  <span class="sc-chip gold">Entitlements · billing</span>
</div>

<!--
<div dir="rtl" lang="fa">

Serializability می‌گه نتیجه‌ی تراکنش‌های همزمان معادل یه اجرای سریاله. لزوماً ترتیب واقعی زمان رو اجبار نمی‌کنه. Strict serializability علاوه بر اون، ترتیب زمان واقعی رو هم رعایت می‌کنه. اگه تراکنش A قبل از شروع B، commit بشه، A باید توی ترتیب سریال قبل از B بیاد.

اینا رو با Linearizability قاطی نکنید. Linearizability درباره‌ی عملیات تک‌شیءه. جایی که چند ردیف یا چند شیء باید با هم درست بمونن — انتقال پول، رزرو صندلی، موجودی کمیاب، ثبت سفارش، entitlement، به‌روزرسانی صورت‌حساب — معمولاً به ضمانت تراکنشی فکر می‌کنیم، فقط به یه عملیات خطی روی یه کلید نه.

</div>
-->

---
layout: default
class: sc
section: Eventual
---

<div class="sc-kicker">Weak · Convergence</div>

# Eventual Consistency: Convergence, Not a Deadline

<div class="sc-lead">If updates stop and replication succeeds, replicas eventually converge — no promise of when.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <text x="80" y="35" fill="#93a6bd" style="font-size:12px">Replica A</text>
    <polyline points="80,80 180,80 280,50 420,50 700,50" fill="none" stroke="#5eead4" stroke-width="3" />
    <text x="160" y="70" fill="#99f6e4" style="font-size:12px">X=3</text>
    <text x="360" y="40" fill="#a7f3d0" style="font-size:12px" font-weight="700">X=5</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <text x="80" y="115" fill="#93a6bd" style="font-size:12px">Replica B</text>
    <polyline points="80,150 250,150 380,50 700,50" fill="none" stroke="#a78bfa" stroke-width="3" />
    <text x="180" y="140" fill="#ddd6fe" style="font-size:12px">X=3</text>
    <text x="480" y="40" fill="#a7f3d0" style="font-size:12px" font-weight="700">X=5</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <text x="80" y="195" fill="#93a6bd" style="font-size:12px">Replica C</text>
    <polyline points="80,230 320,230 500,50 700,50" fill="none" stroke="#f4c14a" stroke-width="3" />
    <text x="220" y="220" fill="#fde68a" style="font-size:12px">X=4</text>
    <text x="580" y="40" fill="#a7f3d0" style="font-size:12px" font-weight="700">X=5</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <circle cx="700" cy="50" r="10" fill="#34d399" />
    <text x="740" y="55" fill="#a7f3d0" style="font-size:14px" font-weight="800">converge</text>
  </g>
</svg>

<div class="sc-chips mt-2">
  <span class="sc-chip bad">No bounded lag</span>
  <span class="sc-chip">Reads may miss recent writes</span>
  <span class="sc-chip gold">Not durability / RYW / availability</span>
</div>

<!--
<div dir="rtl" lang="fa">

Eventual Consistency فقط این رو قول می‌ده. اگه به‌روزرسانی‌ها متوقف بشن و replication موفق بشه، replicaها در نهایت به یه مقدار مشترک می‌رسن. نمی‌گه کی. توی طول انتشار، کپی‌ها ممکنه فرق کنن و خوندن‌ها ممکنه نوشتن‌های اخیر رو نبینن.

چیزی که قول نمی‌ده مهم‌تره. تأخیر کران‌دار، Read-Your-Writes، Monotonic Reads، دوام، یا معنای تعارض. دوام جداگانه به پروتکل ذخیره‌سازی و replication بستگی داره. پس «در نهایت سازگار» رو با «همیشه به‌اندازه‌ی کافی تازه» قاطی نکنید. اسلاید بعدی: وقتی دو نوشتن همزمان رخ بدن، همگرایی به‌تنهایی برنده‌ی تعارض رو انتخاب نمی‌کنه.

</div>
-->

---
layout: default
class: sc
section: Conflicts
---

<div class="sc-kicker">Concurrent Writes</div>

# Concurrent Writes Need a Conflict Policy

<div class="sc-lead">Convergence alone does not decide which update should win.</div>

<div style="display:grid; grid-template-columns: repeat(5, 1fr); gap:0.55rem; margin-top:1rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.7rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fda4af">Last-write-wins</div>
    <div class="sc-card-sub" style="font-size:0.78rem; margin-top:0.4rem">Risk: valid update silently discarded</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.7rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#bae6fd">Version vectors</div>
    <div class="sc-card-sub" style="font-size:0.78rem; margin-top:0.4rem">Risk: app may still need merge</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.7rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#99f6e4">CRDTs</div>
    <div class="sc-card-sub" style="font-size:0.78rem; margin-top:0.4rem">Risk: only for suitable shapes</div>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:0.7rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fde68a">Application merge</div>
    <div class="sc-card-sub" style="font-size:0.78rem; margin-top:0.4rem">Risk: harder to build and test</div>
  </div>
  <div class="sc-card sc-in" style="--d:.3s; padding:0.7rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#ddd6fe">Reject on conflict</div>
    <div class="sc-card-sub" style="font-size:0.78rem; margin-top:0.4rem">Risk: more client failures</div>
  </div>
</div>

<svg viewBox="0 0 920 110" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.4s">
    <rect x="80" y="20" width="200" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="180" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="700">Write A</text>
  </g>
  <g class="sc-in" style="--d:.48s">
    <rect x="360" y="20" width="200" height="70" rx="12" fill="rgba(167,139,250,0.12)" stroke="#a78bfa" />
    <text x="460" y="60" text-anchor="middle" fill="#ddd6fe" style="font-size:14px" font-weight="700">Write B</text>
  </g>
  <g class="sc-in" style="--d:.56s">
    <ScArrow :x1="290" :y1="55" :x2="350" :y2="55" color="#6d829b" :width="2" />
    <ScArrow :x1="570" :y1="55" :x2="640" :y2="55" color="#f4c14a" :width="2" />
    <rect x="650" y="20" width="200" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="750" y="60" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">Policy?</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

همگرایی به‌تنهایی مشخص نمی‌کنه کدوم به‌روزرسانی همزمان باید بمونه. چند سیاست رایج هست. Last-write-wins ساده‌ست ولی ممکنه یه به‌روزرسانی معتبر رو بی‌صدا دور بندازه. بردار نسخه یا vector clock علیت یا همزمانی رو تشخیص می‌ده، ولی اپلیکیشن هنوز ممکنه به منطق ادغام نیاز داشته باشه.

CRDT برای عملیات و شکل داده‌ی مناسب بدون هماهنگی ادغام می‌کنه. ادغام در سطح اپلیکیشن به کسب‌وکار آگاهه ولی ساخت و تستش سخت‌تره. رد روی تعارض از کلاینت می‌خواد با نسخه‌ی شناخته‌شده دوباره تلاش کنه و شکست‌های بیشتری رو بیرون میاره. Last-write-wins شاید برای حضور موقت یا تازه‌سازی cache مناسب باشه، ولی برای پروفایل، سند، و سبد خرید می‌تونه خطرناک باشه.

</div>
-->

---
layout: default
class: sc
section: Fit
---

<div class="sc-kicker">Where It Fits</div>

# Where Eventual Consistency Fits—and Fails

<div class="sc-grid-2 mt-3">
  <div class="sc-card good sc-in" style="--d:.08s">
    <div class="sc-card-title" style="color:#a7f3d0; font-size:1.1rem">Often acceptable</div>
    <div class="sc-chips mt-3" style="flex-wrap:wrap">
      <span class="sc-chip good">CDN</span>
      <span class="sc-chip good">Search</span>
      <span class="sc-chip good">Vector index</span>
      <span class="sc-chip good">Analytics</span>
      <span class="sc-chip good">Counters</span>
      <span class="sc-chip good">Feeds</span>
    </div>
    <div class="sc-card-sub mt-3" style="font-size:0.88rem">Lag is acceptable when measured and managed</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.18s">
    <div class="sc-card-title" style="color:#fda4af; font-size:1.1rem">Invariant risk</div>
    <div class="sc-chips mt-3" style="flex-wrap:wrap">
      <span class="sc-chip bad">Inventory</span>
      <span class="sc-chip bad">Payments</span>
      <span class="sc-chip bad">Permissions</span>
      <span class="sc-chip bad">Safety policy</span>
      <span class="sc-chip bad">Exclusive job claims</span>
    </div>
    <div class="sc-card-sub mt-3" style="font-size:0.88rem">Stale reads can violate a hard invariant</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

تفاوت کلیدی اینه. تأخیر توی یه نمای مشتق‌شده مثل CDN، جستجو، ایندکس برداری، یا داشبورد تحلیلی اغلب قابل‌قبوله. اگه تأخیر رو بفهمید و مدیریتش کنید. ولی خوندن کهنه روی رزرو موجودی، مجوز پرداخت، اعمال کنترل دسترسی، به‌روزرسانی سیاست ایمنی، یا مالکیت انحصاری کار می‌تونه invariant سخت رو بشکنه.

پس سؤال این نیست که «آیا eventual consistency بده؟». سؤال اینه که اگه این عملیات داده‌ی کهنه، گم‌شده، جابه‌جا، یا متعارض ببینه، چی می‌شکنه؟ اسلاید بعدی می‌ریم سمتی که ترتیب علت و معلول باید حفظ بشه: Causal Consistency.

</div>
-->

---
layout: default
class: sc
section: Causal
---

<div class="sc-kicker">Intermediate · Cause & Effect</div>

# Causal Consistency Preserves Cause and Effect

<div class="sc-lead">If you observe B, and B depends on A, you must be able to observe A first.</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="40" width="260" height="80" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="170" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Post</text>
    <text x="170" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">A</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="310" :y1="80" :x2="390" :y2="80" color="#a5b4fc" :width="2.4" label="read" :ly="-12" labelColor="#93a6bd" :labelSize="11" />
    <rect x="400" y="40" width="200" height="80" rx="14" fill="rgba(167,139,250,0.12)" stroke="#a78bfa" />
    <text x="500" y="75" text-anchor="middle" fill="#ddd6fe" style="font-size:14px" font-weight="800">Read post</text>
    <text x="500" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">sees A</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="610" :y1="80" :x2="690" :y2="80" color="#f4c14a" :width="2.4" />
    <rect x="700" y="40" width="180" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="790" y="75" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Reply</text>
    <text x="790" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">B depends on A</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="40" y="160" width="400" height="80" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="240" y="195" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="700">Safe: reply implies post is visible</text>
    <text x="240" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Unrelated concurrent ops may reorder</text>
  </g>
  <g class="sc-in" style="--d:.44s">
    <rect x="480" y="160" width="400" height="80" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="680" y="195" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="700">Broken: reply without the post</text>
    <text x="680" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Cause missing, effect visible</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

Causal Consistency رابطه‌ی علت و معلول رو حفظ می‌کنه. هرکس B رو ببینه، اگه B به A وابسته باشه، باید بتونه A رو هم ببینه. عملیات‌های همزمانِ بی‌ربط ممکنه توی ترتیب‌های متفاوت دیده بشن.

علیت می‌تونه از ترتیب برنامه، رابطه‌ی read-from، و خاصیت ترایا بیاد. مثال کلاسیک: جواب یا کامنتی ظاهر بشه بدون پستی که بهش وابسته‌ست. این مدل برای فید، کامنت، چت، اسناد مشارکتی، پیگیری مسئله، بازبینی کد، نوت‌بوک، و نخ‌های مکالمه‌ی AI مفیده. جایی که پاسخ نباید بدون پیام یا نتیجه‌ی ابزاری که باعثش شده دیده بشه. اسلاید بعدی مدل ضعیف‌تری رو می‌بینیم: PRAM / FIFO.

</div>
-->

---
layout: default
class: sc
section: PRAM
---

<div class="sc-kicker">Weaker Than Causal</div>

# PRAM / FIFO Preserves a Writer’s Order

<div class="sc-lead">Same-process write order is kept — cross-process read-derived dependencies are not.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <text x="40" y="40" fill="#93a6bd" style="font-size:13px" font-weight="700">P1 writes</text>
    <rect x="160" y="18" width="140" height="40" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="230" y="44" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="700">X = 1</text>
    <rect x="340" y="18" width="140" height="40" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="410" y="44" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="700">then …</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <text x="40" y="110" fill="#93a6bd" style="font-size:13px" font-weight="700">P2</text>
    <rect x="160" y="88" width="200" height="40" rx="10" fill="rgba(167,139,250,0.14)" stroke="#a78bfa" />
    <text x="260" y="114" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="700">Read X = 1 → Write Y = 2</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="40" y="160" width="400" height="85" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="240" y="195" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="700">Causal: seeing Y=2 ⇒ can see X=1</text>
    <text x="240" y="222" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Dependency preserved</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <rect x="480" y="160" width="400" height="85" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="680" y="195" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="700">PRAM: that dependency is not required</text>
    <text x="680" y="222" text-anchor="middle" fill="#93a6bd" style="font-size:12px">P3 may see Y=2 without X=1</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

PRAM یا FIFO Consistency می‌گه هر فرایند نوشتن‌های یه نویسنده‌ی مشخص رو به همون ترتیب اون نویسنده می‌بینه. ولی نوشتن‌های نویسنده‌های مختلف لزوماً مرتب نمی‌شن، و وابستگی‌هایی که از خوندن ساخته می‌شن محافظت نمی‌شن. این مدل از سازگاری علّی ضعیف‌تره.

مثال منبع: P1 مقدار X = 1 رو می‌نویسه. P2 اون رو می‌خونه و بعد Y = 2 رو می‌نویسه. سازگاری علّی می‌گه هرکس Y = 2 رو ببینه باید بتونه X = 1 رو هم ببینه. PRAM این وابستگی رو تضمین نمی‌کنه. پس اگه علت از خوندن ساخته بشه، PRAM کافی نیست. حالا به ضمانت‌هایی می‌رسیم که روی تجربه‌ی یه کاربر یا نشست تمرکز دارن.

</div>
-->

---
layout: default
class: sc
section: Session
---

<div class="sc-kicker">Client-Centric</div>

# Session Guarantees Solve User-Visible Regressions

<div class="sc-lead">The system-wide model may be weaker — the same user still needs a coherent session.</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="user" :x="90" :y="90" :scale="0.55" label="Same user" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="130" :y1="70" :x2="250" :y2="40" color="#5eead4" :width="2" />
    <ScArrow :x1="130" :y1="90" :x2="250" :y2="90" color="#a5b4fc" :width="2" />
    <ScArrow :x1="130" :y1="110" :x2="250" :y2="145" color="#f4c14a" :width="2" />
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScGlyph kind="db" :x="300" :y="35" :scale="0.42" label="Replica 1" :labelSize="11" />
    <ScGlyph kind="db" :x="300" :y="90" :scale="0.42" label="Replica 2" :labelSize="11" />
    <ScGlyph kind="db" :x="300" :y="150" :scale="0.42" label="Replica 3" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="420" y="30" width="460" height="140" rx="16" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="650" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Session guarantees</text>
    <text x="650" y="105" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Read-your-writes · Monotonic reads</text>
    <text x="650" y="135" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Monotonic writes · Writes-follow-reads</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

ضمانت‌های نشست یا کلاینت‌محور روی رفتار قابل‌مشاهده برای یه کاربر یا یه نشست تمرکز دارن. ممکنه مدل سراسری سیستم ضعیف‌تر باشه — مثلاً eventual — ولی همون کاربر هنوز به تجربه‌ای منسجم نیاز داره. تغییرات خودش رو ببینه، به عقب نره، و نوشتن‌های وابسته‌ش جابه‌جا نشه.

کاربر دیگه شاید چند ثانیه تأخیر رو تحمل کنه. ولی برای خود کاربر، رفرش صفحه‌ای که تاریخچه‌ش رو «گم» می‌کنه، باگ حس می‌شه. توی چهار اسلاید بعدی این چهار ضمانت رو جداگانه می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: RYW
---

<div class="sc-kicker">Session · Read-Your-Writes</div>

# Read-Your-Writes

<div class="sc-lead">After a client writes, later reads by that same client see the write or a newer value.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="user" :x="80" :y="80" :scale="0.5" label="Client" :labelSize="12" />
    <ScArrow :x1="115" :y1="80" :x2="230" :y2="80" color="#5eead4" :width="2.4" label="Write X = 5" :ly="-14" labelColor="#99f6e4" :labelSize="12" />
    <ScGlyph kind="db" :x="280" :y="80" :scale="0.5" label="Primary" :labelSize="11" state="ok" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="320" :y1="100" :x2="430" :y2="160" color="#a5b4fc" :width="2" />
    <ScGlyph kind="db" :x="480" :y="170" :scale="0.48" label="Replica" :labelSize="11" state="hot" />
    <text x="480" y="220" text-anchor="middle" fill="#fde68a" style="font-size:11px">replicating…</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="580" y="50" width="300" height="140" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="730" y="95" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Later read · same client</text>
    <text x="730" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:20px" font-weight="800">X = 5 or newer</text>
    <text x="730" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">must not see old value</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

Read-Your-Writes یعنی بعد از اینکه یه کلاینت مقداری نوشت، خوندن‌های بعدی همون کلاینت باید همون نوشتن یا مقدار جدیدتر رو ببینن. رویکردهای پیاده‌سازی توی منبع: موقتاً خوندن رو به primary بفرستید، از session token استفاده کنید، کلاینت رو به replicaای که به‌روز شده بچسبونید، یا حداقل نسخه رو الزام کنید.

نمونه‌ها: تنظیمات پروفایل یا حساب، فایل آپلودشده، پیام‌ها، ویرایش prompt، ایجنت ذخیره‌شده، و تغییرات workspace. کاربر تغییرات خودش رو می‌نویسه و فوری رفرش می‌کنه. اینجا دیدن مقدار قدیمی حس باگ می‌ده، حتی اگه کاربر دیگه هنوز تأخیر کوتاهی رو تحمل کنه.

</div>
-->

---
layout: default
class: sc
section: Monotonic Reads
---

<div class="sc-kicker">Session · Monotonic Reads</div>

# Monotonic Reads

<div class="sc-lead">After observing a value, later reads by that client must not return an older one.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="user" :x="80" :y="120" :scale="0.5" label="Client" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="200" y="40" width="220" height="100" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="310" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Replica A</text>
    <text x="310" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:18px" font-weight="800">Observed X = 5</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="480" y="40" width="220" height="100" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="590" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Later read</text>
    <text x="590" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="800">X = 5 or newer</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <rect x="200" y="170" width="500" height="70" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <line x1="220" y1="185" x2="680" y2="225" stroke="#fb7185" stroke-width="3" />
    <line x1="220" y1="225" x2="680" y2="185" stroke="#fb7185" stroke-width="3" />
    <text x="450" y="212" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="700">Unsafe: refresh → older replica → move backward</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

Monotonic Reads یعنی بعد از اینکه کلاینت مقداری رو دیده، خوندن‌های بعدی‌ش نباید مقدار قدیمی‌تری برگردونن. بدون این ضمانت، رفرش صفحه روی replica دیگه می‌تونه باعث بشه تاریخچه‌ی سفارش، پیام‌ها، یا یه تایم‌لاین جوری به نظر برسه که ورودی‌هایی رو از دست داده.

نمونه‌های مناسب منبع: تاریخچه‌ی سفارش، پیام‌ها، لاگ ممیزی، نسخه‌های سند، اجرای ارزیابی، و تاریخچه‌ی استقرار. حس کاربر اینه که سیستم «عقب رفته». حتی اگه سیستم در سطح سراسری هنوز در حال همگرایی باشه.

</div>
-->

---
layout: default
class: sc
section: Monotonic Writes
---

<div class="sc-kicker">Session · Monotonic Writes</div>

# Monotonic Writes

<div class="sc-lead">Writes from one client are applied in that client’s order.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="60" y="40" width="360" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="240" y="82" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="700">Write config_version = 41</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="240" :y1="120" :x2="240" :y2="155" color="#5eead4" :width="2.4" />
    <rect x="60" y="160" width="360" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="240" y="202" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="700">Write active_config = 41</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="500" y="40" width="380" height="190" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="690" y="95" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Invalid order</text>
    <text x="690" y="135" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">active_config = 41 visible</text>
    <text x="690" y="165" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">before config_version = 41</text>
    <line x1="540" y1="70" x2="840" y2="200" stroke="#fb7185" stroke-width="3" opacity="0.7" />
    <line x1="540" y1="200" x2="840" y2="70" stroke="#fb7185" stroke-width="3" opacity="0.7" />
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

Monotonic Writes یعنی نوشتن‌های یه کلاینت به ترتیب همون کلاینت اعمال بشن. نوشتن وابسته‌ی بعدی نباید قبل از نوشتن قبلی‌ای که بهش تکیه داره دیده بشه.

مثال‌های منبع روشن‌ان. انتشار پیکربندی مدل قبل از اینکه artifactش وجود داشته باشه، یا علامت زدن اتمام مهاجرت قبل از اینکه مهاجرت واقعاً اجرا شده باشه. اگه ترتیب معکوس دیده بشه، سیستم می‌تونه به حالتی بره که ارجاع به چیزی داره که هنوز نیست. این ضمانت ترتیب نوشتن یه کلاینت رو حفظ می‌کنه. لزوماً ترتیب سراسری همه‌ی کلاینت‌ها نیست.

</div>
-->

---
layout: default
class: sc
section: WFR
---

<div class="sc-kicker">Session · Writes-Follow-Reads</div>

# Writes-Follow-Reads

<div class="sc-lead">If a client reads a value and then writes based on it, the write is ordered after that read.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <text x="60" y="50" fill="#93a6bd" style="font-size:13px">Client timeline</text>
    <line x1="60" y1="120" x2="860" y2="120" stroke="#6d829b" stroke-width="2" />
    <text x="60" y="145" fill="#6d829b" style="font-size:11px">time →</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="140" y="70" width="260" height="100" rx="14" fill="rgba(167,139,250,0.12)" stroke="#a78bfa" />
    <text x="270" y="115" text-anchor="middle" fill="#ddd6fe" style="font-size:14px" font-weight="800">Read document_version = 7</text>
    <text x="270" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">basis for next write</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="420" :y1="120" :x2="500" :y2="120" color="#f4c14a" :width="2.4" />
    <rect x="520" y="70" width="300" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="670" y="115" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Write document_version = 8</text>
    <text x="670" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">ordered after the observed state</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

Writes-Follow-Reads می‌گه اگه کلاینت مقداری رو بخونه و بعد بر اساس اون بنویسه، اون نوشتن بعد از حالتی که واقعاً دیده مرتب می‌شه. این ضمانت جلوی جدا شدن نوشتن از نسخه‌ای رو می‌گیره که کلاینت مبنا قرار داده.

جایی مهمه که compare-and-swap، به‌روزرسانی شرطی، ویرایش مشارکتی، همزمانی خوش‌بینانه، انتقال وضعیت گردش‌کار، یا حاشیه‌نویسی بعد از مرور یه نسخه انجام می‌شه. بدون اون، ممکنه نوشتن روی نسخه‌ای سوار بشه که کلاینت هرگز ندیده. حالا از مدل‌های آکادمیک می‌ریم سراغ دکمه‌ها و تنظیمات سیستم‌های واقعی.

</div>
-->

---
layout: default
class: sc
section: Production
---

<div class="sc-kicker">Production Reality</div>

# Production Systems Expose Knobs

<div class="sc-lead">Not a neat academic menu — operational choices per path.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="db" :x="100" :y="120" :scale="0.55" label="Primary" :labelSize="12" state="ok" />
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="140" :y1="90" :x2="260" :y2="50" color="#a5b4fc" :width="2" />
    <ScArrow :x1="145" :y1="120" :x2="260" :y2="120" color="#a5b4fc" :width="2" />
    <ScArrow :x1="140" :y1="150" :x2="260" :y2="200" color="#a5b4fc" :width="2" />
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScGlyph kind="db" :x="320" :y="45" :scale="0.42" label="Replica" :labelSize="11" />
    <text x="320" y="90" text-anchor="middle" fill="#fde68a" style="font-size:10px">leader/follower</text>
    <ScGlyph kind="cache" :x="320" :y="120" :scale="0.42" label="Cache" :labelSize="11" />
    <text x="320" y="165" text-anchor="middle" fill="#fda4af" style="font-size:10px">TTL / invalidation</text>
    <ScGlyph kind="worker" :x="320" :y="210" :scale="0.42" label="Projection" :labelSize="11" />
    <text x="320" y="255" text-anchor="middle" fill="#bae6fd" style="font-size:10px">consumer lag</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="440" y="30" width="440" height="200" rx="16" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="660" y="65" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Knobs</text>
    <text x="660" y="100" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Read/write concern · Quorum · Isolation</text>
    <text x="660" y="130" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Leader/follower reads · Session tokens</text>
    <text x="660" y="160" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Cache TTL · Consumer lag</text>
    <text x="660" y="195" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Which reads must see an acknowledged write?</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سیستم‌های واقعی معمولاً یه منوی تمیز آکادمیک نشون نمی‌دن. دکمه‌های عملیاتی نشون می‌دن. read/write concern، quorum، سطح ایزوله‌سازی تراکنش، خوندن از leader/follower، ضمانت نشست، حالت جدول جهانی، و TTL کش. برای هر عملیات بپرسید: بعد از تأیید نوشتن، کدوم خوندن‌ها باید اون رو ببینن، از کدوم مناطق، و زیر کدوم خرابی‌ها؟

مسیر داده از پایگاه اصلی تا replica، cache، و projection رویدادمحور لایه‌لایه‌ست. ضمانت یا تأخیر توی هر لایه می‌تونه فرق کنه. ضمانت محصول به خودِ محصول، حالت استقرار، نوع ایندکس، و عملیات بستگی داره. فقط به دسته‌ی پایگاه داده بستگی نداره.

</div>
-->

---
layout: default
class: sc
section: Patterns
---

<div class="sc-kicker">Implementation Patterns</div>

# Implementation Patterns

<div style="display:grid; grid-template-columns: repeat(4, 1fr); gap:0.5rem; margin-top:0.8rem">
  <div class="sc-card sc-in" style="--d:.05s; padding:0.55rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#a7f3d0">Primary reads</div>
    <div class="sc-card-sub" style="font-size:0.72rem">Strong from leader · followers may lag</div>
  </div>
  <div class="sc-card sc-in" style="--d:.1s; padding:0.55rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#bae6fd">Async replicas</div>
    <div class="sc-card-sub" style="font-size:0.72rem">Replica reads may be eventual</div>
  </div>
  <div class="sc-card sc-in" style="--d:.15s; padding:0.55rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#fda4af">Consensus group</div>
    <div class="sc-card-sub" style="font-size:0.72rem">Linearizable within the group</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.55rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#fde68a">Quorums</div>
    <div class="sc-card-sub" style="font-size:0.72rem">R + W &gt; N · depends on failures</div>
  </div>
  <div class="sc-card sc-in" style="--d:.25s; padding:0.55rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#99f6e4">Session tokens</div>
    <div class="sc-card-sub" style="font-size:0.72rem">RYW · monotonic reads</div>
  </div>
  <div class="sc-card sc-in" style="--d:.3s; padding:0.55rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#ddd6fe">Active-active</div>
    <div class="sc-card-sub" style="font-size:0.72rem">Local latency · needs conflict policy</div>
  </div>
  <div class="sc-card sc-in" style="--d:.35s; padding:0.55rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#fdba74">Cache TTL</div>
    <div class="sc-card-sub" style="font-size:0.72rem">Eventual · invalidation matters</div>
  </div>
  <div class="sc-card sc-in" style="--d:.4s; padding:0.55rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#a5b4fc">Event-driven projection</div>
    <div class="sc-card-sub" style="font-size:0.72rem">Freshness = consumer health</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

الگوهای رایج منبع رو مرور کنید. خوندن از primary می‌تونه قوی باشه در حالی که followerها عقب‌ان. replicaهای ناهمگام اغلب خوندن eventual می‌دن. گروه consensus معمولاً عملیات خطی‌پذیر داخل گروه می‌سازه.

Quorum قوی‌تر بودن مشاهده رو به هم‌پوشانی و نحوه‌ی برخورد با خرابی وابسته می‌کنه. رفتار به R + W > N و مدیریت شکست بستگی داره. Session token برای Read-Your-Writes و Monotonic Reads مفیده. Active-active چندمنطقه‌ای تأخیر محلی می‌ده ولی به حل تعارض یا هماهنگی جهانی نیاز داره. کش با TTL یا ابطال، دید تدریجی می‌ده. تازگی به صحت ابطال و TTL بستگی داره. Projection رویدادمحور مدل خوندن تدریجیه. تازگی به تأخیر مصرف‌کننده و سلامت replay وابسته‌ست.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Choosing</div>

# Choose from the Failure Mode

<div class="sc-lead">Start from what breaks — not from which database is fashionable.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="280" y="10" width="360" height="48" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="460" y="40" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">1. Can this operation tolerate stale data?</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <path d="M380 58 L320 85" stroke="#6d829b" stroke-width="2" fill="none" />
    <path d="M540 58 L600 85" stroke="#6d829b" stroke-width="2" fill="none" />
    <rect x="160" y="90" width="280" height="48" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="300" y="120" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">No → Linearizable / Strict Serializable</text>
    <rect x="480" y="90" width="280" height="48" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="620" y="120" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Yes → keep asking</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="200" y="160" width="520" height="42" rx="12" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="460" y="187" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">2. Must the user see their changes? → RYW / Session</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="200" y="215" width="520" height="42" rx="12" fill="rgba(167,139,250,0.1)" stroke="#a78bfa" />
    <text x="460" y="242" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="700">3. Cause and effect ordered? → Causal · else Eventual + freshness</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

از حالت شکست شروع کنید. اگه خوندن کهنه، گم‌شده، جابه‌جا، یا متعارض باشه، چی می‌شکنه؟ اگه داده‌ی کهنه برای این عملیات غیرقابل‌قبوله، Linearizability یا در صورت نیاز Strict Serializability رو در نظر بگیرید.

اگه قابل‌قبوله ولی کاربر باید تغییرات خودش رو ببینه، به Read-Your-Writes یا سازگاری نشست فکر کنید. اگه علت و معلول باید مرتب بمونه، Causal Consistency. وگرنه Eventual Consistency ممکنه کافی باشه. به شرطی که تأخیر و رفتار شکستش فهمیده و اندازه‌گیری بشه. نقطه‌ی شروع، شکسته. مد روز پایگاه داده نیست.

</div>
-->

---
layout: default
class: sc
section: Mapping
---

<div class="sc-kicker">Use-Case Mapping</div>

# Match the Guarantee to the Use Case

<div class="sc-grid-3 mt-3">
  <div class="sc-card bad sc-in" style="--d:.08s">
    <div class="sc-card-title" style="color:#fda4af">Strong</div>
    <div class="sc-list cons mt-3" style="gap:0.3rem">
      <div class="item" style="font-size:0.82rem">Payments</div>
      <div class="item" style="font-size:0.82rem">Balances after transfers</div>
      <div class="item" style="font-size:0.82rem">Scarce inventory</div>
      <div class="item" style="font-size:0.82rem">Distributed locks</div>
      <div class="item" style="font-size:0.82rem">Permission enforcement</div>
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; border-color: rgba(167,139,250,0.45); background: rgba(167,139,250,0.08)">
    <div class="sc-card-title" style="color:#ddd6fe">Session / Causal</div>
    <div class="sc-list mt-3" style="gap:0.3rem">
      <div class="item" style="font-size:0.82rem">Profile updates</div>
      <div class="item" style="font-size:0.82rem">Chat / comments</div>
      <div class="item" style="font-size:0.82rem">Collaborative workflows</div>
    </div>
  </div>
  <div class="sc-card good sc-in" style="--d:.24s">
    <div class="sc-card-title" style="color:#a7f3d0">Eventual / Derived</div>
    <div class="sc-list pros mt-3" style="gap:0.3rem">
      <div class="item" style="font-size:0.82rem">Search · vector retrieval</div>
      <div class="item" style="font-size:0.82rem">Counters · likes / views</div>
      <div class="item" style="font-size:0.82rem">Analytics dashboards</div>
      <div class="item" style="font-size:0.82rem">Evaluation aggregates</div>
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

این نگاشت، پیش‌فرض‌های خوب منبعه. ادعای ضمانت محصول خاص نیست. مجوز پرداخت معمولاً به strict serializability یا معادل تراکنشی نیاز داره. موجودی بعد از انتقال، خوندن خطی‌پذیر یا تراکنشی می‌خواد. رزرو موجودی کمیاب، قفل توزیع‌شده، و اعمال لغو مجوز توی مسیر اجرا به ضمانت قوی نیاز دارن.

به‌روزرسانی پروفایل اغلب با Read-Your-Writes حل می‌شه. چت و کامنت با سازگاری علّی جور می‌شن. جستجو، بازیابی برداری، شمارنده‌ها، داشبورد تحلیلی، و متریک‌های ارزیابی مدل معمولاً با eventual و اندازه‌گیری تازگی یا وضعیت اجرا کار می‌کنن. همیشه ضمانت رو به خودِ عملیات بچسبون، به اسم دسته‌ی پایگاه داده نه.

</div>
-->

---
layout: default
class: sc
section: Mixing
---

<div class="sc-kicker">AI Product · Mixing</div>

# One System Can Mix Models

<div class="sc-lead">Put strong guarantees on the small set of state that protects invariants.</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="260" height="200" rx="16" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="2" />
    <text x="170" y="70" text-anchor="middle" fill="#fda4af" style="font-size:15px" font-weight="800">Strong</text>
    <text x="170" y="110" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Billing · quotas</text>
    <text x="170" y="140" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Access control</text>
    <text x="170" y="170" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Deployment state</text>
    <text x="170" y="200" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Exclusive claims</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="330" y="30" width="260" height="200" rx="16" fill="rgba(167,139,250,0.1)" stroke="#a78bfa" stroke-width="2" />
    <text x="460" y="70" text-anchor="middle" fill="#ddd6fe" style="font-size:15px" font-weight="800">Causal / session</text>
    <text x="460" y="110" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Conversations</text>
    <text x="460" y="140" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Prompt / config edits</text>
    <text x="460" y="170" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Human review</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="620" y="30" width="260" height="200" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="2" />
    <text x="750" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Eventual</text>
    <text x="750" y="110" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Search · vector index</text>
    <text x="750" y="140" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Recommendations</text>
    <text x="750" y="170" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Usage aggregates</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یه محصول AI خوب می‌تونه مدل‌ها رو مخلوط کنه. ضمانت قوی از صورت‌حساب و سهمیه، کنترل دسترسی، وضعیت استقرار، و ادعای انحصاری کار محافظت می‌کنه. ضمانت علّی یا نشست از نخ مکالمه، ویرایش prompt و پیکربندی، و بازبینی انسانی پشتیبانی می‌کنه. Eventual Consistency برای ایندکس جستجو و برداری، تجمیع مصرف، و توصیه‌ها مناسبه.

استفاده از Linearizability همه‌جا اغلب بی‌جهت کند و پرهزینه‌ست. استفاده از eventual همه‌جا می‌تونه باگ‌های صحت رو به منطق اپلیکیشن منتقل کنه. ضمانت قوی رو روی مجموعه‌ی کوچک حالتی بذارید که invariantها رو نگه می‌داره. جایی که تأخیر قابل‌قبوله، ضعیف‌تر برید.

</div>
-->

---
layout: default
class: sc
section: Close
---

<div class="sc-kicker">Review Checklist</div>

# Review the Contract, Then Measure the Gaps

<div class="sc-chips mt-2" style="flex-wrap:wrap; gap:0.45rem">
  <span class="sc-chip gold">Source of truth?</span>
  <span class="sc-chip">Which reads must see a write?</span>
  <span class="sc-chip teal">What happens during partitions?</span>
  <span class="sc-chip">Who resolves conflicts?</span>
  <span class="sc-chip gold">How fresh is fresh enough?</span>
  <span class="sc-chip">Stale reads · retries · duplicates · failover tested?</span>
</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-4">
  <g class="sc-in" style="--d:.12s">
    <rect x="80" y="30" width="760" height="110" rx="18" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="80" text-anchor="middle" fill="#fde68a" style="font-size:20px" font-weight="800">Choose the weakest model that protects correctness.</text>
    <text x="460" y="115" text-anchor="middle" fill="#d5e0ee" style="font-size:14px">Consistency is a precise contract — name it per operation.</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی. سازگاری یه قرارداد دقیقه، یه حس مبهم از «درست بودن» نیست. برای هر عملیات ضمانت رو اسم بذارید، ضعیف‌ترین مدلی رو انتخاب کنید که صحت رو حفظ کنه، و فاصله‌هایی رو که می‌ذاره اندازه بگیرید. تأخیر replication یا مصرف‌کننده، عمر کش، نرخ تعارض، خوندن کهنه، و رفتار failover.

سؤال‌های مرور عملی رو از خودتون بپرسید. منبع حقیقت چیه؟ کدوم خوندن‌ها باید نوشتن تأییدشده رو ببینن؟ دامنه سراسریه، منطقه‌ای، توی هر پارتیشن، نشست، یا شیء؟ توی پارتیشن یا قطعی منطقه‌ای چی می‌شه؟ نویسنده‌ها می‌تونن تعارض کنن؟ کی تعارض رو حل می‌کنه و چطور از دست رفتن داده جلوگیری می‌شه؟ چه میزان کهنگی قابل‌قبوله و چطور اندازه‌گیری می‌شه؟ آیا رابط کاربری به نشانه‌ی در انتظار، همگام‌سازی، یا تازگی نیاز داره؟ آیا کش، جستجو، برداری و تحلیلی به‌عنوان مشتق علامت خوردن؟ آیا تست‌ها خوندن کهنه، رویداد جابه‌جا، retry، تحویل تکراری، و failover رو پوشش می‌دن؟

سؤال پایانی براتون: توی سیستم خودتون، کدوم عملیات اگه داده‌ی کهنه بخونه می‌شکنه؟ مرسی که تا آخر همراه بودید.

</div>
-->
