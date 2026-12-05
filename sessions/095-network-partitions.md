---
theme: default
title: Network Partitions
info: |
  Network Partitions — System Design Fundamentals, Session 95.
  A Persian-narrated educational video covering what network partitions are,
  how they differ from crashes, causes and shapes, CAP choices during a
  partition, quorums, detection uncertainty, operation-specific design,
  mergeable data, degraded modes, recovery, and common mistakes.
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
  ogTitle: Network Partitions
  ogDescription: When coordination breaks but nodes keep running
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 95</div>
<h1 style="font-size: 2.7rem; line-height: 1.05">Network<br><span style="color:#99f6e4">Partitions</span></h1>
<div class="mt-4 text-xl muted leading-snug">When Coordination Breaks<br>but Nodes Keep Running</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <rect x="16" y="36" width="168" height="220" rx="16" fill="rgba(94,234,212,0.07)" stroke="rgba(94,234,212,0.4)" stroke-width="1.8" />
    <text x="100" y="62" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800" letter-spacing="1.2">GROUP A</text>
    <ScGlyph kind="app" :x="68" :y="120" :scale="0.58" label="N1" :labelSize="12" />
    <ScGlyph kind="app" :x="132" :y="120" :scale="0.58" label="N2" :labelSize="12" />
    <ScGlyph kind="db" :x="100" :y="200" :scale="0.58" label="Local state" :labelSize="11" />
    <path d="M78 120 H122 M100 148 V172" stroke="#5eead4" stroke-width="1.5" fill="none" opacity="0.75" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="276" y="36" width="168" height="220" rx="16" fill="rgba(125,211,252,0.07)" stroke="rgba(125,211,252,0.4)" stroke-width="1.8" />
    <text x="360" y="62" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800" letter-spacing="1.2">GROUP B</text>
    <ScGlyph kind="app" :x="328" :y="120" :scale="0.58" label="N3" :labelSize="12" />
    <ScGlyph kind="app" :x="392" :y="120" :scale="0.58" label="N4" :labelSize="12" />
    <ScGlyph kind="db" :x="360" :y="200" :scale="0.58" label="Local state" :labelSize="11" />
    <path d="M338 120 H382 M360 148 V172" stroke="#7dd3fc" stroke-width="1.5" fill="none" opacity="0.75" />
  </g>
  <g class="sc-in" style="--d:.38s">
    <line x1="196" y1="146" x2="264" y2="146" stroke="#f87171" stroke-width="3" stroke-dasharray="7 6" />
    <circle cx="230" cy="146" r="18" fill="#1a1118" stroke="#f87171" stroke-width="2.4" />
    <path d="M222 138 L238 154 M238 138 L222 154" stroke="#f87171" stroke-width="2.8" stroke-linecap="round" />
    <rect x="180" y="88" width="100" height="24" rx="12" fill="rgba(248,113,113,0.18)" stroke="#f87171" />
    <text x="230" y="104" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="800" letter-spacing="1">PARTITION</text>
  </g>
  <g class="sc-in" style="--d:.52s">
    <rect x="40" y="276" width="380" height="30" rx="10" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="230" y="296" text-anchor="middle" fill="#eaf0f8" style="font-size:12px" font-weight="600">Both sides still running · coordination lost</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی نود و پنجم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو ⁨Network Partitions⁩ است: وقتی هماهنگی بین نودها می‌شکند، اما خودِ نودها لزوماً خاموش نمی‌شوند.

خطر اصلی پارتیشن این نیست که همه‌چیز از کار بیفتد. گاهی هر دو طرفِ شکاف هنوز سالم‌اند، ترافیک محلی را پاسخ می‌دهند، و حتی داده را تغییر می‌دهند—فقط دیگر نمی‌توانند روی یک تاریخچه‌ی مشترک توافق کنند. در نتیجه ممکن است دو نسخه‌ی متفاوت از وضعیت سیستم ساخته شود.

در حدود دوازده تا پانزده دقیقه‌ی آینده می‌بینیم پارتیشن چیست، چرا با ⁨crash⁩ فرق دارد، سیستم هنگام قطع ارتباط چه انتخاب‌هایی دارد، و بعد از ترمیم شبکه چطور باید بازیابی را طراحی کنیم. بیایید از تعریف دقیق شروع کنیم.

</div>
-->

---
layout: default
class: sc
section: Definition
---

<div class="sc-kicker">Definition</div>

# What Is a Network Partition?

<div class="sc-lead">Groups of nodes cannot <b>reliably</b> exchange messages — while communication inside a group may still work.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <text x="210" y="28" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="800" letter-spacing="1.2">BEFORE</text>
    <rect x="40" y="44" width="340" height="200" rx="16" fill="rgba(16,27,43,0.92)" stroke="#2a3f5c" />
    <ScGlyph kind="app" :x="110" :y="110" :scale="0.55" label="A" :labelSize="12" />
    <ScGlyph kind="app" :x="210" :y="110" :scale="0.55" label="B" :labelSize="12" />
    <ScGlyph kind="app" :x="310" :y="110" :scale="0.55" label="C" :labelSize="12" />
    <ScGlyph kind="app" :x="160" :y="190" :scale="0.55" label="D" :labelSize="12" />
    <ScGlyph kind="app" :x="260" :y="190" :scale="0.55" label="E" :labelSize="12" />
    <path d="M130 110 H190 M230 110 H290 M130 130 L150 165 M290 130 L270 165 M180 190 H240" stroke="#5eead4" stroke-width="1.6" fill="none" opacity="0.8" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="400" :y1="150" :x2="460" :y2="150" color="#f4c14a" :width="2.6" />
  </g>
  <g class="sc-in" style="--d:.28s">
    <text x="690" y="28" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="800" letter-spacing="1.2">AFTER</text>
    <rect x="490" y="44" width="180" height="200" rx="16" fill="rgba(94,234,212,0.07)" stroke="rgba(94,234,212,0.4)" />
    <text x="580" y="68" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Group 1</text>
    <ScGlyph kind="app" :x="540" :y="130" :scale="0.5" label="A" :labelSize="11" />
    <ScGlyph kind="app" :x="620" :y="130" :scale="0.5" label="B" :labelSize="11" />
    <ScGlyph kind="app" :x="580" :y="200" :scale="0.5" label="C" :labelSize="11" />
    <path d="M555 130 H605 M555 148 L570 178 M605 148 L590 178" stroke="#5eead4" stroke-width="1.5" fill="none" />
    <rect x="710" y="44" width="170" height="200" rx="16" fill="rgba(125,211,252,0.07)" stroke="rgba(125,211,252,0.4)" />
    <text x="795" y="68" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Group 2</text>
    <ScGlyph kind="app" :x="760" :y="140" :scale="0.5" label="D" :labelSize="11" />
    <ScGlyph kind="app" :x="830" :y="140" :scale="0.5" label="E" :labelSize="11" />
    <path d="M775 140 H815" stroke="#7dd3fc" stroke-width="1.5" fill="none" />
    <line x1="678" y1="144" x2="702" y2="144" stroke="#f87171" stroke-width="2.5" stroke-dasharray="5 4" />
    <path d="M684 136 L696 152 M696 136 L684 152" stroke="#f87171" stroke-width="2.2" stroke-linecap="round" />
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Network partition⁩ وقتی رخ می‌دهد که گروهی از نودها نتوانند پیام‌ها را به‌صورت قابل‌اعتماد با گروه دیگر رد و بدل کنند. پیام‌های بین گروه‌ها ممکن است گم شوند، دیر برسند، یا فقط در یک جهت مسدود شوند.

