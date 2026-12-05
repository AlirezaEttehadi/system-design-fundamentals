---
theme: default
title: Handling Failures in Distributed Systems
info: |
  Handling Failures in Distributed Systems — System Design Fundamentals, Session 98.
  A Persian-narrated educational video covering failure modes in pieces, naming
  failures, protecting invariants, deliberate degradation, timeouts and deadlines,
  safe retries with backoff and budgets, idempotency, circuit breakers, bulkheads,
  load shedding and backpressure, fallbacks, queues and DLQs, replication and
  failover, consensus, observability, safe automation, failure testing, pattern
  composition, and common mistakes.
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
  ogTitle: Handling Failures in Distributed Systems
  ogDescription: Limit Damage. Protect Invariants. Recover Predictably.
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 98</div>
<h1 style="font-size: 2.35rem; line-height: 1.08">Handling Failures in<br>Distributed Systems</h1>
<div class="mt-4 text-xl muted leading-snug">Limit Damage. Protect Invariants.<br>Recover Predictably.</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="user" :x="50" :y="150" :scale="0.5" label="Client" :labelSize="11" />
    <ScArrow :x1="78" :y1="150" :x2="118" :y2="150" color="#5eead4" :width="2" />
    <ScGlyph kind="lb" :x="145" :y="150" :scale="0.48" label="Gateway" :labelSize="11" state="ok" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="172" :y1="140" :x2="220" :y2="80" color="#a5b4fc" :width="2" />
    <ScGlyph kind="app" :x="250" :y="70" :scale="0.48" label="Service A" :labelSize="11" state="ok" />
    <rect x="300" y="48" width="72" height="22" rx="6" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
    <text x="336" y="63" text-anchor="middle" fill="#fda4af" style="font-size:10px" font-weight="700">timeout</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="172" :y1="150" :x2="220" :y2="150" color="#a5b4fc" :width="2" />
    <ScGlyph kind="db" :x="250" :y="150" :scale="0.48" label="Replica" :labelSize="11" state="hot" />
    <text x="250" y="195" text-anchor="middle" fill="#fde68a" style="font-size:10px">lagging</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <ScArrow :x1="172" :y1="160" :x2="220" :y2="230" color="#a5b4fc" :width="2" />
    <ScGlyph kind="cache" :x="250" :y="240" :scale="0.48" label="Payment" :labelSize="11" state="hot" />
    <text x="250" y="285" text-anchor="middle" fill="#fda4af" style="font-size:10px">dependency down</text>
  </g>
  <g class="sc-in" style="--d:.5s">
    <text x="390" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:11px">failures</text>
    <text x="390" y="168" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">in pieces</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی نود و هشتم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو ⁨Handling Failures in Distributed Systems⁩ است: چطور با خرابی‌هایی کنار بیاییم که کل سیستم را یک‌جا خاموش نمی‌کنند، بلکه تکه‌تکه ظاهر می‌شوند.

در سیستم‌های توزیع‌شده، یک سرویس می‌تواند ⁨timeout⁩ بدهد در حالی که بقیه‌ی مسیر درخواست ادامه دارد؛ یک ⁨replica⁩ ممکن است عقب باشد در حالی که دیگری می‌خواند؛ یک منطقه یک وابستگی را از دست بدهد و منطقه‌ی دیگر سالم بماند. سیستم خوب آسیب را محدود می‌کند، قواعد حیاتی کسب‌وکار را محافظت می‌کند، بازیابی را قابل‌پیش‌بینی می‌کند، و خرابی را قابل‌دیدن نگه می‌دارد.

در حدود دوازده تا پانزده دقیقه‌ی آینده، از نام‌گذاری حالت خرابی شروع می‌کنیم، به ⁨timeout⁩ و ⁨retry⁩ ایمن، ⁨idempotency⁩، ⁨circuit breaker⁩، ⁨bulkhead⁩، صف‌ها، ⁨failover⁩، و تست شکست می‌رسیم. بیایید از ایده‌ی مرکزی شروع کنیم.

</div>
-->

---
layout: default
class: sc
section: Pieces
---

<div class="sc-kicker">Core Perspective</div>

# Failures Happen in Pieces

<div class="sc-lead">Distributed outages rarely look like one clean, system-wide shutdown.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="20" width="170" height="100" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="105" y="60" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="800">One call</text>
    <text x="105" y="85" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">times out</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="210" y="20" width="170" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="295" y="60" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">One replica</text>
    <text x="295" y="85" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">lags</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="400" y="20" width="170" height="100" rx="14" fill="rgba(167,139,250,0.12)" stroke="#a78bfa" />
    <text x="485" y="60" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="800">One region</text>
    <text x="485" y="85" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">loses a dependency</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="590" y="20" width="150" height="100" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="665" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Deploy</text>
    <text x="665" y="85" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">breaks one version</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <rect x="760" y="20" width="140" height="100" rx="14" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="830" y="60" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">A retry</text>
    <text x="830" y="85" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">succeeds twice</text>
  </g>
  <g class="sc-in" style="--d:.48s">
    <rect x="120" y="155" width="680" height="95" rx="16" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="460" y="195" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Independent components · distinct failure states</text>
    <text x="460" y="225" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Limit damage · protect essential rules · make failures visible</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

نکته‌ی کلیدی این است: سیستم‌های توزیع‌شده معمولاً «همه‌چیز خاموش» نمی‌شوند. یکی از تماس‌ها ⁨timeout⁩ می‌شود؛ یکی از ⁨replica⁩ها عقب می‌ماند؛ یک منطقه وابستگی را از دست می‌دهد در حالی که منطقه‌ی دیگر سالم است؛ یک ⁨deployment⁩ فقط نسخه‌ی جدید را می‌شکند؛ و یک ⁨retry⁩ ممکن است اثر را دو بار اعمال کند.

همین تکه‌تکه بودن یعنی پاسخ‌ها هم باید موضعی و دقیق باشند—نه یک دکمه‌ی «سیستم را ری‌استارت کن». هدف یک سیستم تاب‌آور این نیست که خرابی را حذف کند؛ هدف این است که آسیب را محدود کند، قواعد حیاتی را نگه دارد، بازیابی را قابل‌پیش‌بینی کند، و خرابی را قابل‌مشاهده نگه دارد.

</div>
-->

---
layout: default
class: sc
section: Taxonomy
---

<div class="sc-kicker">First Step</div>

# Name the Failure Before Choosing a Fix

<div class="sc-lead">Different failures need different responses.</div>

<div class="sc-grid-4 mt-2" style="display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.06s;padding:0.75rem 0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem;color:#bae6fd">Network</div>
    <div class="sc-card-sub" style="font-size:0.9rem">timeout · packet loss · DNS · TLS</div>
  </div>
  <div class="sc-card sc-in" style="--d:.1s;padding:0.75rem 0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem;color:#a7f3d0">Node</div>
    <div class="sc-card-sub" style="font-size:0.9rem">VM crash · killed container · disk</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s;padding:0.75rem 0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem;color:#c7d2fe">Service</div>
    <div class="sc-card-sub" style="font-size:0.9rem">bug · deadlock · leak · bad call</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s;padding:0.75rem 0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem;color:#fde68a">Dependency</div>
    <div class="sc-card-sub" style="font-size:0.9rem">DB · cache · queue · payment</div>
  </div>
  <div class="sc-card sc-in" style="--d:.22s;padding:0.75rem 0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem;color:#fda4af">Overload</div>
    <div class="sc-card-sub" style="font-size:0.9rem">CPU · thread pool · growing queue</div>
  </div>
  <div class="sc-card sc-in" style="--d:.26s;padding:0.75rem 0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem;color:#ddd6fe">Data inconsistency</div>
    <div class="sc-card-sub" style="font-size:0.9rem">stale reads · duplicates · lost updates</div>
  </div>
  <div class="sc-card sc-in" style="--d:.3s;padding:0.75rem 0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem;color:#fdba74">Deploy / config</div>
    <div class="sc-card-sub" style="font-size:0.9rem">bad flag · secret · schema</div>
  </div>
  <div class="sc-card sc-in" style="--d:.34s;padding:0.75rem 0.85rem">
    <div class="sc-card-title" style="font-size:1.05rem;color:#99f6e4">Time-related</div>
    <div class="sc-card-sub" style="font-size:0.9rem">clock skew · timeout · expired lease</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