نکته‌ی مهم: داخل هر گروه ارتباط می‌تواند کاملاً عادی بماند. یعنی پارتیشن همیشه به‌معنای خاموشی کل کلاستر نیست؛ گاهی فقط مرز بین دو زیرمجموعه‌ی سالم شکسته است. ممکن است یک شکاف کامل داشته باشیم، یا فقط بعضی لینک‌ها خراب باشند و بعضی هنوز کار کنند.

پس تصویر ذهنی درست این است: نه «همه‌چیز مرد»، بلکه «هماهنگی بین‌گروهی از دست رفت، در حالی که کار محلی ممکن است ادامه داشته باشد.»

</div>
-->

---
layout: default
class: sc
section: Crash vs Partition
---

<div class="sc-kicker">Critical Distinction</div>

# Partitioned Is Not the Same as Crashed

<div class="sc-lead">Crash loses capacity. Partition risks <b>split state</b> and lost coordination.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="20" width="400" height="240" rx="16" fill="rgba(16,27,43,0.92)" stroke="#2a3f5c" />
    <text x="230" y="52" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">CRASH</text>
    <ScGlyph kind="app" :x="120" :y="130" :scale="0.65" label="Alive" :labelSize="12" />
    <ScGlyph kind="app" :x="230" :y="130" :scale="0.65" state="dim" label="Stopped" :labelSize="12" />
    <ScGlyph kind="app" :x="340" :y="130" :scale="0.65" label="Alive" :labelSize="12" />
    <rect x="70" y="200" width="320" height="40" rx="10" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="230" y="225" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Main risk: lost capacity</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="490" y="20" width="400" height="240" rx="16" fill="rgba(16,27,43,0.92)" stroke="#2a3f5c" />
    <text x="690" y="52" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">PARTITION</text>
    <rect x="520" y="75" width="150" height="100" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="595" y="105" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Side A</text>
    <text x="595" y="130" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">serving · writing</text>
    <text x="595" y="152" text-anchor="middle" fill="#93a6bd" style="font-size:11px">history H₁</text>
    <rect x="710" y="75" width="150" height="100" rx="12" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="785" y="105" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Side B</text>
    <text x="785" y="130" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">serving · writing</text>
    <text x="785" y="152" text-anchor="middle" fill="#93a6bd" style="font-size:11px">history H₂</text>
    <line x1="678" y1="125" x2="702" y2="125" stroke="#f87171" stroke-width="2.4" stroke-dasharray="4 4" />
    <rect x="530" y="200" width="320" height="40" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="690" y="225" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Main risk: split state</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

نودِ ⁨crash⁩شده دیگر اجرا نمی‌شود؛ سرویس نمی‌دهد و داده را عوض نمی‌کند. ریسک اصلی‌اش کاهش ظرفیت است: بقیه‌ی سیستم باید بدون آن ادامه دهد.

نودِ پارتیشن‌شده ممکن است هنوز زنده باشد، ترافیک محلی را پاسخ دهد، و حتی داده را تغییر دهد—در حالی که بخش دیگر سیستم همزمان تغییرات دیگری می‌سازد. اینجا خطر اصلی از دست رفتن ظرفیت نیست؛ خطرِ تاریخچه‌های جدا و از دست رفتن هماهنگی است.

به همین دلیل پارتیشن گاهی از ⁨crash⁩ خطرناک‌تر است: دو طرف فعال‌اند و هر کدام فکر می‌کنند کار درستی می‌کنند، تا وقتی شبکه برمی‌گردد و باید با دو تاریخچه‌ی ناسازگار روبه‌رو شوید.

</div>
-->

---
layout: default
class: sc
section: Causes
---

<div class="sc-kicker">Causes</div>

# How Partitions Happen

<div class="sc-lead">Ordinary production issues — not only dramatic infrastructure failures.</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <circle cx="460" cy="145" r="58" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="140" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">NETWORK</text>
    <text x="460" y="160" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">LINK</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="40" y="30" width="150" height="52" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="115" y="62" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Hardware</text>
    <rect x="220" y="30" width="150" height="52" rx="12" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="295" y="62" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Routing / BGP</text>
    <rect x="550" y="30" width="150" height="52" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="625" y="62" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Firewall / ACL</text>
    <rect x="730" y="30" width="150" height="52" rx="12" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="805" y="62" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">DNS</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="40" y="210" width="170" height="52" rx="12" fill="rgba(216,180,254,0.1)" stroke="#d8b4fe" />
    <text x="125" y="242" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="700">TLS / certificates</text>
    <rect x="240" y="210" width="180" height="52" rx="12" fill="rgba(251,146,60,0.1)" stroke="#fb923c" />
    <text x="330" y="242" text-anchor="middle" fill="#fdba74" style="font-size:13px" font-weight="700">Resource exhaustion</text>
    <rect x="500" y="210" width="380" height="52" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="690" y="242" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Cloud networking · LB · zone connectivity</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <path d="M190 82 L410 120" stroke="#2a3f5c" stroke-width="1.4" />
    <path d="M295 82 L440 110" stroke="#2a3f5c" stroke-width="1.4" />
    <path d="M625 82 L510 110" stroke="#2a3f5c" stroke-width="1.4" />
    <path d="M805 82 L520 120" stroke="#2a3f5c" stroke-width="1.4" />
    <path d="M125 210 L410 175" stroke="#2a3f5c" stroke-width="1.4" />
    <path d="M330 210 L440 175" stroke="#2a3f5c" stroke-width="1.4" />
    <path d="M690 210 L510 175" stroke="#2a3f5c" stroke-width="1.4" />
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

پارتیشن فقط حاصل انفجار کابل یا خرابی دراماتیک نیست. در عمل می‌تواند از مسائل روزمره‌ی پروداکشن بیاید: خرابی سخت‌افزار یا تجهیزات شبکه، اشتباه در ⁨routing⁩ یا جداول ⁨BGP⁩ و ساب‌نت، تغییر ⁨firewall⁩ یا ⁨ACL⁩، شکست در ⁨DNS resolution⁩، مشکل ⁨TLS⁩ و ⁨certificate⁩ یا ⁨trust store⁩، و تمام شدن منابع مثل جدول اتصال، پورت، یا پروکسیِ overload شده.

در محیط ابری هم مشکلات شبکه‌ی ابری، ⁨load balancer⁩، یا اتصال بین ⁨zone⁩ها می‌توانند گروه‌هایی از نودها را از هم جدا کنند. پیام این اسلاید ساده است: پارتیشن را مثل یک سناریوی نادرِ آزمایشگاهی نبینید؛ آن را پیامد قابل‌انتظارِ پیچیدگی عملیاتی بدانید.

</div>
-->

---
layout: default
class: sc
section: Asymmetric
---

<div class="sc-kicker">Asymmetric Partitions</div>

# Request Arrives; Response Is Lost

<div class="sc-lead">A retry may repeat an already completed operation — design for <b>idempotency</b>.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="app" :x="120" :y="120" :scale="0.75" label="Caller A" :labelSize="13" />
    <ScGlyph kind="app" :x="780" :y="120" :scale="0.75" label="Receiver B" :labelSize="13" />
  </g>
  <g v-click="1" class="sc-in" style="--d:.08s">
    <ScArrow :x1="175" :y1="100" :x2="725" :y2="100" color="#5eead4" :width="2.4" label="1. Request" :ly="-18" labelColor="#99f6e4" :labelSize="13" />
  </g>
  <g v-click="2" class="sc-in" style="--d:.08s">
    <rect x="700" y="165" width="160" height="36" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="780" y="188" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Processed ✓</text>
  </g>
  <g v-click="3" class="sc-in" style="--d:.08s">
    <line x1="725" y1="145" x2="175" y2="145" stroke="#f87171" stroke-width="2.6" stroke-dasharray="6 5" />
    <circle cx="450" cy="145" r="16" fill="#1a1118" stroke="#f87171" stroke-width="2" />
    <path d="M443 138 L457 152 M457 138 L443 152" stroke="#f87171" stroke-width="2.4" stroke-linecap="round" />
    <text x="450" y="185" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">2. Response lost</text>
  </g>
  <g v-click="4" class="sc-in" style="--d:.08s">
    <ScArrow :x1="175" :y1="220" :x2="725" :y2="220" color="#f4c14a" :width="2.4" label="3. Retry" :ly="18" labelColor="#fde68a" :labelSize="13" />
    <rect x="300" y="240" width="320" height="28" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="259" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">May repeat already-done work</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در پارتیشن نامتقارن، ممکن است ⁨A⁩ به ⁨B⁩ برسد ولی پاسخ ⁨B⁩ هرگز به ⁨A⁩ برنگردد. از دید فراخوان‌کننده درخواست بی‌جواب مانده؛ از دید گیرنده‌کننده کار شاید قبلاً انجام شده باشد. نتیجه‌ی طبیعی: ⁨retry⁩.

اگر عملیات ⁨idempotent⁩ باشد، تکرارش نتیجه‌ی نهایی را عوض نمی‌کند—مثلاً «وضعیت را ⁨shipped⁩ کن». اما اگر کورکورانه دوباره کارت را شارژ کنید، عملیات ⁨idempotent⁩ نیست و تکرارش خطرناک است. پس پارتیشن نامتقارن فقط یک شکل شبکه نیست؛ مستقیماً به ایمنی ⁨retry⁩ گره می‌خورد.

</div>
-->

---
layout: default
class: sc
section: CAP
---

<div class="sc-kicker">CAP During a Partition</div>

# During a Partition, What Should This Operation Do?

<div class="sc-grid-3 mt-2">
  <div class="sc-card" style="border-color: rgba(244,193,74,0.45); background: rgba(244,193,74,0.08)">
    <div class="sc-card-title" style="color:#fde68a">Consistency</div>
    <div class="sc-card-sub">A read sees the latest committed write — or the system returns an error.</div>
  </div>
  <div class="sc-card" style="border-color: rgba(94,234,212,0.45); background: rgba(94,234,212,0.08)">
    <div class="sc-card-title" style="color:#99f6e4">Availability</div>
    <div class="sc-card-sub">Every request to a healthy node gets a non-error response.</div>
  </div>
  <div class="sc-card" style="border-color: rgba(251,113,133,0.45); background: rgba(251,113,133,0.08)">
    <div class="sc-card-title" style="color:#fecaca">Partition Tolerance</div>
    <div class="sc-card-sub">The system continues behaving correctly when messages are lost or delayed.</div>
  </div>
</div>

<svg viewBox="0 0 920 130" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.1s">
    <rect x="40" y="20" width="380" height="90" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="230" y="55" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Reject uncoordinated work</text>
    <text x="230" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:12px">preserve consistency</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="500" y="20" width="380" height="90" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="690" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Accept local work</text>
    <text x="690" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:12px">resolve conflicts later</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨CAP⁩ را به شعار «دو تا را انتخاب کن» تقلیل ندهید. پارتیشن رخ می‌دهد؛ سؤال عملی این است که وقتی هماهنگی در دسترس نیست، این عملیات چه رفتاری باید داشته باشد.

طبق تعریف منبع: ⁨Consistency⁩ یعنی خواندن آخرین ⁨committed write⁩ را ببیند یا سیستم خطا برگرداند. ⁨Availability⁩ یعنی هر درخواست به نود سالم یک پاسخ غیرخطا بگیرد. ⁨Partition Tolerance⁩ یعنی وقتی پیام‌ها گم یا دیر می‌شوند، سیستم همچنان رفتار درست و تعریف‌شده‌ای داشته باشد.

در عمل، سیستم ممکن است عملیات نیازمند هماهنگی را رد کند تا سازگاری حفظ شود، یا کار محلی را بپذیرد و بعداً تعارض را حل کند تا در دسترس بماند. انتخاب درست به خودِ عملیات و قانون کسب‌وکار بستگی دارد.

</div>
-->

---
layout: default
class: sc
section: Quorum
---

<div class="sc-kicker">Consistency-First</div>

# Require a Quorum