قبل از انتخاب راه‌حل، باید حالت خرابی را نام ببرید. ⁨Network failure⁩ مثل ⁨timeout⁩ یا از دست رفتن بسته با ⁨node failure⁩ مثل کرش ⁨VM⁩ فرق دارد؛ ⁨service failure⁩ مثل بن‌بست یا باگ، با ⁨dependency failure⁩ مثل قطع پایگاه‌داده یا پرداخت فرق دارد. ⁨Overload⁩، ناسازگاری داده، خطای ⁨deploy/config⁩، و مسائل زمانی مثل ⁨clock skew⁩ یا ⁨lease⁩ منقضی هم هرکدام پاسخ جداگانه می‌خواهند.

مثال ساده: ⁨retry⁩ برای یک قطعی گذرای شبکه ممکن است کمک کند؛ برای خطای اعتبارسنجی معمولاً بی‌فایده است. برای پیشنهادهای محصول، ⁨fallback⁩ قابل‌قبول است؛ اما وقتی سرویس احراز هویت پایین است، دور زدن مجوز معمولاً درست نیست. تشخیص غلطِ نوع خرابی، راه‌حل غلط می‌سازد.

</div>
-->

---
layout: default
class: sc
section: Invariants
---

<div class="sc-kicker">Business Rules</div>

# Protect the Invariants

<div class="sc-lead">Rules that must remain true <b>during</b> failure — not only when everything is healthy.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="250" y="30" width="420" height="220" rx="20" fill="none" stroke="#f4c14a" stroke-width="2.5" stroke-dasharray="8 6" />
    <text x="460" y="58" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">INVARIANT GUARDRAILS</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="40" y="90" width="185" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="132" y="120" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">No duplicate charge</text>
    <text x="132" y="142" text-anchor="middle" fill="#93a6bd" style="font-size:11px">payment capture</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="280" y="100" width="185" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="372" y="130" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">No inventory &lt; 0</text>
    <text x="372" y="152" text-anchor="middle" fill="#93a6bd" style="font-size:11px">stock updates</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="520" y="100" width="185" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="612" y="130" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">No unauthorized access</text>
    <text x="612" y="152" text-anchor="middle" fill="#93a6bd" style="font-size:11px">authz decisions</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="700" y="90" width="195" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="797" y="120" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">No lost committed</text>
    <text x="797" y="142" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">ledger entry</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <text x="460" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:13px">→ stronger coordination · durable storage · idempotency · fail-closed</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Invariant⁩ها قواعد کسب‌وکاری‌اند که حتی وسط خرابی هم نباید غلط شوند: پرداخت تکراری نگیریم؛ موجودی زیر صفر نرود؛ دسترسی غیرمجاز ندهیم؛ اجرای تکراری کار فقط وقتی مجاز است که ⁨idempotent⁩ باشد؛ و ورودی‌های ثبت‌شده‌ی دفترکل ناپدید نشوند.

همین فهرست مشخص می‌کند کجا باید هماهنگی قوی‌تر، ذخیره‌ی بادوام، ⁨idempotency⁩، یا رفتار ⁨fail-closed⁩ بگذاریم. اگر این قواعد را اول نام نبرید، ممکن است برای تاب‌آوری ظاهری، چیزی را فدا کنید که کسب‌وکار هرگز نباید از دست بدهد.

</div>
-->

---
layout: default
class: sc
section: Degrade
---

<div class="sc-kicker">Trade-offs</div>

# Decide What May Degrade

<div class="sc-lead">Resilience is not preserving every feature equally.</div>

<div class="sc-grid-2 mt-3">
  <div class="sc-card good sc-in" style="--d:.1s">
    <div class="sc-card-title" style="color:#a7f3d0">Protect strictly</div>
    <div class="sc-card-sub mt-3">
      <b>Payment capture</b> — correctness first: idempotency keys + durable confirmation<br><br>
      <b>Access control</b> — usually fail closed if fresh permission data is unavailable
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.22s;border-color:rgba(244,193,74,0.45);background:rgba(244,193,74,0.08)">
    <div class="sc-card-title" style="color:#fde68a">Degrade deliberately</div>
    <div class="sc-card-sub mt-3">
      <b>Recommendations</b> — popular items or hide<br>
      <b>Search suggestions</b> — partial or cached<br>
      <b>Analytics</b> — buffer, retry, or drop by value<br>
      <b>Email</b> — queue and retry later
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

تاب‌آوری یعنی انتخاب آگاهانه: چه چیزی باید درست بماند، و چه چیزی می‌تواند ناقص یا با تأخیر شود بدون شکستن قواعد اصلی. ⁨Payment capture⁩ اولویتش صحت است—با ⁨idempotency key⁩ و تأیید بادوام. کنترل دسترسی معمولاً اگر داده‌ی تازه‌ی مجوز در دسترس نباشد، ⁨fail closed⁩ می‌شود.

در مقابل، پیشنهادها می‌توانند محبوب‌ها را نشان دهند یا حذف شوند؛ پیشنهادهای جستجو می‌توانند ناقص یا کش‌شده باشند؛ ⁨analytics⁩ بسته به ارزش می‌تواند بافر، ⁨retry⁩، یا حتی حذف شود؛ ایمیل می‌تواند صف شود و بعداً برود. هدف حفظ همه‌ی قابلیت‌ها با کیفیت یکسان نیست—هدف محافظت از آنچه نباید غلط شود است.

</div>
-->

---
layout: default
class: sc
section: Timeouts
---

<div class="sc-kicker">Waiting Limits</div>

# Timeouts and Deadlines

<div class="sc-lead"><b>Timeout</b> = wait for one operation · <b>Deadline</b> = total remaining request time</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="40" width="860" height="50" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="460" y="72" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Request deadline: 800 ms total</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScGlyph kind="user" :x="90" :y="175" :scale="0.5" label="Client" :labelSize="11" />
    <ScArrow :x1="120" :y1="175" :x2="200" :y2="175" color="#5eead4" :width="2" />
    <ScGlyph kind="app" :x="250" :y="175" :scale="0.55" label="Service A" :labelSize="12" state="ok" />
    <rect x="200" y="120" width="100" height="28" rx="8" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" />
    <text x="250" y="139" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">650 ms left</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="290" :y1="175" :x2="420" :y2="175" color="#a5b4fc" :width="2" />
    <ScGlyph kind="db" :x="480" :y="175" :scale="0.55" label="Service B" :labelSize="12" />
    <rect x="430" y="120" width="100" height="28" rx="8" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" />
    <text x="480" y="139" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">400 ms left</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <ScArrow :x1="520" :y1="175" :x2="650" :y2="175" color="#a5b4fc" :width="2" />
    <rect x="660" y="140" width="200" height="70" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="760" y="170" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Pass remaining</text>
    <text x="760" y="192" text-anchor="middle" fill="#93a6bd" style="font-size:12px">deadline downstream</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

هر تماس دورافتاده به ⁨timeout⁩ نیاز دارد تا وابستگی کند، نخ‌ها، سوکت‌ها، حافظه و اسلات درخواست را نگه ندارد. ⁨Timeout⁩ می‌گوید برای یک عملیات چقدر صبر کنیم؛ ⁨deadline⁩ می‌گوید از بودجه‌ی کل درخواست چقدر مانده است.

در زنجیره‌ی درخواست‌ها، بودجه‌ی باقی‌مانده را پایین‌دست بفرستید—نه اینکه هر گام یک ⁨timeout⁩ کامل جداگانه مصرف کند. مثال منبع: مهلت کل ۸۰۰ میلی‌ثانیه؛ تماس ⁨Service A⁩ با ۶۵۰ میلی‌ثانیه باقی‌مانده؛ سپس کوئری ⁨Service B⁩ با ۴۰۰ میلی‌ثانیه. هر گام فقط بخشی از بودجه را مصرف می‌کند، نه همه‌اش را.

</div>
-->

---
layout: default
class: sc
section: Tail Latency
---

<div class="sc-kicker">Timeout Design</div>

# Tail Latency and Unknown Outcomes