<div class="sc-lead">Five voters → majority quorum of <b>three</b>. In a 3–2 split, only the three-node side can accept quorum writes.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="24" width="400" height="220" rx="16" fill="rgba(52,211,153,0.08)" stroke="#34d399" stroke-width="2" />
    <text x="240" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">MAJORITY · QUORUM</text>
    <ScGlyph kind="app" :x="120" :y="130" :scale="0.62" label="V1" :labelSize="12" />
    <ScGlyph kind="app" :x="240" :y="130" :scale="0.62" label="V2" :labelSize="12" />
    <ScGlyph kind="app" :x="360" :y="130" :scale="0.62" label="V3" :labelSize="12" />
    <rect x="110" y="195" width="260" height="32" rx="10" fill="rgba(52,211,153,0.16)" stroke="#34d399" />
    <text x="240" y="216" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Can accept quorum writes</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="500" y="24" width="380" height="220" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="2" />
    <text x="690" y="55" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">MINORITY · NO QUORUM</text>
    <ScGlyph kind="app" :x="610" :y="130" :scale="0.62" label="V4" :labelSize="12" />
    <ScGlyph kind="app" :x="770" :y="130" :scale="0.62" label="V5" :labelSize="12" />
    <rect x="560" y="195" width="260" height="32" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="690" y="216" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Reject coordinated writes</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <line x1="450" y1="134" x2="490" y2="134" stroke="#f87171" stroke-width="2.6" stroke-dasharray="5 4" />
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Quorum⁩ حداقل تعداد نودهایی است که برای معتبر بودن یک تصمیم باید توافق کنند. در کلاستر پنج‌نودی، اکثریت یعنی سه. اگر شکاف ۳–۲ رخ دهد، فقط طرفِ سه‌نودی اکثریت دارد و می‌تواند نوشتن‌های مبتنی بر ⁨quorum⁩ را امن بپذیرد؛ طرفِ دونودی نباید همان تصمیم‌های انحصاری را بپذیرد.

طراحی consistency-first جایی مناسب است که نوشتنِ غلط بدتر از نوشتنِ دیر باشد—مثل هماهنگی و پیکربندی، دفتر پرداخت، یا رزرو موجودی کمیاب. در این حوزه‌ها رد کردن درخواست روی اقلیت، محافظت از قانون کسب‌وکار است نه ضعف سیستم.

</div>
-->

---
layout: default
class: sc
section: Availability-First
---

<div class="sc-kicker">Availability-First</div>

# Accept Local Updates, Reconcile Later

<div class="sc-lead">Fits when conflicts are tolerable or mergeable — carts, likes, drafts, preferences.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="20" width="280" height="160" rx="14" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
    <text x="170" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">SIDE A</text>
    <text x="170" y="95" text-anchor="middle" fill="#d5e0ee" style="font-size:14px">theme = dark</text>
    <text x="170" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:12px">local accept ✓</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="340" y="20" width="280" height="160" rx="14" fill="rgba(125,211,252,0.08)" stroke="#7dd3fc" />
    <text x="480" y="50" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">SIDE B</text>
    <text x="480" y="95" text-anchor="middle" fill="#d5e0ee" style="font-size:14px">theme = light</text>
    <text x="480" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:12px">local accept ✓</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="620" :y1="100" :x2="690" :y2="100" color="#f4c14a" :width="2.4" />
    <rect x="700" y="30" width="190" height="140" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="795" y="75" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">RECONCILE</text>
    <text x="795" y="110" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">detect conflict</text>
    <text x="795" y="135" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">merge or choose</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="80" y="210" width="760" height="48" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="460" y="240" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="600">Needs conflict detection · merging · product-acceptable behavior</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

رویکرد availability-first می‌گوید هر طرف پارتیشن می‌تواند به‌صورت مستقل به‌روزرسانی را بپذیرد و بعد از ترمیم شبکه تعارض‌ها را حل کند. این برای سبد خرید، لایک و واکنش، پیش‌نویس یا ویرایش مشارکتی با مدیریت تعارض، فیدهای اجتماعی، و ترجیحاتی که داده‌ی کهنه قابل‌قبول است، می‌تواند مناسب باشد.

اما رایگان نیست: باید تشخیص تعارض، ادغام، و رفتار پذیرفتنی برای محصول را از قبل طراحی کنید. اگر تعارض برای کسب‌وکار غیرقابل‌تحمل است، این مسیر را انتخاب نکنید فقط چون «در دسترس‌تر» به نظر می‌رسد.

</div>
-->

---
layout: default
class: sc
section: Operation Lens
---

<div class="sc-kicker">Ask the Right Question</div>

# Ask About the Operation, Not a Product Label

<div class="sc-lead">Behavior depends on <b>operation</b> and <b>configuration</b> — not a blanket “CP” or “AP” sticker.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="20" width="840" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="62" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">What happens for this operation, with this configuration, during a partition?</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="40" y="115" width="260" height="130" rx="14" fill="rgba(16,27,43,0.92)" stroke="#2a3f5c" />
    <text x="170" y="155" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Writes</text>
    <text x="170" y="195" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Majority vs. local</text>
    <text x="170" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:12px">who may commit?</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="330" y="115" width="260" height="130" rx="14" fill="rgba(16,27,43,0.92)" stroke="#2a3f5c" />
    <text x="460" y="155" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Reads</text>
    <text x="460" y="195" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Strong vs. stale</text>
    <text x="460" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:12px">what is acceptable?</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="620" y="115" width="260" height="130" rx="14" fill="rgba(16,27,43,0.92)" stroke="#2a3f5c" />
    <text x="750" y="155" text-anchor="middle" fill="#e9d5ff" style="font-size:14px" font-weight="800">Topology</text>
    <text x="750" y="195" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Single- vs. multi-leader</text>
    <text x="750" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:12px">who owns writes?</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یک دیتابیس یا محصول را بدون زمینه صرفاً ⁨CP⁩ یا ⁨AP⁩ برچسب نزنید. رفتار به عملیات و پیکربندی وابسته است: آیا نوشتن‌ها اکثریتی‌اند یا محلی؟ خواندن قوی لازم است یا خواندن کهنه قابل‌قبول است؟ پیکربندی تک‌رهبر است یا چندرهبر؟

سؤال راهنما از منبع همین است: برای این عملیات، با این پیکربندی، هنگام پارتیشن چه اتفاقی می‌افتد؟ این سؤال خیلی دقیق‌تر از برچسب کلی روی کل محصول است و اختلاف‌های واقعی را آشکار می‌کند.

</div>
-->

---
layout: default
class: sc
section: Shapes
---

<div class="sc-kicker">Partition Shapes</div>

# Majority and Even Splits

<div class="sc-lead">Majority quorum = floor(N/2) + 1 · Odd voter counts improve the failure tolerance described here.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="24" y="16" width="420" height="150" rx="14" fill="rgba(52,211,153,0.08)" stroke="#34d399" />
    <text x="234" y="44" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">5 VOTERS · 3–2 SPLIT</text>
    <circle cx="90" cy="100" r="22" fill="rgba(52,211,153,0.2)" stroke="#34d399" stroke-width="2" /><text x="90" y="105" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">1</text>
    <circle cx="150" cy="100" r="22" fill="rgba(52,211,153,0.2)" stroke="#34d399" stroke-width="2" /><text x="150" y="105" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">2</text>
    <circle cx="210" cy="100" r="22" fill="rgba(52,211,153,0.2)" stroke="#34d399" stroke-width="2" /><text x="210" y="105" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">3</text>
    <line x1="250" y1="100" x2="290" y2="100" stroke="#f87171" stroke-width="2.2" stroke-dasharray="4 4" />
    <circle cx="330" cy="100" r="22" fill="rgba(251,113,133,0.15)" stroke="#fb7185" stroke-width="2" /><text x="330" y="105" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">4</text>
    <circle cx="390" cy="100" r="22" fill="rgba(251,113,133,0.15)" stroke="#fb7185" stroke-width="2" /><text x="390" y="105" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">5</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="476" y="16" width="420" height="150" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="686" y="44" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">4 VOTERS · 2–2 SPLIT</text>
    <circle cx="560" cy="100" r="22" fill="rgba(125,211,252,0.15)" stroke="#7dd3fc" stroke-width="2" /><text x="560" y="105" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">1</text>
    <circle cx="620" cy="100" r="22" fill="rgba(125,211,252,0.15)" stroke="#7dd3fc" stroke-width="2" /><text x="620" y="105" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">2</text>
    <line x1="660" y1="100" x2="700" y2="100" stroke="#f87171" stroke-width="2.2" stroke-dasharray="4 4" />
    <circle cx="740" cy="100" r="22" fill="rgba(125,211,252,0.15)" stroke="#7dd3fc" stroke-width="2" /><text x="740" y="105" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">3</text>
    <circle cx="800" cy="100" r="22" fill="rgba(125,211,252,0.15)" stroke="#7dd3fc" stroke-width="2" /><text x="800" y="105" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">4</text>
    <text x="686" y="148" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">Neither side has majority</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="24" y="188" width="872" height="68" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="460" y="218" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="600">3 voters → tolerate 1 · 5 → 2 · 7 → 3 · 4 voters still need 3 (tolerate only 1)</text>
    <text x="460" y="240" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Extra even voter does not improve write availability under majority quorum</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اکثریت برابر است با ⁨floor(N/2) + 1⁩. در شکاف ۳–۲ یک طرف اکثریت دارد؛ در شکاف ۲–۲ هیچ‌طرفی اکثریت ندارد و نوشتن مبتنی بر ⁨quorum⁩ در هر دو سمت متوقف می‌شود.

منبع می‌گوید کلاسترهای ۳، ۵ و ۷ رأی‌دهنده به‌ترتیب ۱، ۲ و ۳ شکست را تحمل می‌کنند. کلاستر ۴نودی همچنان به سه رأی نیاز دارد و فقط یک شکست را تحمل می‌کند؛ پس رأی‌دهنده‌ی زوجِ اضافه، در دسترس‌بودن نوشتن را بهتر نمی‌کند. تعداد نود به‌تنهایی همه‌ی ریسک پارتیشن را حل نمی‌کند—شکل شکاف و قانون اکثریت مهم‌اند.

</div>
-->

---
layout: default
class: sc
section: Partial & Flapping
---

<div class="sc-kicker">Connectivity Patterns</div>

# Partial Connectivity and Flapping Links

<div class="sc-lead">Different nodes can see different cluster views · repeated up/down can trigger repeated recovery.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="18" width="420" height="240" rx="16" fill="rgba(16,27,43,0.92)" stroke="#2a3f5c" />
    <text x="240" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">PARTIAL CONNECTIVITY</text>
    <ScGlyph kind="app" :x="110" :y="140" :scale="0.62" label="A" :labelSize="13" />
    <ScGlyph kind="app" :x="240" :y="90" :scale="0.62" label="B" :labelSize="13" />
    <ScGlyph kind="app" :x="370" :y="140" :scale="0.62" label="C" :labelSize="13" />
    <ScArrow :x1="145" :y1="125" :x2="205" :y2="100" color="#5eead4" :width="2.2" />
    <ScArrow :x1="275" :y1="100" :x2="335" :y2="125" color="#5eead4" :width="2.2" />
    <line x1="145" y1="155" x2="335" y2="155" stroke="#f87171" stroke-width="2.4" stroke-dasharray="5 4" />
    <text x="240" y="190" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">A ↔ C blocked</text>
    <text x="240" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:12px">both still reach B</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="480" y="18" width="410" height="240" rx="16" fill="rgba(16,27,43,0.92)" stroke="#2a3f5c" />
    <text x="685" y="48" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">FLAPPING LINK</text>
    <ScGlyph kind="app" :x="560" :y="140" :scale="0.62" label="X" :labelSize="13" />
    <ScGlyph kind="app" :x="810" :y="140" :scale="0.62" label="Y" :labelSize="13" />
    <path d="M600 120 C650 70, 720 70, 770 120" stroke="#f4c14a" stroke-width="2.2" fill="none" stroke-dasharray="4 4" />
    <path d="M600 160 C650 210, 720 210, 770 160" stroke="#f87171" stroke-width="2.2" fill="none" stroke-dasharray="4 4" />
    <text x="685" y="100" text-anchor="middle" fill="#fde68a" style="font-size:11px">up</text>
    <text x="685" y="200" text-anchor="middle" fill="#fecaca" style="font-size:11px">down</text>
    <text x="685" y="235" text-anchor="middle" fill="#93a6bd" style="font-size:12px">backoff · wait for stability</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در اتصال جزئی، نودها ممکن است دید متفاوتی از کلاستر داشته باشند. مثلاً ⁨A⁩ و ⁨C⁩ مستقیم حرف نمی‌زنند، ولی هر دو با ⁨B⁩ ارتباط دارند. این حالت عضویت و تشخیص سلامت را پیچیده می‌کند، چون هر نود تصویر ناقصی می‌بیند.

⁨Flapping⁩—قطع و وصل مکرر—گاهی از یک قطعی تمیز بدتر است، چون انتخاب رهبر و تلاش‌های بازیابی را بارها تکرار می‌کند. ⁨Backoff⁩ و صبر برای یک دوره‌ی پایدار قبل از تغییر دوباره‌ی وضعیت، کمک می‌کند سیستم به هر نوسان کوچک واکنش افراطی نشان ندهد.

</div>
-->

---
layout: default
class: sc
section: Detection
---

<div class="sc-kicker">Detection Uncertainty</div>

# Detecting a Partition Is an Inference

<div class="sc-lead">No response could mean: crashed · overloaded · slow network · partitioned.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="app" :x="140" :y="130" :scale="0.8" label="Node A" :labelSize="14" />
    <text x="140" y="210" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="700">no response from B</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="200" :y1="130" :x2="360" :y2="130" color="#f87171" :width="2.4" dashed />
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="380" y="20" width="220" height="52" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="490" y="52" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="700">Crashed peer?</text>
    <rect x="380" y="88" width="220" height="52" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="490" y="120" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="700">Overloaded peer?</text>
    <rect x="380" y="156" width="220" height="52" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="490" y="188" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="700">Slow network?</text>
    <rect x="380" y="224" width="220" height="52" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="490" y="256" text-anchor="middle" fill="#e9d5ff" style="font-size:14px" font-weight="700">Partitioned?</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="640" y="90" width="250" height="100" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="765" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Same symptom.</text>
    <text x="765" y="158" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Different realities.</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