<div class="sc-lead">A timeout is an <b>unknown result</b> — not proof the operation failed.</div>

<div class="sc-chips mt-2">
  <div class="sc-chip teal sc-in" style="--d:.08s">Every remote boundary</div>
  <div class="sc-chip gold sc-in" style="--d:.14s">p95 / p99 — not averages</div>
  <div class="sc-chip sc-in" style="--d:.2s">Optional work → shorter</div>
  <div class="sc-chip bad sc-in" style="--d:.26s">Never infinite</div>
</div>

<svg viewBox="0 0 920 195" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.12s">
    <text x="40" y="30" fill="#93a6bd" style="font-size:12px">Latency distribution</text>
    <line x1="40" y1="160" x2="420" y2="160" stroke="#2a3f5c" stroke-width="2" />
    <path d="M40 150 C100 145 140 40 200 55 C250 70 280 120 340 90 C380 70 400 100 420 110" fill="none" stroke="#5eead4" stroke-width="2.5" />
    <line x1="360" y1="40" x2="360" y2="160" stroke="#f4c14a" stroke-width="2" stroke-dasharray="4 3" />
    <text x="360" y="30" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">p99</text>
    <text x="200" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:11px">average hides the slow calls</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="480" y="30" width="400" height="140" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="680" y="75" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Timeout fired</text>
    <text x="680" y="110" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Did the write succeed?</text>
    <text x="680" y="140" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Unknown — not “failed”</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Timeout⁩ را روی شبکه، پایگاه‌داده، صف، و ⁨API⁩ شخص‌ثالث بگذارید. مبنا را ⁨tail latency⁩ مثل ⁨p95⁩ و ⁨p99⁩ بگیرید، نه میانگین—چون میانگین تماس‌های کند را پنهان می‌کند. برای کار اختیاری ⁨timeout⁩ کوتاه‌تر بگذارید تا مسیر حیاتی را معطل نکند. ⁨Timeout⁩ بی‌نهایت یعنی نشت منابع.

و نکته‌ی مهم: وقتی ⁨timeout⁩ می‌خورد، نتیجه‌ی عملیات نامعلوم است—اثبات شکست نیست. شاید طرف مقابل کار را انجام داده و پاسخ گم شده. همین ابهام است که ⁨retry⁩ بدون ⁨idempotency⁩ را خطرناک می‌کند.

</div>
-->

---
layout: default
class: sc
section: Retries
---

<div class="sc-kicker">Retries</div>

# Retries: Helpful in the Right Dose

<div class="sc-lead">Retry only if <b>transient</b>, <b>safe to repeat</b>, <b>deadline allows</b>, and <b>rate is bounded</b>.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="340" y="10" width="240" height="50" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="460" y="42" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Should we retry?</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="460" :y1="60" :x2="200" :y2="100" color="#2a3f5c" :width="2" />
    <ScArrow :x1="460" :y1="60" :x2="400" :y2="100" color="#2a3f5c" :width="2" />
    <ScArrow :x1="460" :y1="60" :x2="520" :y2="100" color="#2a3f5c" :width="2" />
    <ScArrow :x1="460" :y1="60" :x2="720" :y2="100" color="#2a3f5c" :width="2" />
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="80" y="110" width="200" height="80" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="180" y="145" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">1. Transient?</text>
    <text x="180" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:11px">packet loss · election · reset</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="300" y="110" width="200" height="80" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="400" y="145" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">2. Safe to repeat?</text>
    <text x="400" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:11px">or idempotent</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="520" y="110" width="180" height="80" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="610" y="145" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">3. Time left?</text>
    <text x="610" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:11px">before deadline</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="720" y="110" width="170" height="80" rx="12" fill="rgba(167,139,250,0.12)" stroke="#a78bfa" />
    <text x="805" y="145" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="700">4. Rate bounded?</text>
    <text x="805" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:11px">budget · limits</text>
  </g>
  <g class="sc-in" style="--d:.48s">
    <text x="460" y="240" text-anchor="middle" fill="#fda4af" style="font-size:13px">Uncontrolled retries create more work and can amplify outages</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Retry⁩ برای از دست رفتن گذرای بسته، انتخاب رهبر، قطع اتصال، یا اضافه‌بار کوتاه می‌تواند کمک کند—اما کار بیشتری می‌سازد و می‌تواند قطعی را بدتر کند. قبل از ⁨retry⁩ چهار چک کنید: آیا شکست موقتی به نظر می‌رسد؟ آیا عملیات امن برای تکرار است یا با ⁨idempotency⁩ محافظت شده؟ آیا تا مهلت هنوز وقت هست؟ و آیا نرخ ⁨retry⁩ محدود شده؟

اگر یکی از این‌ها برقرار نباشد، ⁨retry⁩ را متوقف کنید. دوز درست کمک می‌کند؛ دوز بی‌کنترل خودش یک ⁨overload⁩ می‌سازد.

</div>
-->

---
layout: default
class: sc
section: Backoff
---

<div class="sc-kicker">Safeguards</div>

# Backoff, Jitter, Limits, and Budgets

<div class="sc-lead">Reduce retry storms while respecting the caller’s remaining time.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <text x="40" y="28" fill="#fda4af" style="font-size:12px" font-weight="700">Synchronized retries — storm</text>
    <line x1="40" y1="70" x2="420" y2="70" stroke="#2a3f5c" stroke-width="2" />
    <circle cx="100" cy="70" r="9" fill="#fb7185" />
    <circle cx="180" cy="70" r="9" fill="#fb7185" />
    <circle cx="260" cy="70" r="9" fill="#fb7185" />
    <circle cx="340" cy="70" r="9" fill="#fb7185" />
    <text x="230" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:11px">everyone hits at once</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <text x="500" y="28" fill="#a7f3d0" style="font-size:12px" font-weight="700">Backoff + jitter — staggered</text>
    <line x1="500" y1="70" x2="880" y2="70" stroke="#2a3f5c" stroke-width="2" />
    <circle cx="540" cy="70" r="9" fill="#34d399" />
    <circle cx="620" cy="55" r="9" fill="#34d399" />
    <circle cx="710" cy="85" r="9" fill="#34d399" />
    <circle cx="820" cy="60" r="9" fill="#34d399" />
    <text x="690" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">smoothed load</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="40" y="145" width="140" height="90" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="110" y="185" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Attempt cap</text>
    <text x="110" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:11px">small N</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="200" y="145" width="140" height="90" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="270" y="185" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Time cap</text>
    <text x="270" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:11px">before deadline</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="360" y="145" width="160" height="90" rx="12" fill="rgba(167,139,250,0.12)" stroke="#a78bfa" />
    <text x="440" y="185" text-anchor="middle" fill="#ddd6fe" style="font-size:12px" font-weight="700">Retry budget</text>
    <text x="440" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:11px">retries ≠ most traffic</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="540" y="145" width="170" height="90" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="625" y="185" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Retry-After</text>
    <text x="625" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:11px">respect rate limits</text>
  </g>
  <g class="sc-in" style="--d:.44s">
    <rect x="730" y="145" width="150" height="90" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="805" y="185" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Exp. backoff</text>
    <text x="805" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:11px">+ jitter</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

محافظ‌ها این‌ها هستند: ⁨exponential backoff⁩ تا فاصله‌ی تلاش‌ها زیاد شود؛ ⁨jitter⁩ تا همه‌ی کلاینت‌ها هم‌زمان نکوبند؛ سقف تعداد تلاش؛ سقف زمانی قبل از مهلت؛ احترام به ⁨Retry-After⁩ و محدودیت نرخ؛ و ⁨retry budget⁩ تا ⁨retry⁩ها بخش عمده‌ی ترافیک نشوند.

بدون این‌ها، ⁨retry⁩های هم‌زمان مثل طوفان به وابستگیِ در حال نقاهت می‌خورند و خودشان قطعی را طولانی می‌کنند. با بودجه‌ی زمان و تلاش، هم به مهلت فراخواننده احترام می‌گذارید، هم از تشدید خرابی جلوگیری می‌کنید.

</div>
-->

---
layout: default
class: sc
section: Retry Matrix
---

<div class="sc-kicker">Decision Matrix</div>

# Which Failures Should Be Retried?