وقتی ⁨heartbeat⁩ یا پاسخی نمی‌آید، نمی‌توانید با قطعیت بگویید همتا ⁨crash⁩ کرده، overload شده، شبکه کند است، یا پارتیشن رخ داده. همه‌ی این‌ها از بیرون یک علامت می‌دهند: سکوت.

پس ⁨timeout⁩ یا نبود پاسخ، علت را فاش نمی‌کند؛ فقط یک استنتاج است. این عدم‌قطعیت پایه و اساس تشخیص شکست در سیستم‌های توزیع‌شده است و طراحی درست باید با آن زندگی کند، نه آن را انکار کند.

</div>
-->

---
layout: default
class: sc
section: Detection Tools
---

<div class="sc-kicker">Detection Techniques</div>

# Tools Help — None Are Perfect

<div class="sc-lead">Short timeout: false positives · Long timeout: delayed recovery.</div>

<table class="sc-table mt-2" style="font-size: 0.78rem">
<thead>
<tr>
<th style="width: 28%">Technique</th>
<th style="width: 42%">Helps you infer</th>
<th style="width: 30%">Limitation</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color:#99f6e4; font-weight:700">Heartbeats</td>
<td>Peer was recently reachable</td>
<td>Silence ≠ cause</td>
</tr>
<tr>
<td style="color:#fde68a; font-weight:700">Timeouts</td>
<td>When to stop waiting</td>
<td>False positive vs delay</td>
</tr>
<tr>
<td style="color:#bae6fd; font-weight:700">Quorum checks</td>
<td>Whether a majority still agrees</td>
<td>Needs enough live voters</td>
</tr>
<tr>
<td style="color:#e9d5ff; font-weight:700">Gossip membership</td>
<td>Spread reachability views</td>
<td>Views can diverge</td>
</tr>
<tr>
<td style="color:#a7f3d0; font-weight:700">External witness</td>
<td>Break ties with a third view</td>
<td>Still imperfect</td>
</tr>
</tbody>
</table>

<!--
<div dir="rtl" lang="fa">

⁨Heartbeat⁩، ⁨timeout⁩، بررسی ⁨quorum⁩، عضویت مبتنی بر ⁨gossip⁩، و ⁨external witness⁩ هر کدام به ساختن یک تصویر کمک می‌کنند، ولی هیچ‌کدام کامل نیستند. ⁨Timeout⁩ کوتاه مثبت کاذب می‌سازد؛ ⁨timeout⁩ بلند بازیابی را دیر می‌کند.

سیستم‌های پروداکشن ممکن است از چند ⁨heartbeat⁩ ازدست‌رفته، حالت ⁨suspect⁩، بررسی ⁨quorum⁩، یا ⁨adaptive failure detector⁩ استفاده کنند. وقتی پیام‌ها می‌توانند دیر برسند، تشخیص شکستِ کامل ناممکن است؛ باید بر اساس هزینه‌ی اشتباه بودن تصمیم بگیرید—نه با این توهم که تشخیص بی‌نقص دارید.

</div>
-->

---
layout: default
class: sc
section: Business Rules
---

<div class="sc-kicker">Operation-Specific Design</div>

# Match Partition Behavior to Business Rules

<div class="sc-grid-2 mt-3" style="gap: 0.7rem">
  <div class="sc-card" style="padding: 0.7rem 0.9rem">
    <div class="sc-card-title" style="color:#fecaca">Card charge</div>
    <div class="sc-card-sub">Duplicate protection & stored confirmation</div>
  </div>
  <div class="sc-card" style="padding: 0.7rem 0.9rem">
    <div class="sc-card-title" style="color:#fde68a">Scarce inventory</div>
    <div class="sc-card-sub">Quorum or single owner</div>
  </div>
  <div class="sc-card" style="padding: 0.7rem 0.9rem">
    <div class="sc-card-title" style="color:#99f6e4">Cart / like</div>
    <div class="sc-card-sub">Accept locally · merge later</div>
  </div>
  <div class="sc-card" style="padding: 0.7rem 0.9rem">
    <div class="sc-card-title" style="color:#bae6fd">Profile read</div>
    <div class="sc-card-sub">Stale data may be acceptable</div>
  </div>
  <div class="sc-card mt-0" style="padding: 0.7rem 0.9rem; grid-column: 1 / -1; border-color: rgba(251,113,133,0.45); background: rgba(251,113,133,0.08)">
    <div class="sc-card-title" style="color:#fecaca">Access-control update</div>
    <div class="sc-card-sub">Prefer consistency — stale permission data is dangerous</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

ویژگی‌های مختلفِ یک سیستم می‌توانند انتخاب‌های متفاوتی داشته باشند. شارژ کارت به محافظت در برابر تکرار و ثبت تأیید نیاز دارد. رزرو موجودی کمیاب باید ⁨quorum⁩ یا مالک واحد داشته باشد. افزودن به سبد یا لایک اغلب می‌تواند محلی پذیرفته و بعداً ادغام شود. خواندن پروفایل اگر محصول اجازه دهد ممکن است داده‌ی کهنه را بپذیرد. اما به‌روزرسانی کنترل دسترسی باید سازگاری را ترجیح دهد، چون داده‌ی مجوزِ کهنه خطرناک است.

تصمیم را با پیامدِ کارِ تکراری، کهنه، یا متعارض لنگر کنید—نه با یک سیاست واحد برای همه‌ی عملیات.

</div>
-->

---
layout: default
class: sc
section: Quorums & Merge
---

<div class="sc-kicker">Design Patterns</div>

# Quorums and Mergeable Data

<div class="sc-lead">Quorums protect exclusive decisions · mergeable models keep some operations available.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="16" width="410" height="238" rx="16" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" />
    <text x="235" y="48" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">NEED COORDINATION</text>
    <text x="60" y="90" fill="#d5e0ee" style="font-size:14px">Leader election</text>
    <text x="60" y="122" fill="#d5e0ee" style="font-size:14px">Commit writes</text>
    <text x="60" y="154" fill="#d5e0ee" style="font-size:14px">Distributed locks</text>
    <text x="60" y="186" fill="#d5e0ee" style="font-size:14px">Cluster membership</text>
    <text x="60" y="218" fill="#d5e0ee" style="font-size:14px">Configuration updates</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="480" y="16" width="410" height="238" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
    <text x="685" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">OFTEN MERGEABLE</text>
    <text x="510" y="90" fill="#d5e0ee" style="font-size:14px">Append-only logs</text>
    <text x="510" y="122" fill="#d5e0ee" style="font-size:14px">Set union</text>
    <text x="510" y="154" fill="#d5e0ee" style="font-size:14px">Counters / CRDTs</text>
    <text x="510" y="186" fill="#d5e0ee" style="font-size:14px">Versioned records</text>
    <text x="510" y="228" fill="#93a6bd" style="font-size:12px">CRDTs cannot express every rule</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Quorum⁩ برای تصمیم‌های انحصاری مفید است: انتخاب رهبر، ⁨commit⁩ نوشتن، قفل توزیع‌شده، عضویت کلاستر، و به‌روزرسانی پیکربندی—جایی که تعارض را نمی‌توان بعداً امن تعمیر کرد. این کار در دسترس‌بودن را کم می‌کند تا قانون مهم حفظ شود.

از سوی دیگر، مدل‌های قابل‌ادغام بعضی عملیات را زنده نگه می‌دارند. لاگ فقط‌الحاقی برای رویداد، نظر، و ممیزی مناسب است ولی هنوز به ترتیب و مدیریت تکرار نیاز دارد. ⁨Set union⁩ برای برچسب، لایک، و اقلام سبد می‌خورد؛ حذف‌ها ممکن است نیاز به رسیدگی ویژه داشته باشند. شمارنده‌ها و ⁨CRDT⁩ برای واکنش، متریک، و بعضی شمارش‌های شبیه موجودی مفیدند، ولی ⁨CRDT⁩ هر قانون کسب‌وکاری را بیان نمی‌کند. رکوردهای نسخه‌دار برای سند، پروفایل، و تنظیمات به منطق ادغام یا ⁨UI⁩ تعارض نیاز دارند.

</div>
-->

---
layout: default
class: sc
section: Conflicts
---

<div class="sc-kicker">Conflict Policy</div>

# Conflict Resolution Is a Product Decision

<div class="sc-lead">Last-write-wins is not neutral — it chooses which update may be lost.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="240" height="140" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="160" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Edit A</text>
    <text x="160" y="110" text-anchor="middle" fill="#d5e0ee" style="font-size:14px">title = “Alpha”</text>
    <text x="160" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Side 1 · t₁</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="340" y="30" width="240" height="140" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="460" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Edit B</text>
    <text x="460" y="110" text-anchor="middle" fill="#d5e0ee" style="font-size:14px">title = “Beta”</text>
    <text x="460" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Side 2 · t₂</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <ScArrow :x1="590" :y1="100" :x2="650" :y2="100" color="#f4c14a" :width="2.4" />
    <rect x="660" y="30" width="220" height="140" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="770" y="70" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">LWW result</text>
    <text x="770" y="110" text-anchor="middle" fill="#d5e0ee" style="font-size:14px">title = “Beta”</text>
    <text x="770" y="145" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">“Alpha” discarded</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="120" y="200" width="680" height="50" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="460" y="231" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="700">Use only when losing one side’s update is acceptable</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

حل تعارض فقط یک جزئیات فنی نیست؛ یک تصمیم محصولی است. ⁨Last-write-wins⁩ خنثی نیست: آگاهانه انتخاب می‌کند کدام به‌روزرسانی ممکن است از دست برود. فقط وقتی از آن استفاده کنید که آن از دست رفتن برای کاربر و کسب‌وکار قابل‌قبول باشد.

سیستم به یک سیاست صریح نیاز دارد—ادغام، رد، جبران، یا ارجاع به انسان—که با چیزی که محصول می‌تواند تحمل کند هم‌خوان باشد. بدون این سیاست، ترمیم شبکه فقط تعارض پنهان را به باگ قابل‌مشاهده تبدیل می‌کند.

</div>
-->

---
layout: default
class: sc
section: Degraded Modes
---

<div class="sc-kicker">Degraded Modes</div>

# Design Degraded Modes Before the Incident

<div class="sc-lead">Preserve useful service while protecting important rules — decide the smaller feature set ahead of time.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="24" width="380" height="220" rx="16" fill="rgba(52,211,153,0.08)" stroke="#34d399" />
    <text x="230" y="58" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">NORMAL MODE</text>
    <text x="80" y="105" fill="#d5e0ee" style="font-size:14px">Browse products</text>
    <text x="80" y="140" fill="#d5e0ee" style="font-size:14px">Checkout & pay</text>
    <text x="80" y="175" fill="#d5e0ee" style="font-size:14px">Personalized recs</text>
    <text x="80" y="210" fill="#d5e0ee" style="font-size:14px">Strong reads & writes</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="440" :y1="134" :x2="500" :y2="134" color="#f4c14a" :width="2.6" />
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="520" y="24" width="360" height="220" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="700" y="58" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">PARTITION MODE</text>
    <text x="555" y="100" fill="#a7f3d0" style="font-size:13px">✓ Cached product pages</text>
    <text x="555" y="130" fill="#fecaca" style="font-size:13px">✗ Disable checkout</text>
    <text x="555" y="160" fill="#a7f3d0" style="font-size:13px">✓ Reads · reject writes</text>
    <text x="555" y="190" fill="#a7f3d0" style="font-size:13px">✓ Pending orders</text>
    <text x="555" y="220" fill="#93a6bd" style="font-size:12px">Local recs only</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

رفتار تنزل‌یافته‌ی برنامه‌ریزی‌شده می‌تواند خدمت مفید را حفظ کند و همزمان قوانین مهم را محافظت کند. مثال‌ها از منبع: نمایش صفحات محصول از ⁨cache⁩ و غیرفعال کردن ⁨checkout⁩؛ اجازه‌ی خواندن و رد نوشتن؛ پذیرش سفارش در وضعیت ⁨pending⁩ تا تأیید پرداخت؛ یا برگشت به قوانین توصیه‌ی محلی و قطع شخصی‌سازی بین‌منطقه‌ای.

مهم این است که این حالت‌ها را قبل از حادثه طراحی کنید—نه وسط بحران اختراع کنید. وقتی پارتیشن رخ می‌دهد، تیم باید بداند کدام قابلیت عمداً کوچک می‌شود و چرا.

</div>
-->

---
layout: default
class: sc
section: Recovery
---

<div class="sc-kicker">After Healing</div>

# Healing the Network Is Not the End