<div class="sc-lead">Never retry permanent errors such as validation failures.</div>

<table class="sc-table mt-2">
  <thead>
    <tr>
      <th style="width:34%">Failure</th>
      <th style="width:22%">Retry?</th>
      <th>Why</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.08s">
      <td>Network timeout</td>
      <td style="color:#fde68a">Maybe</td>
      <td class="muted">Outcome may be unknown</td>
    </tr>
    <tr class="sc-in" style="--d:.12s">
      <td>HTTP 500 / 503</td>
      <td style="color:#a7f3d0">Usually</td>
      <td class="muted">Often temporary server trouble</td>
    </tr>
    <tr class="sc-in" style="--d:.16s">
      <td>HTTP 429</td>
      <td style="color:#fde68a">After delay</td>
      <td class="muted">Respect rate limits / Retry-After</td>
    </tr>
    <tr class="sc-in" style="--d:.2s">
      <td>HTTP 400 / auth failure</td>
      <td style="color:#fda4af">No</td>
      <td class="muted">Permanent — retry will not fix it</td>
    </tr>
    <tr class="sc-in" style="--d:.24s">
      <td>Payment capture timeout</td>
      <td style="color:#99f6e4">Only with idempotency key</td>
      <td class="muted">Duplicate charge risk otherwise</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

جدول تصمیم کمک می‌کند سریع فکر کنیم. ⁨Timeout⁩ شبکه: شاید—چون نتیجه ممکن است نامعلوم باشد. ⁨HTTP 500⁩ یا ⁨503⁩: معمولاً بله، چون اغلب موقتی‌اند. ⁨429⁩: بعد از تأخیر و با احترام به محدودیت نرخ. ⁨400⁩ و شکست احراز هویت: خیر—تکرار خطای دائمی را درست نمی‌کند.

و برای ⁨timeout⁩ در ⁨payment capture⁩: فقط وقتی ⁨idempotency key⁩ دارید. بدون آن، ممکن است همان پرداخت دو بار ثبت شود. پیام ساده: ⁨retry⁩ درمان خطای اعتبارسنجی یا احراز هویت نیست.

</div>
-->

---
layout: default
class: sc
section: Idempotency
---

<div class="sc-kicker">Safe Repeats</div>

# Idempotency Makes Retries Safer

<div class="sc-lead">Same operation repeated → <b>same result</b> as doing it once.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="user" :x="80" :y="120" :scale="0.55" label="Client" :labelSize="12" />
    <ScArrow :x1="115" :y1="110" :x2="220" :y2="70" color="#fb7185" :width="2" dashed label="timeout" :ly="-10" />
    <ScArrow :x1="115" :y1="130" :x2="220" :y2="170" color="#34d399" :width="2" label="retry + key" :ly="14" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="230" y="40" width="280" height="200" rx="16" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="370" y="75" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Order Service</text>
    <text x="370" y="115" text-anchor="middle" fill="#a7f3d0" style="font-size:12px">New key → process + store</text>
    <text x="370" y="145" text-anchor="middle" fill="#99f6e4" style="font-size:12px">Known key → stored result</text>
    <text x="370" y="175" text-anchor="middle" fill="#fde68a" style="font-size:12px">In progress → safe wait</text>
    <text x="370" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:11px">durable store — not memory only</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScGlyph kind="db" :x="640" :y="140" :scale="0.6" label="Idempotency store" :labelSize="12" state="ok" />
    <text x="800" y="100" fill="#d5e0ee" style="font-size:12px">Protects against:</text>
    <text x="800" y="128" fill="#93a6bd" style="font-size:11px">client retries</text>
    <text x="800" y="150" fill="#93a6bd" style="font-size:11px">duplicate messages</text>
    <text x="800" y="172" fill="#93a6bd" style="font-size:11px">worker restarts</text>
    <text x="800" y="194" fill="#93a6bd" style="font-size:11px">at-least-once queues</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Idempotency⁩ یعنی تکرار یک عملیات همان نتیجه‌ای را بدهد که یک‌بار انجام دادنش می‌دهد. در ساخت سفارش، سرور ⁨idempotency key⁩ را با نتیجه نگه می‌دارد: کلید جدید → پردازش و ذخیره‌ی پاسخ؛ کلید شناخته‌شده → برگرداندن پاسخ ذخیره‌شده؛ کلید در حال پردازش → پاسخ امن «در حال پردازش» یا انتظار طبق سیاست.

این از ⁨retry⁩ کلاینت بعد از ⁨timeout⁩، تحویل تکراری پیام، ری‌استارت ⁨worker⁩، و پردازش ⁨at-least-once⁩ صف محافظت می‌کند. نکته‌ی حیاتی: برای عملیات مهم، رکورد ⁨idempotency⁩ باید بادوام باشد. کش حافظه‌ای ممکن است درست وسط همان خرابی که به ⁨retry⁩ نیاز دارید، ناپدید شود.

</div>
-->

---
layout: default
class: sc
section: Breakers
---

<div class="sc-kicker">Containment</div>

# Circuit Breakers: Stop Calling a Failing Dependency

<div class="sc-lead">Fail fast while the dependency is failing — then probe carefully.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.1s">
    <rect x="40" y="40" width="250" height="190" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="165" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:16px" font-weight="800">Closed</text>
    <text x="165" y="125" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Calls flow</text>
    <text x="165" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Failures are counted</text>
    <text x="165" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Threshold → Open</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="335" y="40" width="250" height="190" rx="16" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="460" y="85" text-anchor="middle" fill="#fda4af" style="font-size:16px" font-weight="800">Open</text>
    <text x="460" y="125" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Fail quickly</text>
    <text x="460" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">No dependency call</text>
    <text x="460" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Cooldown → Half-open</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="630" y="40" width="250" height="190" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="755" y="85" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Half-open</text>
    <text x="755" y="125" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Few trial calls</text>
    <text x="755" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Success → Closed</text>
    <text x="755" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Fail → Open again</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Circuit breaker⁩ تماس با وابستگیِ در حال شکست را متوقف می‌کند تا فراخواننده‌ها مدام منتظر نمانند، ⁨timeout⁩ نخورند، ⁨retry⁩ نکنند و منابع را نخورند. در حالت ⁨Closed⁩ تماس‌ها می‌روند و شکست‌ها شمرده می‌شوند. وقتی نرخ شکست از آستانه رد شد، ⁨Open⁩ می‌شود و سریع شکست می‌دهد بدون تماس. بعد از ⁨cooldown⁩، ⁨Half-open⁩ تعداد کمی تماس آزمایشی اجازه می‌دهد.

برای سرویس‌های داخلی، پایگاه‌داده و کش، خوشه‌ی جستجو، ⁨API⁩ شخص‌ثالث و تماس‌های کند شبکه مفید است. اما شکست سریع به‌تنهایی کافی نیست—باید با ⁨fallback⁩ امن، خطای واضح، یا استراتژی صف همراه شود.

</div>
-->

---
layout: default
class: sc
section: Bulkheads
---

<div class="sc-kicker">Isolation</div>

# Bulkheads: Keep One Failure in Its Lane

<div class="sc-lead">Isolate resources so one failing area cannot consume everything.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="20" width="400" height="230" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="230" y="55" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Shared pool</text>
    <rect x="70" y="80" width="320" height="50" rx="10" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" />
    <text x="230" y="110" text-anchor="middle" fill="#fde68a" style="font-size:13px">Recommendations filling threads…</text>
    <text x="230" y="170" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Checkout blocked</text>
    <text x="230" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:12px">search · analytics wait too</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="490" y="20" width="400" height="230" rx="16" fill="rgba(52,211,153,0.08)" stroke="#34d399" />
    <text x="690" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Isolated pools</text>
    <rect x="520" y="80" width="110" height="70" rx="10" fill="rgba(52,211,153,0.16)" stroke="#34d399" />
    <text x="575" y="120" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Checkout</text>
    <rect x="650" y="80" width="110" height="70" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="705" y="112" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">Recs</text>
    <text x="705" y="132" text-anchor="middle" fill="#fda4af" style="font-size:10px">slow OK</text>
    <rect x="780" y="80" width="90" height="70" rx="10" fill="rgba(167,139,250,0.14)" stroke="#a78bfa" />
    <text x="825" y="120" text-anchor="middle" fill="#ddd6fe" style="font-size:12px" font-weight="700">Analytics</text>
    <text x="690" y="200" text-anchor="middle" fill="#99f6e4" style="font-size:13px">Failure contained</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مثال منبع را تصور کنید: یک استخر مشترک برای ⁨checkout⁩، جستجو، پیشنهادها و ⁨analytics⁩. اگر پیشنهادها کند شوند، استخر را پر می‌کنند و ⁨checkout⁩ هم گیر می‌کند. ⁨Bulkhead⁩ منابع را جدا می‌کند: استخر نخ، استخر اتصال، صف، استخر ⁨worker⁩، کاربر پایگاه‌داده، محدودیت اتصال، یا حتی ⁨deployment⁩ جدا در ⁨Kubernetes⁩ برای مسیر حیاتی و اختیاری.

محدودیت per-tenant هم جلوی این را می‌گیرد که یک مشتری سنگین بقیه را گرسنه بگذارد. هدف، حذف خرابی نیست—محصور کردنش است تا یک لاین، کل سیستم را نخورد.

</div>
-->

---
layout: default
class: sc
section: Shedding
---

<div class="sc-kicker">Pressure Control</div>

# Load Shedding and Backpressure

<div class="sc-lead"><b>Shedding</b> rejects work · <b>Backpressure</b> asks upstream to slow down</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="user" :x="80" :y="80" :scale="0.45" label="Checkout" :labelSize="11" state="ok" />
    <ScGlyph kind="user" :x="80" :y="170" :scale="0.45" label="Analytics" :labelSize="11" state="dim" />
    <ScArrow :x1="115" :y1="80" :x2="250" :y2="110" color="#34d399" :width="2" />
    <ScArrow :x1="115" :y1="170" :x2="250" :y2="150" color="#fb7185" :width="2" dashed />
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="260" y="50" width="280" height="180" rx="16" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="400" y="95" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Overloaded service</text>
    <text x="400" y="135" text-anchor="middle" fill="#a7f3d0" style="font-size:13px">Protect checkout capacity</text>
    <text x="400" y="170" text-anchor="middle" fill="#fda4af" style="font-size:13px">Reject low-priority traffic</text>
    <text x="400" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:11px">429 · concurrency limits · bounded queues</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="580" y="50" width="300" height="180" rx="16" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="730" y="90" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Make explicit</text>
    <text x="730" y="125" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">Protected vs rejected traffic</text>
    <text x="730" y="155" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">Errors callers see</text>
    <text x="730" y="185" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">Retry guidance · recovery reserve</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Load shedding⁩ عمداً کار را رد می‌کند تا سلامت سیستم حفظ شود. ⁨Backpressure⁩ از بالادست می‌خواهد کندتر شود. ابزارها: محدودیت نرخ با ⁨HTTP 429⁩؛ سقف همزمانی؛ صف کران‌دار وقتی ⁨backlog⁩ زیاد است؛ ⁨priority shedding⁩ که ترافیک کم‌اهمیت مثل ⁨analytics⁩ را قبل از ⁨checkout⁩ حیاتی می‌اندازد؛ و کنترل جریان برای کوچک کردن پنجره‌ی تولیدکننده.

پذیرش همه‌چیز تا فروپاشی، استراتژی نیست. صریح کنید چه ترافیکی محافظت می‌شود، چه چیزی رد می‌شود، فراخواننده چه خطایی می‌بیند، آیا و کی ⁨retry⁩ مجاز است، و چه ظرفیتی برای بازیابی رزرو شده.

</div>
-->

---
layout: default
class: sc
section: Fallbacks
---

<div class="sc-kicker">Degraded Modes</div>

# Fallbacks and Degraded Modes

<div class="sc-lead">Useful when preferred dependency data is unavailable — <b>unsafe when silent or stale in critical paths</b>.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="app" :x="100" :y="130" :scale="0.55" label="Service" :labelSize="12" />
    <ScArrow :x1="140" :y1="130" :x2="240" :y2="130" color="#a5b4fc" :width="2" />
    <ScGlyph kind="db" :x="290" :y="130" :scale="0.55" label="Preferred" :labelSize="12" state="hot" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="290" :y1="170" :x2="420" :y2="210" color="#34d399" :width="2" />
    <rect x="430" y="160" width="200" height="90" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="530" y="195" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Safe fallbacks</text>
    <text x="530" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:11px">cache · hide · queue · read-only</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="290" :y1="90" :x2="420" :y2="60" color="#fb7185" :width="2" dashed />
    <rect x="430" y="20" width="200" height="90" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="530" y="55" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">Unsafe path</text>
    <text x="530" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:11px">stale balance · bypass auth</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="680" y="70" width="210" height="140" rx="14" fill="rgba(21,35,56,0.92)" stroke="#f4c14a" />
    <text x="785" y="110" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Rule</text>
    <text x="785" y="145" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">Safe · visible · tested</text>
    <text x="785" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Never silently drop payment</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Fallback⁩ یعنی وقتی وابستگی یا داده‌ی ترجیحی نیست، چه کار کنیم: داده‌ی محصول کش‌شده، پنهان کردن پیشنهادها، آخرین مکان شناخته‌شده، صف کردن ایمیل، یا حالت فقط‌خواندنی هنگام ⁨failover⁩ پایگاه‌داده.

ریسک‌ها واقعی‌اند: کش ممکن است کهنه یا ناامن باشد؛ پیش‌فرض‌ها گمراه‌کننده؛ پاسخ ناقص فقط اگر فیلدهای حیاتی کم نباشند؛ حالت فقط‌خواندنی نیاز به بازخورد واضح دارد؛ صف مشکل را به ⁨backlog⁩ و پردازش تکراری منتقل می‌کند. هرگز موجودی حساب کهنه را «فعلی» نشان ندهید، مجوز را چون ⁨auth⁩ پایین است دور نزنید، و رویداد پرداخت را بی‌صدا دور نیندازید. ⁨Fallback⁩ بد از خود خطا بدتر است—باید امن، قابل‌دیدن، و تست‌شده باشد.

</div>
-->

---
layout: default
class: sc
section: Queues
---

<div class="sc-kicker">Async Buffering</div>

# Queues: Buffering Adds Failure Modes

<div class="sc-lead">Queues absorb bursts — and introduce new ways to fail.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="app" :x="90" :y="130" :scale="0.55" label="Producer" :labelSize="12" state="ok" />
    <ScArrow :x1="130" :y1="130" :x2="230" :y2="130" color="#d8b4fe" :width="2.2" />
    <ScGlyph kind="queue" :x="280" :y="130" :scale="0.6" label="Queue" :labelSize="12" />
    <ScArrow :x1="330" :y1="130" :x2="430" :y2="130" color="#d8b4fe" :width="2.2" />
    <ScGlyph kind="worker" :x="490" :y="130" :scale="0.55" label="Consumer" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <path d="M490 165 Q490 220 380 220 Q280 220 280 165" fill="none" stroke="#f4c14a" stroke-width="2" stroke-dasharray="5 4" />
    <text x="385" y="245" text-anchor="middle" fill="#fde68a" style="font-size:12px">retry / delayed redelivery</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="600" y="40" width="280" height="190" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="740" y="80" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="800">New failure modes</text>
    <text x="740" y="120" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">Duplicate delivery</text>
    <text x="740" y="148" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">Crash before ack</text>
    <text x="740" y="176" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">Poison messages</text>
    <text x="740" y="204" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">Growing backlog</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

صف‌ها انفجار ترافیک را جذب می‌کنند و می‌گذارند تولیدکننده ادامه دهد وقتی مصرف‌کننده در دسترس نیست. اما حالت‌های شکست تازه می‌آورند: پیام ممکن است بیش از یک‌بار تحویل شود؛ مصرف‌کننده بعد از انجام کار و قبل از ⁨ack⁩ کرش کند؛ پیام سمی برای همیشه ⁨retry⁩ شود؛ و ⁨backlog⁩ رشد کند.

پس صف جادوی حذف خرابی نیست—جابه‌جایی و تغییر شکل آن است. طراحی مصرف‌کننده و مالکیت صف باید این واقعیت‌ها را از روز اول در نظر بگیرد.