<div class="sc-lead">Connectivity returns — but replicas are not automatically consistent.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="40" width="120" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="80" y="82" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Rejoin</text>
  </g>
  <g v-click="1" class="sc-in" style="--d:.06s">
    <ScArrow :x1="150" :y1="75" :x2="190" :y2="75" color="#6d829b" :width="2" />
    <rect x="200" y="40" width="120" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="260" y="82" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Compare</text>
  </g>
  <g v-click="2" class="sc-in" style="--d:.06s">
    <ScArrow :x1="330" :y1="75" :x2="370" :y2="75" color="#6d829b" :width="2" />
    <rect x="380" y="40" width="140" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="450" y="70" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Detect</text>
    <text x="450" y="92" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">conflicts</text>
  </g>
  <g v-click="3" class="sc-in" style="--d:.06s">
    <ScArrow :x1="530" :y1="75" :x2="570" :y2="75" color="#6d829b" :width="2" />
    <rect x="580" y="40" width="120" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="640" y="82" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Resolve</text>
  </g>
  <g v-click="4" class="sc-in" style="--d:.06s">
    <ScArrow :x1="710" :y1="75" :x2="750" :y2="75" color="#6d829b" :width="2" />
    <rect x="760" y="40" width="130" height="70" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="825" y="70" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="800">Catch up</text>
    <text x="825" y="92" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="800">& verify</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="80" y="160" width="760" height="80" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="460" y="195" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="600">Exchange membership & replication state · compare writes, versions, logs, events</text>
    <text x="460" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Merge · reject · replay · compensate · escalate — then confirm replicas are ready</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

وقتی شبکه خوب می‌شود، کار تمام نشده است. نودها باید دوباره بپیوندند و وضعیت عضویت و تکثیر را رد و بدل کنند؛ نوشتن‌ها، نسخه‌ها، لاگ‌ها یا رویدادها را مقایسه کنند؛ تغییرات همزمان را تشخیص دهند؛ تعارض را با ادغام، رد، بازپخش، جبران، یا ارجاع حل کنند؛ نودهای عقب‌مانده را ⁨catch up⁩ کنند؛ و مطمئن شوند ⁨replica⁩ها به‌اندازه‌ی کافی سازگارند تا خدمت عادی از سر گرفته شود.

ترمیم لینک به‌تنهایی ⁨replica⁩ها را سازگار نمی‌کند و سرویس عادی را خودکار برنمی‌گرداند. بازیابی یک فاز طراحی‌شده است، نه یک اتفاق جانبی.

</div>
-->

---
layout: default
class: sc
section: Recovery Load
---

<div class="sc-kicker">Recovery Safety</div>

# Protect Recovery from Becoming the Next Outage

<div class="sc-lead">Backlogs, hot keys, conflicting writes, and cache refreshes can overload the system as links return.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="280" height="200" rx="16" fill="rgba(16,27,43,0.92)" stroke="#2a3f5c" />
    <text x="180" y="65" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="800">CATCH-UP QUEUE</text>
    <rect x="70" y="90" width="220" height="22" rx="6" fill="rgba(244,193,74,0.35)" />
    <rect x="70" y="122" width="180" height="22" rx="6" fill="rgba(244,193,74,0.28)" />
    <rect x="70" y="154" width="140" height="22" rx="6" fill="rgba(244,193,74,0.2)" />
    <text x="180" y="205" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">rate-limited apply</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="340" :y1="130" :x2="400" :y2="130" color="#5eead4" :width="2.4" />
    <ScGlyph kind="app" :x="470" :y="130" :scale="0.75" label="Service" :labelSize="13" />
    <rect x="410" y="200" width="120" height="32" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="470" y="221" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">stays up</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="560" y="40" width="320" height="180" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
    <text x="720" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">SAFEGUARDS</text>
    <text x="590" y="115" fill="#d5e0ee" style="font-size:13px">Define write ownership</text>
    <text x="590" y="145" fill="#d5e0ee" style="font-size:13px">Replayable logs</text>
    <text x="590" y="175" fill="#d5e0ee" style="font-size:13px">Idempotent consumers</text>
    <text x="590" y="205" fill="#d5e0ee" style="font-size:13px">Monitor lag · backlog · conflicts</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

خودِ بازیابی می‌تواند سیستم را overload کند: انباشت کار عقب‌افتاده، کلیدهای داغ، نوشتن‌های متعارض، و تازه‌سازی انبوه ⁨cache⁩. برای محافظت، ⁨catch-up⁩ را نرخ‌محدود کنید، مالکیت نوشتن را روشن کنید، از لاگ قابل‌بازپخش و مصرف‌کننده‌ی ⁨idempotent⁩ استفاده کنید، و ⁨replication lag⁩، اندازه‌ی backlog، و تعداد تعارض را پایش کنید.

اشتباه‌های رایج را هم به‌خاطر بسپارید: ⁨timeout⁩ را اثبات شکست دانستن، ⁨retry⁩ کور روی نوشتن غیر ⁨idempotent⁩، فرض اینکه یک طرف پارتیشن همیشه درست است، تکیه فقط بر ⁨timestamp⁩ برای حل تعارض، اجازه‌ی نوشتن انحصاری به همه‌ی طرف‌ها، و فراموش کردن باری که بازیابی می‌سازد.

</div>
-->

---
layout: default
class: sc
section: Close
---

<div class="sc-kicker">Conclusion</div>

# Decide What Must Stop

<div class="sc-lead">Silence does not prove failure · timeout does not prove work failed · retry does not prove the first attempt did nothing.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="20" width="270" height="180" rx="16" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="165" y="70" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">MUST STOP</text>
    <text x="165" y="115" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Require coordination</text>
    <text x="165" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">wrong write is worse</text>
    <text x="165" y="168" text-anchor="middle" fill="#93a6bd" style="font-size:12px">than a delayed write</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="325" y="20" width="270" height="180" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="70" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">MAY BE STALE</text>
    <text x="460" y="115" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Limited / cached behavior</text>
    <text x="460" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">product accepts older data</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="620" y="20" width="270" height="180" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="755" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">CAN MERGE</text>
    <text x="755" y="115" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Accept locally now</text>
    <text x="755" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">reconcile after healing</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

درس مرکزی این است: پارتیشن هماهنگی را می‌شکند، در حالی که نودها ممکن است همچنان فعال بمانند. سکوت اثبات مرگ نود نیست؛ ⁨timeout⁩ اثبات شکست کار نیست؛ و ⁨retry⁩ اثبات نمی‌کند تلاش اول هیچ اثری نداشته. از قانون‌های کسب‌وکار شروع کنید و از قبل تصمیم بگیرید کدام عملیات باید متوقف شود، کدام می‌تواند با داده‌ی کهنه ادامه یابد، و کدام بعد از ترمیم قابل‌ادغام است.

اگر این سه مسیر را برای عملیات حیاتی‌تان روشن کنید، پارتیشن دیگر فقط یک حادثه‌ی غافلگیرکننده نیست—یک حالت طراحی‌شده‌ی سیستم است. از همراهی‌تان تا پایان ممنونم. موفق باشید.

</div>
-->