</div>
-->

---
layout: default
class: sc
section: DLQ
---

<div class="sc-kicker">Queue Ownership</div>

# DLQs, Replay, and Queue Ownership

<div class="sc-lead">A DLQ is a <b>work queue</b> for investigation, repair, and replay — not a trash can.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="queue" :x="80" :y="120" :scale="0.5" label="Main queue" :labelSize="11" />
    <ScArrow :x1="120" :y1="120" :x2="200" :y2="120" color="#d8b4fe" :width="2" />
    <ScGlyph kind="worker" :x="250" :y="120" :scale="0.5" label="Worker" :labelSize="11" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="290" :y1="100" :x2="380" :y2="70" color="#34d399" :width="2" label="ack after success" :ly="-8" />
    <text x="430" y="55" fill="#a7f3d0" style="font-size:12px" font-weight="700">Done</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <ScArrow :x1="290" :y1="140" :x2="380" :y2="170" color="#f4c14a" :width="2" />
    <rect x="390" y="145" width="160" height="55" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="470" y="178" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Bounded retry</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <ScArrow :x1="560" :y1="170" :x2="640" :y2="170" color="#fb7185" :width="2" />
    <ScGlyph kind="queue" :x="700" :y="170" :scale="0.5" label="DLQ" :labelSize="11" state="hot" />
  </g>
  <g class="sc-in" style="--d:.42s">
    <rect x="620" y="40" width="260" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="750" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Repair → Replay tooling</text>
    <text x="750" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Monitor oldest-message age</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مصرف‌کننده باید برای اجرای بیش از یک‌بار امن باشد؛ ⁨ack⁩ فقط بعد از پردازش موفق؛ ⁨retry⁩ با تأخیر و سقف؛ شکست‌های تکراری به ⁨dead-letter queue⁩؛ ابزار ⁨replay⁩؛ و پایش سن قدیمی‌ترین پیام علاوه بر تعداد.

⁨DLQ⁩ سطل زباله نیست—صف کاری برای تحقیق، تعمیر و پخش مجدد است. اگر ⁨DLQ⁩ مالک نداشته باشد، عملاً از دست رفتن پنهان داده دارید: پیام‌ها «جایی» هستند، اما کسی مسئول بازگرداندنشان نیست.

</div>
-->

---
layout: default
class: sc
section: Failover
---

<div class="sc-kicker">Continuity</div>

# Replication and Failover: Stateless vs. Stateful

<div class="sc-lead">Replication keeps copies · Failover moves traffic or leadership to a healthy component.</div>

<div class="sc-grid-2 mt-3">
  <div class="sc-card good sc-in" style="--d:.1s">
    <div class="sc-card-title" style="color:#a7f3d0">Stateless</div>
    <div class="sc-card-sub mt-3">
      Multiple instances behind a load balancer<br><br>
      Remove unhealthy · platform restarts/replaces<br><br>
      Usually straightforward
    </div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.22s">
    <div class="sc-card-title" style="color:#fda4af">Stateful</div>
    <div class="sc-card-sub mt-3">
      New owner must have the right data<br><br>
      Old owner must stop writing<br><br>
      Harder — risk of split ownership
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Replication⁩ کپی‌های اضافه از داده یا سرویس نگه می‌دارد؛ ⁨failover⁩ ترافیک یا رهبری را به جزء سالم منتقل می‌کند. ⁨Failover⁩ بدون حالت معمولاً ساده است: چند نمونه پشت ⁨load balancer⁩، حذف ناسالم‌ها، ری‌استارت یا جایگزینی توسط پلتفرم.

⁨Failover⁩ حالت‌دار سخت‌تر است: مالک جدید باید داده‌ی درست داشته باشد و مالک قدیمی باید نوشتن را متوقف کند. بپرسید: آیا نوشتن‌ها منتظر ⁨replica⁩ می‌مانند؟ چقدر از دست رفتن داده قابل‌قبول است؟ چه کسی ارتقا می‌دهد؟ چطور از دو ⁨primary⁩ جلوگیری می‌کنید؟ و ⁨replica⁩ قبل از سرویس‌دهی خواندن چطور به روز می‌شود؟

</div>
-->

---
layout: default
class: sc
section: Replication
---

<div class="sc-kicker">Trade-offs</div>

# Replication Choices and Failover Safety

<div class="sc-lead">Unsafe automatic failover can turn a short outage into corrupted data.</div>

<table class="sc-table mt-2" style="font-size:1.05rem">
  <thead>
    <tr>
      <th>Choice</th>
      <th>Gain</th>
      <th>Cost / Risk</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.08s">
      <td>Active-passive</td>
      <td class="muted">Simpler ownership</td>
      <td class="muted">Standby capacity idle</td>
    </tr>
    <tr class="sc-in" style="--d:.12s">
      <td>Active-active</td>
      <td class="muted">Better capacity use</td>
      <td class="muted">Conflicts harder</td>
    </tr>
    <tr class="sc-in" style="--d:.16s">
      <td>Synchronous replication</td>
      <td class="muted">Lower data-loss risk</td>
      <td class="muted">More latency · lower availability</td>
    </tr>
    <tr class="sc-in" style="--d:.2s">
      <td>Asynchronous replication</td>
      <td class="muted">Lower latency</td>
      <td class="muted">May lose recent writes</td>
    </tr>
    <tr class="sc-in" style="--d:.24s">
      <td>Quorum failover</td>
      <td class="muted">Prevents split-brain</td>
      <td class="muted">Minority partition cannot write</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

فقط همان بده‌بستان‌های منبع را به خاطر بسپارید: ⁨Active-passive⁩ مالکیت ساده‌تری دارد اما ظرفیت آماده‌به‌کار بیکار می‌ماند؛ ⁨Active-active⁩ از ظرفیت بهتر استفاده می‌کند اما تعارض‌ها سخت‌ترند. ⁨Replication⁩ همزمان ریسک از دست رفتن داده را کم می‌کند اما تأخیر می‌افزاید و دسترس‌پذیری را پایین می‌آورد؛ ناهمزمان تأخیر را کم می‌کند اما اگر ⁨failover⁩ قبل از رسیدن ⁨replica⁩ باشد، نوشتن‌های اخیر ممکن است از دست بروند.

⁨Quorum failover⁩ جلوی ⁨split-brain⁩ را می‌گیرد، اما پارتیشن اقلیت نمی‌تواند بنویسد. ⁨Failover⁩ خودکار فقط وقتی مفید است که امن باشد. ⁨Failover⁩ حالت‌دارِ ناامن می‌تواند یک قطعی کوتاه را به داده‌ی خراب تبدیل کند.

</div>
-->

---
layout: default
class: sc
section: Consensus
---

<div class="sc-kicker">Agreement</div>

# Consensus for Critical Decisions

<div class="sc-lead">Use consensus for <b>small, critical decisions</b> — not every user request.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="400" height="210" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="240" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Quorum agrees on</text>
    <ScGlyph kind="worker" :x="120" :y="140" :scale="0.42" label="N1" :labelSize="10" state="ok" />
    <ScGlyph kind="worker" :x="240" :y="140" :scale="0.42" label="N2" :labelSize="10" state="ok" />
    <ScGlyph kind="worker" :x="360" :y="140" :scale="0.42" label="N3" :labelSize="10" state="ok" />
    <text x="240" y="210" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">leader · commit · shard · lock · membership</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="480" y="30" width="400" height="210" rx="16" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="680" y="70" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Ordinary requests</text>
    <text x="680" y="120" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Stay off the global</text>
    <text x="680" y="150" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">consensus path</text>
    <text x="680" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:12px">unless truly required</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

گاهی توافق لازم است: انتخاب رهبر، نوشتن‌های ⁨committed⁩، مالکیت ⁨shard⁩، قفل توزیع‌شده، و عضویت خوشه. سازوکارهایی مثل ⁨Raft⁩ و ⁨Paxos⁩ کمک می‌کنند نودها با وجود کرش و از دست رفتن پیام توافق کنند—به شرطی که اکثریت هنوز بتوانند حرف بزنند.

هزینه‌ها واقعی‌اند: تماس شبکه‌ی اضافه، دسترس‌پذیری کمتر بدون اکثریت، پیچیدگی عملیاتی، تغییر عضویت محتاطانه، و لاگ بادوام. از اجماع برای تصمیم‌های کوچک و حیاتی استفاده کنید؛ هر درخواست کاربر را از مسیر اجماع سراسری رد نکنید مگر واقعاً لازم باشد.

</div>
-->

---
layout: default
class: sc
section: Observability
---

<div class="sc-kicker">Visibility</div>

# Observability: See More Than Uptime

<div class="sc-lead">A service can be “up” and still failing users.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="20" width="420" height="230" rx="16" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="240" y="55" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Four basic signals</text>
    <text x="120" y="110" text-anchor="middle" fill="#a7f3d0" style="font-size:13px">Traffic</text>
    <text x="240" y="110" text-anchor="middle" fill="#fda4af" style="font-size:13px">Errors</text>
    <text x="360" y="110" text-anchor="middle" fill="#fde68a" style="font-size:13px">Latency</text>
    <text x="240" y="160" text-anchor="middle" fill="#99f6e4" style="font-size:13px">Saturation</text>
    <text x="240" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Core service health</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="480" y="20" width="410" height="230" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
    <text x="685" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Distributed-system signals</text>
    <text x="580" y="100" fill="#d5e0ee" style="font-size:12px">Timeouts / dependency</text>
    <text x="790" y="100" fill="#d5e0ee" style="font-size:12px">Retries · budgets</text>
    <text x="580" y="130" fill="#d5e0ee" style="font-size:12px">Breaker state</text>
    <text x="790" y="130" fill="#d5e0ee" style="font-size:12px">Queue age</text>
    <text x="580" y="160" fill="#d5e0ee" style="font-size:12px">Replication lag</text>
    <text x="790" y="160" fill="#d5e0ee" style="font-size:12px">Leader changes</text>
    <text x="580" y="190" fill="#d5e0ee" style="font-size:12px">DLQ · replay</text>
    <text x="790" y="190" fill="#d5e0ee" style="font-size:12px">Deploy version</text>
    <text x="685" y="225" text-anchor="middle" fill="#fde68a" style="font-size:11px">Alert on user impact · recovery capacity</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

چهار سیگنال پایه: ترافیک، خطا، تأخیر، و اشباع. در سیستم توزیع‌شده بیشتر ببینید: نرخ ⁨timeout⁩ به ازای وابستگی، نرخ ⁨retry⁩ و مصرف بودجه، تغییر حالت ⁨breaker⁩، عمق صف و سن قدیمی‌ترین پیام، ⁨replication lag⁩، تغییر رهبر و ⁨failover⁩، اندازه‌ی ⁨DLQ⁩ و وضعیت ⁨replay⁩، سوختن بودجه‌ی خطا، و نسخه‌ی ⁨deployment⁩ هر نمونه.

سرویس می‌تواند «بالا» باشد و هنوز به کاربرها شکست بدهد. هشدار را به تأثیر روی کاربر یا کاهش ظرفیت بازیابی گره بزنید—نه فقط به ⁨uptime⁩ سبز.

</div>
-->

---
layout: default
class: sc
section: Automation
---

<div class="sc-kicker">Response</div>

# Safe Automation and Human Judgment

<div class="sc-lead">Automate known-safe actions · page humans when data safety is at risk.</div>

<div class="sc-grid-2 mt-3">
  <div class="sc-card good sc-in" style="--d:.1s">
    <div class="sc-card-title" style="color:#a7f3d0">Known safe → automate</div>
    <div class="sc-card-sub mt-3">
      Restart crashed stateless process<br><br>
      Remove unhealthy instance<br><br>
      Rollback on error spike<br><br>
      Scale consumers when queue age grows
    </div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.22s">
    <div class="sc-card-title" style="color:#fda4af">Context / data safety → verify or page</div>
    <div class="sc-card-sub mt-3">
      Do not promote a database without proving the old primary cannot write<br><br>
      Avoid automation whose safety depends on unverified context<br><br>
      Prefer fencing before dangerous ownership changes
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

اتوماسیون برای اقدامات شناخته‌شده‌ی امن مناسب است: ری‌استارت فرایند بدون حالتِ کرش‌کرده، حذف نمونه‌ی ناسالم، ⁨rollback⁩ وقتی خطا اوج می‌گیرد، یا مقیاس‌کردن مصرف‌کننده‌ها وقتی سن صف بالا می‌رود. وقتی ایمنی داده در خطر است، انسان را صفحه‌کنید.

از اتوماسیونی که ایمنی‌اش به زمینه وابسته است دوری کنید مگر سیستم بتواند شرایط را اثبات کند. مثال منبع: ارتقای پایگاه‌داده بدون ⁨fencing⁩—یعنی بدون اثبات اینکه ⁨primary⁩ قدیمی دیگر نمی‌نویسد—خطرناک است. مرز این است: کار برگشت‌پذیر و کم‌ریسک را خودکار کنید؛ مالکیت داده را فقط با اثبات ایمنی جابه‌جا کنید.

</div>
-->

---
layout: default
class: sc
section: Testing
---

<div class="sc-kicker">Proof</div>

# Failure Testing: Prove the Behavior

<div class="sc-lead">Untested failure handling is only theory.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="30" width="540" height="210" rx="16" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="300" y="70" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Inject &amp; verify</text>
    <text x="120" y="115" fill="#d5e0ee" style="font-size:12px">Kill instance mid-request</text>
    <text x="380" y="115" fill="#d5e0ee" style="font-size:12px">Add dependency latency</text>
    <text x="120" y="145" fill="#d5e0ee" style="font-size:12px">Drop service traffic</text>
    <text x="380" y="145" fill="#d5e0ee" style="font-size:12px">Return downstream 500s</text>
    <text x="120" y="175" fill="#d5e0ee" style="font-size:12px">Fill worker queues</text>
    <text x="380" y="175" fill="#d5e0ee" style="font-size:12px">Stop replica · force breaker</text>
    <text x="120" y="205" fill="#d5e0ee" style="font-size:12px">Replay DLQ messages</text>
    <text x="380" y="205" fill="#d5e0ee" style="font-size:12px">Expire TLS in staging</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="600" y="30" width="290" height="210" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="745" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Progression</text>
    <text x="745" y="120" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">1. Low-risk / staging</text>
    <text x="745" y="150" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">2. Clear stop conditions</text>
    <text x="745" y="180" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">3. Small blast radius</text>
    <text x="745" y="210" text-anchor="middle" fill="#fde68a" style="font-size:12px">Owner + monitoring</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مدیریت شکستِ تست‌نشده فقط نظریه است. تست کنید: کشتن سرویس وسط درخواست، افزودن تأخیر به وابستگی، قطع ترافیک سرویس‌به‌سرویس، برگرداندن ⁨500⁩ از پایین‌دست، پر کردن صف ⁨worker⁩، منقضی کردن گواهی ⁨TLS⁩ در ⁨staging⁩، ⁨deploy⁩ اسکیمای ناسازگار در ⁨staging⁩، توقف یک ⁨replica⁩ و اندازه‌گیری رسیدن، اجبار ⁨circuit breaker⁩ به ⁨Open⁩، و ⁨replay⁩ پیام‌های ⁨DLQ⁩.

از محیط کم‌ریسک با شرایط توقف روشن شروع کنید؛ بعد با شعاع انفجار کوچک، پایش، و یک مالک مسئول، با احتیاط در تولید آزمایش کنید. تزریق خطا باید رفتار مورد انتظار را ثابت کند—نه هرج‌ومرج برای خودش.

</div>
-->

---
layout: default
class: sc
section: Compose
---

<div class="sc-kicker">Composition</div>

# How the Patterns Fit Together

<div class="sc-lead">Patterns complement each other — none replaces the rest.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="30" width="140" height="70" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="90" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Deadline +</text>
    <text x="90" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">timeouts</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="165" :y1="65" :x2="195" :y2="65" color="#2a3f5c" :width="2" />
    <rect x="200" y="30" width="120" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="260" y="70" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Retry safe?</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="325" :y1="65" :x2="355" :y2="65" color="#2a3f5c" :width="2" />
    <rect x="360" y="30" width="160" height="70" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="440" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">Idempotency +</text>
    <text x="440" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">backoff / budget</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="525" :y1="65" :x2="555" :y2="65" color="#2a3f5c" :width="2" />
    <rect x="560" y="30" width="140" height="70" rx="12" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="630" y="70" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">Circuit breaker</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="705" :y1="65" :x2="735" :y2="65" color="#2a3f5c" :width="2" />
    <rect x="740" y="30" width="150" height="70" rx="12" fill="rgba(167,139,250,0.14)" stroke="#a78bfa" />
    <text x="815" y="60" text-anchor="middle" fill="#ddd6fe" style="font-size:11px" font-weight="700">Fallback or</text>
    <text x="815" y="80" text-anchor="middle" fill="#ddd6fe" style="font-size:11px" font-weight="700">clear error</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <rect x="120" y="140" width="280" height="95" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="260" y="180" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Bulkheads around resources</text>
    <text x="260" y="208" text-anchor="middle" fill="#93a6bd" style="font-size:12px">contain one dependency’s blast radius</text>
  </g>
  <g class="sc-in" style="--d:.46s">
    <rect x="440" y="140" width="360" height="95" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="620" y="180" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Observability across the full path</text>
    <text x="620" y="208" text-anchor="middle" fill="#93a6bd" style="font-size:12px">metrics · logs · traces · which failure is active</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یک مسیر درخواست تاب‌آور این‌طور جمع می‌شود: ⁨deadline⁩ سرتاسری و ⁨timeout⁩ به ازای وابستگی؛ ⁨retry⁩ فقط برای عملیات امن، با ⁨backoff⁩، ⁨jitter⁩، سقف تلاش و زمان، و بودجه؛ ⁨idempotency key⁩ برای اثرات جانبی؛ ⁨circuit breaker⁩ برای توقف تماس با وابستگی شکست‌خورده؛ ⁨bulkhead⁩ تا یک وابستگی همه‌ی منابع را نخورد؛ ⁨fallback⁩ امن یا خطای واضح؛ و مشاهده‌پذیری که نشان دهد کدام خرابی فعال است.

این الگوها جایگزین هم نیستند—مکمل‌اند. حذف یکی، بقیه را هم ضعیف می‌کند.

</div>
-->

---
layout: default
class: sc
section: Mistakes
---

<div class="sc-kicker">Anti-Patterns</div>

# Common Mistakes

<div class="sc-lead">Shortcuts that remove a safeguard — not isolated “tool failures.”</div>

<div style="display:grid;grid-template-columns:1fr 1fr 1fr 1fr 1fr;gap:0.55rem;margin-top:0.8rem">
  <div class="sc-card bad sc-in" style="--d:.06s;padding:0.65rem">
    <div style="color:#fda4af;font-weight:700;font-size:0.95rem">No timeout</div>
    <div class="sc-card-sub" style="font-size:0.85rem;margin-top:0.35rem">Threads &amp; slots leak</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.1s;padding:0.65rem">
    <div style="color:#fda4af;font-weight:700;font-size:0.95rem">Retry everything</div>
    <div class="sc-card-sub" style="font-size:0.85rem;margin-top:0.35rem">Amplifies outages</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.14s;padding:0.65rem">
    <div style="color:#fda4af;font-weight:700;font-size:0.95rem">Non-idempotent retry</div>
    <div class="sc-card-sub" style="font-size:0.85rem;margin-top:0.35rem">Duplicate side effects</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.18s;padding:0.65rem">
    <div style="color:#fda4af;font-weight:700;font-size:0.95rem">One shared pool</div>
    <div class="sc-card-sub" style="font-size:0.85rem;margin-top:0.35rem">Optional blocks critical</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.22s;padding:0.65rem">
    <div style="color:#fda4af;font-weight:700;font-size:0.95rem">Unbounded queues</div>
    <div class="sc-card-sub" style="font-size:0.85rem;margin-top:0.35rem">Backlog without limit</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.26s;padding:0.65rem">
    <div style="color:#fda4af;font-weight:700;font-size:0.95rem">Unsafe fallback</div>
    <div class="sc-card-sub" style="font-size:0.85rem;margin-top:0.35rem">Stale / silent damage</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.3s;padding:0.65rem">
    <div style="color:#fda4af;font-weight:700;font-size:0.95rem">Failover w/o fencing</div>
    <div class="sc-card-sub" style="font-size:0.85rem;margin-top:0.35rem">Split ownership</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.34s;padding:0.65rem">
    <div style="color:#fda4af;font-weight:700;font-size:0.95rem">Uptime only</div>
    <div class="sc-card-sub" style="font-size:0.85rem;margin-top:0.35rem">Misses user pain</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.38s;padding:0.65rem">
    <div style="color:#fda4af;font-weight:700;font-size:0.95rem">Unowned DLQ</div>
    <div class="sc-card-sub" style="font-size:0.85rem;margin-top:0.35rem">Hidden data loss</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.42s;padding:0.65rem">
    <div style="color:#fda4af;font-weight:700;font-size:0.95rem">Never test</div>
    <div class="sc-card-sub" style="font-size:0.85rem;margin-top:0.35rem">Theory, not proof</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

این‌ها شکست ابزار نیستند—حذف محافظ‌اند. بدون ⁨timeout⁩ منابع نشت می‌کنند. ⁨Retry⁩ همه‌چیز قطعی را تشدید می‌کند. ⁨Retry⁩ کار غیر ⁨idempotent⁩ اثر تکراری می‌سازد. یک استخر مشترک مسیر اختیاری را روی مسیر حیاتی می‌اندازد. صف بی‌کران ⁨backlog⁩ بی‌حد می‌سازد. ⁨Fallback⁩ ناامن داده‌ی کهنه یا آسیب خاموش می‌دهد. ⁨Failover⁩ بدون ⁨fencing⁩ مالکیت دوگانه می‌سازد. فقط ⁨uptime⁩ درد کاربر را نمی‌بیند. ⁨DLQ⁩ بدون مالک، از دست رفتن پنهان داده است. و بدون تست، تاب‌آوری فقط روی کاغذ است.

</div>
-->

---
layout: default
class: sc
section: Close
---

<div class="sc-kicker">Conclusion</div>

# Limit Damage, Protect What Matters

<div class="sc-lead">Do not pretend failures can be eliminated — make them limited, visible, recoverable, and safe.</div>

<svg viewBox="0 0 920 245" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="30" width="130" height="160" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="85" y="90" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Detect</text>
    <text x="85" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Name failure</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="165" y="30" width="130" height="160" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="230" y="90" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Protect</text>
    <text x="230" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Invariants</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="310" y="30" width="130" height="160" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="375" y="90" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="800">Contain</text>
    <text x="375" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Limit waiting</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="455" y="30" width="130" height="160" rx="14" fill="rgba(167,139,250,0.12)" stroke="#a78bfa" />
    <text x="520" y="90" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="800">Degrade</text>
    <text x="520" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Deliberately</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="600" y="30" width="130" height="160" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="665" y="90" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Recover</text>
    <text x="665" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Retry safely</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="745" y="30" width="150" height="160" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="820" y="90" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Learn</text>
    <text x="820" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Observe · test</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی فلسفه‌ی منبع: اول خرابی را نام ببرید. از ⁨invariant⁩ها محافظت کنید. انتظار را محدود کنید. با احتیاط ⁨retry⁩ کنید. با ⁨breaker⁩، ⁨bulkhead⁩، ⁨shedding⁩ و ⁨backpressure⁩ خرابی را محصور کنید. فقط به‌صورت عمدی و امن تنزل دهید. صف‌ها را ⁨at-least-once⁩ فرض کنید مگر خلافش ثابت شود. ⁨Failover⁩ حالت‌دار را محافظه‌کار نگه دارید. و سیستم را با مشاهده‌پذیری، اتوماسیون امن، ⁨runbook⁩ و تست شکست پشتیبانی کنید.

قرار نیست خرابی را حذف کنیم. قرار است محدود، قابل‌دیدن، قابل‌بازیابی، و برای بخش‌های حیاتی کسب‌وکار امنش کنیم. از همراهی‌تان تا پایان ممنونم. موفق باشید.

</div>
-->
