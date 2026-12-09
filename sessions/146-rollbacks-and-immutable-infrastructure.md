---
theme: default
title: Rollbacks and Immutable Infrastructure
info: |
  Rollbacks and Immutable Infrastructure: Reproducible releases, safer
  replacements, and reliable recovery — System Design Fundamentals, Session 146.
  A Persian-narrated educational video covering mutable vs immutable servers,
  configuration drift and snowflakes, the immutable release lifecycle, build
  once deploy many, stateless servers, rollback options and speeds, fixed image
  tags vs latest, irreversible side effects, expand-contract schema
  compatibility, configuration as code, roll-back vs roll-forward decisions,
  and automated rollbacks with bake time. All slide text is English; speaker
  notes are Persian.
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
  ogTitle: Rollbacks and Immutable Infrastructure
  ogDescription: Versioned images, stateless servers, and reliable recovery
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 146</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Release Engineering</div>
<h1 style="font-size: 1.4rem; line-height: 1.12">Rollbacks and<br>Immutable Infrastructure<br><span style="color:#f4c14a">Reproducible Recovery</span></h1>
<div class="mt-4 text-base muted leading-snug" style="max-width:26rem">
Reproducible releases, safer replacements, and reliable recovery
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 300" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <text x="230" y="26" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Versioned fleet · path back to known-good</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="30" y="50" width="110" height="70" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2" />
    <text x="85" y="82" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">app:v41</text>
    <text x="85" y="104" text-anchor="middle" fill="#93a6bd" style="font-size:11px">known-good</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="175" y="50" width="110" height="70" rx="12" fill="rgba(248,113,113,0.12)" stroke="#f87171" stroke-width="2" />
    <text x="230" y="82" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">app:v42</text>
    <text x="230" y="104" text-anchor="middle" fill="#93a6bd" style="font-size:11px">failing</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="320" y="50" width="110" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
    <text x="375" y="82" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Registry</text>
    <text x="375" y="104" text-anchor="middle" fill="#93a6bd" style="font-size:11px">v41 · v42 kept</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <ScArrow :x1="230" :y1="135" :x2="230" :y2="165" color="#f4c14a" :width="2.2" />
    <rect x="90" y="175" width="280" height="55" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="230" y="209" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Rollback → redeploy v41</text>
  </g>
  <g class="sc-in" style="--d:.44s">
    <rect x="70" y="250" width="320" height="36" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="230" y="274" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Same pipeline · prior version</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی صد و چهل‌وششم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع امروز ⁨Rollbacks⁩ و ⁨Immutable Infrastructure⁩ است: چطور انتشار را طوری طراحی کنیم که وقتی پروداکشن می‌شکند، وضعیت سالم قبلی واقعاً قابل بازسازی و قابل استقرار باشد.

سؤال مرکزی: آیا می‌توانید وضعیت شناخته‌شده‌ی خوب را دوباره بسازید و با همان پایپ‌لاین عادی برگردانید؟ روی اسلاید ⁨app:v41⁩ سالم، ⁨app:v42⁩ خراب، و رجیستری‌ای که هر دو را نگه داشته می‌بینید. در حدود دوازده تا پانزده دقیقه‌ی آینده تفاوت تغییرپذیر و تغییرناپذیر، چرخه‌ی عمر ایمیج، سرور بدون‌وضعیت، گزینه‌های ⁨rollback⁩، محدودیت داده و اسکیما، پیکربندی به‌عنوان تغییر پروداکشن، و برگشت خودکار را مرور می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">The Starting Point</div>

# The Long-Lived Server Problem

<div class="sc-lead">Ten servers · years of manual edits · no two may be identical.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <text x="460" y="22" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Fleet of 10 · incremental, undocumented change</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="40" y="45" width="72" height="72" rx="10" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" />
    <text x="76" y="78" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">pkg A</text>
    <text x="76" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:10px">cfg v3</text>
    <rect x="128" y="45" width="72" height="72" rx="10" fill="rgba(251,146,60,0.14)" stroke="#fb923c" />
    <text x="164" y="78" text-anchor="middle" fill="#fdba74" style="font-size:12px" font-weight="800">pkg A+</text>
    <text x="164" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:10px">hotfix</text>
    <rect x="216" y="45" width="72" height="72" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="252" y="78" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">pkg B</text>
    <text x="252" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:10px">cfg v2</text>
    <rect x="304" y="45" width="72" height="72" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="340" y="78" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">pkg A</text>
    <text x="340" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:10px">extra lib</text>
    <rect x="392" y="45" width="72" height="72" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="428" y="78" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">pkg C</text>
    <text x="428" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:10px">patched</text>
    <rect x="480" y="45" width="72" height="72" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="516" y="78" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">pkg A</text>
    <text x="516" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:10px">manual</text>
    <rect x="568" y="45" width="72" height="72" rx="10" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="604" y="78" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="800">pkg B+</text>
    <text x="604" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:10px">old OS</text>
    <rect x="656" y="45" width="72" height="72" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="692" y="78" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">pkg A</text>
    <text x="692" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:10px">cfg v4</text>
    <rect x="744" y="45" width="72" height="72" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="780" y="78" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">pkg D</text>
    <text x="780" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:10px">cron fix</text>
    <rect x="832" y="45" width="72" height="72" rx="10" fill="rgba(248,113,113,0.1)" stroke="#f87171" />
    <text x="868" y="78" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">???</text>
    <text x="868" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:10px">unknown</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="120" y="150" width="680" height="95" rx="14" fill="rgba(248,113,113,0.1)" stroke="#f87171" />
    <text x="460" y="190" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">“Last week’s server state” may be unknown when you need to roll back</text>
    <text x="460" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Undocumented packages · config edits · one-off fixes — hard to reproduce</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

فرض کنید ده سرور دارید که سال‌ها زنده مانده‌اند. هر کدام مجموعه‌ای از نصب بسته‌ها، ویرایش پیکربندی، و رفع‌مشکل‌های دستی دارد—و خیلی از این تغییرها مستند نشده‌اند. روی اسلاید می‌بینید هیچ دو سروری دقیقاً یکسان نیست: یکی ⁨hotfix⁩، یکی کتابخانه‌ی اضافه، یکی نسخه‌ی قدیمی سیستم‌عامل، یکی وضعیت نامعلوم.

حالا اگر انتشار جدید خراب شود و بخواهید به «وضعیت هفته‌ی قبل» برگردید، آن وضعیت کجاست و روی کدام سرور؟ وقتی تاریخچه‌ی تغییر دستی و پراکنده باشد، بازتولید عملاً حدس‌زدن است—نه بازیابی مهندسی. این همان مشکلی است که زیرساخت تغییرپذیر می‌سازد.

</div>
-->

---
layout: default
class: sc
section: Mutable
---

<div class="sc-kicker">Mutable Infrastructure</div>

# Mutable Infrastructure Creates Drift

<div class="sc-lead">Shared start → snowflake servers · fix-by-SSH is the practical test.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="160" height="90" rx="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2" />
    <text x="120" y="80" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Same baseline</text>
    <text x="120" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Day 0</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="220" :y1="85" :x2="290" :y2="85" color="#f4c14a" :width="2.2" flow />
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="300" y="25" width="150" height="55" rx="12" fill="rgba(251,146,60,0.14)" stroke="#fb923c" />
    <text x="375" y="58" text-anchor="middle" fill="#fdba74" style="font-size:13px" font-weight="800">Snowflake A</text>
    <rect x="300" y="95" width="150" height="55" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="375" y="128" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Snowflake B</text>
    <rect x="300" y="165" width="150" height="55" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="375" y="198" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Snowflake C</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="500" y="40" width="380" height="180" rx="16" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="690" y="85" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="800">Configuration drift</text>
    <text x="690" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Live servers diverge over time</text>
    <text x="690" y="155" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Diagnostic: SSH in and edit to “fix” prod?</text>
    <text x="690" y="185" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">→ Your infrastructure is mutable</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Mutable infrastructure⁩ یعنی سرورهای مستقر را درجا تغییر می‌دهید: بسته نصب می‌کنید، کانفیگ را ویرایش می‌کنید، سرویس را دستی ری‌استارت می‌کنید. نتیجه معمولاً ⁨configuration drift⁩ است—ناوگان از یک نقطه‌ی شروع مشترک جدا می‌شود و به ⁨snowflake servers⁩ می‌رسد.

آزمون عملی ساده: اگر «درست کردن پروداکشن» یعنی وارد سرور شوید و چیزی را ادیت کنید، زیرساخت شما تغییرپذیر است. ممکن است امروز آتش خاموش شود، ولی وضعیت واقعی ناوگان مبهم‌تر و ⁨rollback⁩ سخت‌تر می‌شود.

</div>
-->

---
layout: default
class: sc
section: Immutable
---

<div class="sc-kicker">Immutable Infrastructure</div>

# Immutable Infrastructure: Replace, Don't Patch

<div class="sc-lead">Leave deployed servers unchanged · build a new image · replace instances.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="50" width="240" height="160" rx="16" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
    <text x="160" y="95" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800">Running v41</text>
    <text x="160" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:13px">No live edits</text>
    <text x="160" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:13px">No package installs</text>
    <text x="160" y="190" text-anchor="middle" fill="#7dd3fc" style="font-size:12px" font-weight="700">Servers stay as launched</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="310" :y1="130" :x2="380" :y2="130" color="#f4c14a" :width="2.2" flow label="new image" :ly="-18" labelColor="#fde68a" labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="400" y="50" width="240" height="160" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="520" y="95" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Build app:v42</text>
    <text x="520" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:13px">OS · runtime · deps</text>
    <text x="520" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Application code</text>
    <text x="520" y="190" text-anchor="middle" fill="#f4c14a" style="font-size:12px" font-weight="700">Unique version artifact</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="670" :y1="130" :x2="740" :y2="130" color="#34d399" :width="2.2" flow />
    <rect x="750" y="70" width="140" height="120" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
    <text x="820" y="125" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Replace</text>
    <text x="820" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">new instances</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

ایده‌ی ⁨immutable infrastructure⁩ ساده و قدرتمند است: سرورهای مستقر را تغییر ندهید. اگر به‌روزرسانی لازم است، ایمیج جدیدی بسازید که سیستم‌عامل، ⁨runtime⁩، وابستگی‌ها و کد را با هم دارد، نسخه‌ای یکتا بدهید، و نمونه‌های قدیمی را با جدید جایگزین کنید.

به‌جای پرسیدن «روی این ماشین الان چه پچی خورده؟»، می‌پرسید «کدام ⁨artifact⁩ در حال اجراست؟» وضعیت ناوگان به هویت ایمیج گره می‌خورد، نه به حافظه‌ی آدم‌هایی که ⁨SSH⁩ زده‌اند. همین جابه‌جایی واحد استدلال، بازتولید و ⁨rollback⁩ را ممکن‌تر می‌کند.

</div>
-->

---
layout: default
class: sc
section: Compare
---

<div class="sc-kicker">Side by Side</div>

# Mutable vs. Immutable

<div class="sc-lead">Replace changes the update story — local state must live elsewhere.</div>

<table class="sc-table mt-2" style="font-size:0.92rem">
  <thead>
    <tr>
      <th style="width:18%"></th>
      <th style="width:41%; color:#fecaca">Mutable</th>
      <th class="out" style="width:41%">Immutable</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.05s">
      <td>Update</td>
      <td style="color:#fecaca">Patch / edit live servers</td>
      <td class="out">Build new image · replace</td>
    </tr>
    <tr class="sc-in" style="--d:.1s">
      <td>Drift</td>
      <td style="color:#fecaca">Common over time</td>
      <td class="out">Instances match the image</td>
    </tr>
    <tr class="sc-in" style="--d:.15s">
      <td>Debugging</td>
      <td style="color:#fecaca">SSH / ad-hoc fixes</td>
      <td class="out">Logs · metrics · traces</td>
    </tr>
    <tr class="sc-in" style="--d:.2s">
      <td>Rollback</td>
      <td style="color:#fecaca">Hard to reproduce prior state</td>
      <td class="out">Redeploy a prior image</td>
    </tr>
    <tr class="sc-in" style="--d:.25s">
      <td>State</td>
      <td style="color:#fecaca">Often on the box</td>
      <td class="out">Must be external — local dies</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

جدول را ردیف‌به‌ردیف مرور کنیم. در به‌روزرسانی، تغییرپذیر سرور زنده را پچ می‌کند؛ تغییرناپذیر ایمیج جدید می‌سازد و جایگزین می‌کند. ⁨Drift⁩ در مدل اول رایج است؛ در مدل دوم نمونه‌ها باید با ایمیج یکی باشند.

اشکال‌زدایی از ⁨SSH⁩ و رفع موقت، به لاگ و متریک و ⁨trace⁩ منتقل می‌شود. ⁨Rollback⁩ با استقرار نسخه‌ی قبلی ایمیج ممکن می‌شود. نکته‌ی حیاتی: وقتی سرور را جایگزین می‌کنید، وضعیت محلی از بین می‌رود—پس داده مهم باید بیرون از جعبه زندگی کند.

</div>
-->

---
layout: default
class: sc
section: Lifecycle
---

<div class="sc-kicker">Release Lifecycle</div>

# The Immutable Release Lifecycle

<div class="sc-lead">CI builds a versioned image · launch · health-check · shift traffic · retire old.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="10" y="40" width="140" height="90" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="80" y="78" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">1 · CI build</text>
    <text x="80" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:11px">OS · runtime · app</text>
  </g>
  <g class="sc-in" style="--d:.08s">
    <ScArrow :x1="160" :y1="85" :x2="195" :y2="85" color="#3a4d68" :width="2" />
    <rect x="200" y="40" width="140" height="90" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="270" y="78" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">2 · Version</text>
    <text x="270" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:11px" font-family="var(--slidev-font-mono)">app:v42</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="350" :y1="85" :x2="385" :y2="85" color="#3a4d68" :width="2" />
    <rect x="390" y="40" width="140" height="90" rx="12" fill="rgba(251,146,60,0.14)" stroke="#fb923c" />
    <text x="460" y="78" text-anchor="middle" fill="#fdba74" style="font-size:13px" font-weight="800">3 · Registry</text>
    <text x="460" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Store artifact</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="540" :y1="85" :x2="575" :y2="85" color="#3a4d68" :width="2" />
    <rect x="580" y="40" width="140" height="90" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="650" y="78" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">4 · Launch</text>
    <text x="650" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:11px">New instances</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="730" :y1="85" :x2="765" :y2="85" color="#3a4d68" :width="2" />
    <rect x="770" y="40" width="140" height="90" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="840" y="78" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">5 · Health</text>
    <text x="840" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Then traffic</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="160" y="170" width="600" height="75" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="460" y="205" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">6 · Shift traffic · retire v41</text>
    <text x="460" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Version tied to the source commit · predictable pipeline</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

چرخه‌ی عمر انتشار تغییرناپذیر معمولاً این مسیر را طی می‌کند: ⁨CI⁩ ایمیجی با راه‌اندازی سیستم‌عامل، ⁨runtime⁩، وابستگی‌ها و کد می‌سازد؛ نسخه‌ای یکتا مثل ⁨app:v42⁩ که به ⁨commit⁩ منبع گره خورده اختصاص می‌دهد؛ ایمیج را در رجیستری ذخیره می‌کند؛ نمونه‌های جدید را بالا می‌آورد؛ سلامت را چک می‌کند؛ ترافیک را جابه‌جا می‌کند؛ و ⁨v41⁩ را بازنشسته می‌کند.

نکته‌ی مهم: مسیر قابل پیش‌بینی است. همان پایپ‌لاینی که جلو می‌برد باید بتواند عقب هم برگرداند. اگر نسخه‌گذاری مبهم باشد یا چک سلامت حذف شود، جایگزینی فقط یک انتشار پرریسک جدید است.

</div>
-->

---
layout: default
class: sc
section: Config
---

<div class="sc-kicker">Build Once</div>

# Build Once, Deploy Many

<div class="sc-lead">One identical image · env-specific config injected at startup.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="50" width="220" height="170" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="150" y="100" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">app:v42</text>
    <text x="150" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Same bytes</text>
    <text x="150" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:12px">No DB addresses</text>
    <text x="150" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:12px">No credentials</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="280" :y1="135" :x2="350" :y2="90" color="#5eead4" :width="2.2" />
    <ScArrow :x1="280" :y1="135" :x2="350" :y2="180" color="#5eead4" :width="2.2" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="360" y="40" width="240" height="95" rx="14" fill="rgba(251,146,60,0.12)" stroke="#fb923c" />
    <text x="480" y="75" text-anchor="middle" fill="#fdba74" style="font-size:14px" font-weight="800">Staging</text>
    <text x="480" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Env vars · config service</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="360" y="155" width="240" height="95" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="480" y="190" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Production</text>
    <text x="480" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Different config · same image</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="640" y="70" width="250" height="140" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="765" y="120" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Inject at startup</text>
    <text x="765" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Credentials · DB URLs</text>
    <text x="765" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Feature settings</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

قانون ⁨build once, deploy many⁩ این است: یک ایمیج یکسان بسازید و همان بایت‌ها را به استیجینگ و پروداکشن ارتقا دهید. آدرس پایگاه‌داده، اعتبارنامه‌ها، تنظیمات ویژگی و هر چیز محیط‌ویژه را داخل ایمیج نپزید—در زمان راه‌اندازی از متغیر محیطی یا سرویس پیکربندی تزریق کنید.

اگر برای هر محیط دوباره بیلد کنید، دیگر مطمئن نیستید چیزی که تست شد همان چیزی است که به پروداکشن می‌رود. جدا کردن پیکربندی از ایمیج هم بازتولید را بهتر می‌کند، هم اجازه‌ی استفاده از یک ⁨artifact⁩ در چند محیط را می‌دهد.

</div>
-->

---
layout: default
class: sc
section: Benefits
---

<div class="sc-kicker">Why It Helps</div>

# Why Immutable Images Help

<div class="sc-lead">Identical replacements · reproducible tags · patch-by-rebuild — not a security guarantee alone.</div>

<div class="sc-grid-3 mt-3" style="gap:0.8rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#bae6fd">Identical capacity</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Any instance of <span class="sc-mono">app:v41</span> matches another — replace without snowflake hunt</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Reproducible tag</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Version identity answers “what ran?” — easier diagnosis and recovery</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Patch &amp; replace</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Rebuild with fixes · replace instances · avoid routine live login</div>
  </div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.28s; padding:0.85rem 1.1rem; border-color:rgba(244,193,74,0.35)">
  <div class="sc-card-sub" style="font-size:0.92rem; color:#fde68a">Security improves when direct server mutation shrinks — it does not eliminate all production risk by itself.</div>
</div>

<!--
<div dir="rtl" lang="fa">

سه فایده‌ی اصلی را روی اسلاید می‌بینید. اول: ظرفیت جایگزین یکسان—هر نمونه‌ی ⁨app:v41⁩ باید مثل دیگری باشد؛ دیگر لازم نیست دنبال یک ⁨snowflake⁩ خاص بگردید. دوم: تگ قابل بازتولید که به سؤال «چه چیزی اجرا می‌شد؟» جواب می‌دهد.

سوم: گردش کار ⁨patch-and-replace⁩. به‌جای ورود به تک‌تک ماشین‌ها، ایمیج را با اصلاحات دوباره می‌سازید و جایگزین می‌کنید. ولی دقت کنید: زیرساخت تغییرناپذیر به‌تنهایی امنیت را تضمین نمی‌کند—فقط سطح حمله و ابهام عملیاتی را کم می‌کند.

</div>
-->

---
layout: default
class: sc
section: Stateless
---

<div class="sc-kicker">Hard Requirement</div>

# Servers Must Be Stateless

<div class="sc-lead">Replacement must not destroy needed state — keep it outside the box.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="340" y="20" width="240" height="70" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
    <text x="460" y="50" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">App servers</text>
    <text x="460" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Replaceable · no precious local state</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="380" :y1="100" :x2="160" :y2="145" color="#fb923c" :width="2" />
    <ScArrow :x1="420" :y1="100" :x2="360" :y2="145" color="#fb7185" :width="2" />
    <ScArrow :x1="500" :y1="100" :x2="560" :y2="145" color="#5eead4" :width="2" />
    <ScArrow :x1="540" :y1="100" :x2="760" :y2="145" color="#f4c14a" :width="2" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="40" y="155" width="200" height="95" rx="12" fill="rgba(251,146,60,0.12)" stroke="#fb923c" />
    <text x="140" y="195" text-anchor="middle" fill="#fdba74" style="font-size:13px" font-weight="800">Object storage</text>
    <text x="140" y="225" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Uploads · files</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="260" y="155" width="200" height="95" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="360" y="195" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Cache / shared DB</text>
    <text x="360" y="225" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Sessions</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="480" y="155" width="200" height="95" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="580" y="195" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Centralized logs</text>
    <text x="580" y="225" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Logs · traces</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="700" y="155" width="200" height="95" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="800" y="195" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Replicated DB</text>
    <text x="800" y="225" text-anchor="middle" fill="#93a6bd" style="font-size:12px">App data · backups</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

پیش‌نیاز سخت مدل تغییرناپذیر این است که سرورهای اپ بدون‌وضعیت باشند. وقتی نمونه را جایگزین می‌کنید، دیسک محلی و حافظه‌ی همان جعبه از بین می‌رود. پس فایل‌های آپلود به ⁨object storage⁩، نشست‌ها به ⁨cache⁩ یا پایگاه مشترک، لاگ‌ها به سیستم متمرکز، و داده‌ی اصلی به پایگاه بکاپ‌دار و ⁨replicate⁩شده بروند.

اگر هر کدام فقط روی سرور اپ بنشینند، «جایگزینی امن» در عمل یعنی از دست دادن داده یا تجربه‌ی کاربر. ⁨Immutable⁩ وضعیت را حذف نمی‌کند—محل درست زندگی‌اش را جابه‌جا می‌کند.

</div>
-->

---
layout: default
class: sc
section: Costs
---

<div class="sc-kicker">Trade-offs</div>

# Immutable Infrastructure Has Costs

<div class="sc-lead">Every change needs a build · observability replaces SSH · retention is a policy.</div>

<div class="sc-grid-3 mt-3" style="gap:0.75rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fdba74">Build time</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Urgent fixes wait on the pipeline · layers can shrink rebuild work</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:1rem; color:#bae6fd">Debug without login</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Depend on logs, metrics, and traces — not ad-hoc shell sessions</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fde68a">Image retention</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Keep enough for rollback · pay storage · prune deliberately</div>
  </div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.28s; padding:0.85rem 1.1rem">
  <div class="sc-card-sub" style="font-size:0.92rem">Common starting point only: retain about <b style="color:#fde68a">10–30</b> recent production images — not a universal rule.</div>
</div>

<!--
<div dir="rtl" lang="fa">

تغییرناپذیری رایگان نیست. هر تغییر—حتی یک‌خطی—معمولاً نیاز به بیلد دارد؛ اگر پایپ‌لاین کند باشد، رفع فوری هم دیر می‌شود. لایه‌های ایمیج می‌توانند کار بازسازی را کم کنند، ولی طراحی لایه‌ها خودش انضباط می‌خواهد.

اشکال‌زدایی بدون ورود روتین یعنی ⁨observability⁩ واقعی: لاگ، متریک، ⁨trace⁩. نگهداری ایمیج‌ها هم معامله است: گزینه‌ی ⁨rollback⁩ بیشتر در برابر هزینه‌ی ذخیره‌سازی. نگه‌داشتن حدود ده تا سی ایمیج اخیر پروداکشن فقط یک نقطه‌ی شروع رایج است—نه قانون جهان‌شمول.

</div>
-->

---
layout: default
class: sc
section: Rollback
---

<div class="sc-kicker">Rollback Options</div>

# Rollback Options: Change the Least

<div class="sc-lead">Fastest undo usually changes the least — pick the lever that matches what broke.</div>

<table class="sc-table mt-2" style="font-size:0.88rem">
  <thead>
    <tr>
      <th style="width:42%">Action</th>
      <th style="width:28%">Typical speed</th>
      <th style="width:30%">What changes</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.05s">
      <td>Disable a feature flag</td>
      <td class="up">Seconds</td>
      <td>Feature exposure</td>
    </tr>
    <tr class="sc-in" style="--d:.1s">
      <td>Traffic switch (blue-green / away from canary)</td>
      <td class="up">Seconds</td>
      <td>Routing only</td>
    </tr>
    <tr class="sc-in" style="--d:.15s">
      <td>Revert a configuration change</td>
      <td style="color:#fde68a">Seconds to minutes</td>
      <td>Config / settings</td>
    </tr>
    <tr class="sc-in" style="--d:.2s">
      <td>Redeploy a previous immutable image</td>
      <td style="color:#fdba74">≈ normal deploy time</td>
      <td>Running artifact</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

همه‌ی ⁨rollback⁩ها یک سرعت ندارند. خاموش کردن یک ⁨feature flag⁩ معمولاً در حد ثانیه است. برگرداندن ترافیک به محیط آبی قبلی در ⁨blue-green⁩، یا دور کردن ترافیک از ⁨canary⁩، هم اغلب ثانیه‌ای است—چون فقط مسیریابی عوض می‌شود.

برگرداندن تغییر پیکربندی ممکن است از چند ثانیه تا چند دقیقه طول بکشد. استقرار دوباره‌ی ایمیج قبلی تقریباً به اندازه‌ی یک دیپلوی عادی زمان می‌برد. قانون سرانگشتی: سریع‌ترین ⁨rollback⁩ معمولاً کمترین چیز را تغییر می‌دهد. اهرم را با چیزی که واقعاً خراب شد جور کنید.

</div>
-->

---
layout: default
class: sc
section: Pipeline
---

<div class="sc-kicker">Same Path Back</div>

# Rollback Through the Normal Pipeline

<div class="sc-lead">Target a prior version with the ordinary deploy process — not undocumented rescue steps.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="60" width="520" height="70" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
    <text x="300" y="102" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Normal deploy pipeline</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="300" :y1="145" :x2="300" :y2="175" color="#f4c14a" :width="2.2" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="40" y="185" width="240" height="60" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="160" y="222" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Forward · deploy v42</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="320" y="185" width="240" height="60" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="440" y="222" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Rollback · deploy v41</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="600" y="60" width="290" height="185" rx="16" fill="rgba(248,113,113,0.1)" stroke="#f87171" />
    <text x="745" y="120" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Avoid</text>
    <text x="745" y="160" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">One-off SSH rescue</text>
    <text x="745" y="195" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Undocumented scripts</text>
    <text x="745" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Unrehearsable recovery</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Rollback⁩ باید قابل تمرین، قابل ممیزی، و از همان مسیر دیپلوی عادی باشد—فقط هدف نسخه، نسخه‌ی قبلی است. یعنی همان پایپ‌لاینی که ⁨v42⁩ را جلو برد، ⁨v41⁩ را برمی‌گرداند؛ نه یک مسیر نجات دستی که فقط در حادثه اختراع می‌شود.

مسیرهای یک‌بارمصرف—ورود اضطراری با ⁨SSH⁩ یا اسکریپت بدون مستند—دقیقاً همان ابهامی را برمی‌گردانند که زیرساخت تغییرناپذیر می‌خواست حذف کند. اگر بازیابی را تمرین نکرده‌اید، زیر فشار دیرتر و پرخطاتر اجرا می‌شود.

</div>
-->

---
layout: default
class: sc
section: Versions
---

<div class="sc-kicker">Reproducible Recovery</div>

# Versioned Images Make Recovery Reproducible

<div class="sc-lead">Redeploying an immutable prior image restores that exact code and dependency set.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="300" height="150" rx="16" fill="rgba(251,146,60,0.12)" stroke="#fb923c" stroke-width="2" />
    <text x="190" y="85" text-anchor="middle" fill="#fdba74" style="font-size:15px" font-weight="800">Registry</text>
    <text x="190" y="120" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-family="var(--slidev-font-mono)">app:v41</text>
    <text x="190" y="150" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-family="var(--slidev-font-mono)">app:v42</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="360" :y1="115" :x2="430" :y2="115" color="#f4c14a" :width="2.2" flow />
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="450" y="40" width="430" height="150" rx="16" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="2" />
    <text x="665" y="80" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Kubernetes example</text>
    <text x="665" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Deployment revision history</text>
    <text x="665" y="150" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-family="var(--slidev-font-mono)" font-weight="700">kubectl rollout undo</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="120" y="215" width="680" height="45" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="460" y="244" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Exact prior artifact — still subject to DB/config/external state</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

وقتی رجیستری ⁨app:v41⁩ و ⁨app:v42⁩ را نگه می‌دارد، برگرداندن نسخه‌ی قبلی یعنی استقرار دوباره‌ی همان بایت‌های شناخته‌شده: همان کد، همان وابستگی‌ها، همان لایه‌های ایمیج. در ⁨Kubernetes⁩، تاریخچه‌ی ⁨revision⁩ در ⁨Deployment⁩ و دستوری مثل ⁨kubectl rollout undo⁩ نمونه‌ای از همین ایده است.

البته این فقط ⁨artifact⁩ اپ را دقیق برمی‌گرداند. وضعیت پایگاه‌داده، پیکربندی بیرونی، و اثرهای جانبی خارجی ممکن است از زمان استقرار ⁨v42⁩ عوض شده باشند. پس بازتولیدپذیر بودن ایمیج به‌معنای برگشت جادویی کل دنیا نیست.

</div>
-->

---
layout: default
class: sc
section: Tags
---

<div class="sc-kicker">Image Identity</div>

# Never Roll Back to `latest`

<div class="sc-lead">Mutable tags move · fixed tags and digests name exact bytes.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="35" width="400" height="200" rx="16" fill="rgba(248,113,113,0.1)" stroke="#f87171" stroke-width="2" />
    <text x="240" y="75" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Mutable pointer</text>
    <text x="240" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-family="var(--slidev-font-mono)">app:latest</text>
    <text x="240" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Yesterday → good image</text>
    <text x="240" y="185" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Today → broken image</text>
    <text x="240" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Same tag · different bytes</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="480" y="35" width="400" height="200" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="2" />
    <text x="680" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Fixed identity</text>
    <text x="680" y="120" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-family="var(--slidev-font-mono)">app:v41</text>
    <text x="680" y="160" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-family="var(--slidev-font-mono)">app@sha256:…</text>
    <text x="680" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Pin the intended artifact</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تگ ⁨latest⁩ یک اشاره‌گر تغییرپذیر است: دیروز ممکن است به ایمیج سالم اشاره کند و امروز بی‌سروصدا به ایمیج خراب. اگر بگویید «برگرد به ⁨latest⁩»، معلوم نیست کدام بایت‌ها را می‌خواهید—چون نام ثابت مانده و محتوا عوض شده.

برای ⁨rollback⁩ قابل بازتولید از تگ نسخه‌ی ثابت مثل ⁨app:v41⁩ استفاده کنید، یا از ⁨digest⁩ محتوا-محور مثل ⁨app@sha256:...⁩ که دقیقاً همان لایه‌ها را نام می‌برد. بدون هویت ثابت، بازیابی مبهم می‌ماند.

</div>
-->

---
layout: default
class: sc
section: Limits
---

<div class="sc-kicker">Hard Limits</div>

# What Code Rollback Cannot Undo

<div class="sc-lead">Stopping new code does not reverse effects already committed.</div>

<div class="sc-grid-3 mt-3" style="gap:0.75rem">
  <div class="sc-card bad sc-in" style="--d:.06s; padding:0.95rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fecaca">Bad data written</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Incorrect rows stay in the database until repaired</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.12s; padding:0.95rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fecaca">External side effects</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Duplicate emails, charges, webhooks already sent</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.18s; padding:0.95rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fecaca">Destructive schema</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Dropped columns or lost data are not restored by an image</div>
  </div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.28s; padding:0.85rem 1.1rem">
  <div class="sc-card-sub" style="font-size:0.9rem">Code rollback ≠ data repair ≠ external compensation — plan for all three separately.</div>
</div>

<!--
<div dir="rtl" lang="fa">

برگرداندن کد سه چیز را خودکار خنثی نمی‌کند. اول: داده‌ی نادرستی که قبلاً نوشته شده در پایگاه‌داده می‌ماند تا جداگانه تعمیر شود. دوم: اثرهای بیرونی مثل ایمیل تکراری، شارژ، یا ⁨webhook⁩ که فرستاده شده‌اند.

سوم: تغییرات مخرب اسکیما—حذف ستون یا از دست رفتن داده—با استقرار ایمیج قبلی زنده نمی‌شوند. پس ⁨rollback⁩ کد را با تعمیر داده و جبران اثر بیرونی قاطی نکنید؛ هر کدام مسیر خودش را می‌خواهد.

</div>
-->

---
layout: default
class: sc
section: Schema
---

<div class="sc-kicker">Database Compatibility</div>

# Database Compatibility Preserves Rollback Options

<div class="sc-lead">Expand first · keep old and new apps working · delay destructive cleanup.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="260" height="120" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="170" y="85" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">App v41</text>
    <text x="170" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Reads old + expanded</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="330" y="40" width="260" height="120" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="460" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">App v42</text>
    <text x="460" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Uses expanded schema</text>
  </g>
  <g class="sc-in" style="--d:.15s">
    <rect x="620" y="40" width="260" height="120" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="750" y="85" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Shared DB</text>
    <text x="750" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Expanded · dual-safe</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="120" y="190" width="680" height="60" rx="14" fill="rgba(248,113,113,0.1)" stroke="#f87171" />
    <text x="460" y="227" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="700">Drop / destructive cleanup only after old code is no longer needed</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

الگوی کوتاه ⁨expand-contract⁩ این است: اول اسکیما را طوری گسترش دهید که هم نسخه‌ی قدیمی و هم جدید بتوانند با آن کار کنند؛ کد را جابه‌جا کنید؛ و پاک‌سازی مخرب—مثل حذف ستون—را عقب بیندازید تا وقتی کد قدیمی دیگر لازم نیست.

اگر ستونی را زود حذف کنید یا اسکیمایی بسازید که فقط ⁨v42⁩ می‌فهمد، ⁨rollback⁩ اپ به ⁨v41⁩ ممکن است فوراً بشکند—حتی اگر ایمیج ⁨v41⁩ سالم در رجیستری باشد. سازگاری پایگاه‌داده گزینه‌ی برگشت کد را زنده نگه می‌دارد.

</div>
-->

---
layout: default
class: sc
section: ConfigChange
---

<div class="sc-kicker">Configuration Risk</div>

# Configuration Is a Production Change

<div class="sc-lead">Wrong timeout, routing rule, or feature setting can outage a healthy binary.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="45" width="180" height="80" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="130" y="80" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Config edit</text>
    <text x="130" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:11px">timeout · route · flag</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="240" :y1="85" :x2="290" :y2="85" color="#3a4d68" :width="2" />
    <rect x="300" y="45" width="160" height="80" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="380" y="92" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Review</text>
  </g>
  <g class="sc-in" style="--d:.15s">
    <ScArrow :x1="480" :y1="85" :x2="530" :y2="85" color="#3a4d68" :width="2" />
    <rect x="540" y="45" width="160" height="80" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="620" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Staged</text>
    <text x="620" y="105" text-anchor="middle" fill="#93a6bd" style="font-size:11px">gradual apply</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="720" :y1="85" :x2="770" :y2="85" color="#3a4d68" :width="2" />
    <rect x="780" y="45" width="110" height="80" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="835" y="92" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Revert</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="100" y="160" width="720" height="85" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="195" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Google’s SRE book estimates ~70% of outages from live-system changes</text>
    <text x="460" y="225" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Many involve configuration — attributed estimate, not a universal constant</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

پیکربندی یک تغییر پروداکشن است—حتی اگر یک خط کد اپ عوض نشده باشد. یک ⁨timeout⁩ اشتباه، یک قانون مسیریابی غلط، یا یک تنظیم ویژگی نادرست می‌تواند باینری سالم را از پا بیندازد.

کتاب ⁨SRE⁩ گوگل تخمین می‌زند حدود هفتاد درصد قطعی‌ها از تغییر روی سیستم‌های زنده می‌آیند و بسیاری‌شان به پیکربندی مربوط‌اند. این را به‌عنوان تخمین منتسب به آن منبع ببینید—نه آمار جهان‌شمولِ مستقل‌تأیید‌شده. پیام عملی: پیکربندی لایق بازبینی، اعمال تدریجی، و مسیر برگشت روشن است.

</div>
-->

---
layout: default
class: sc
section: AsCode
---

<div class="sc-kicker">As Code</div>

# Infrastructure and Configuration as Code

<div class="sc-lead">Version control · review · gradual apply · clear revert — Terraform and CloudFormation as examples.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="55" width="180" height="100" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="120" y="100" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Git history</text>
    <text x="120" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:12px">IaC · config defs</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="230" :y1="105" :x2="280" :y2="105" color="#f4c14a" :width="2.2" flow />
    <rect x="290" y="55" width="160" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="370" y="115" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Review</text>
  </g>
  <g class="sc-in" style="--d:.15s">
    <ScArrow :x1="470" :y1="105" :x2="520" :y2="105" color="#3a4d68" :width="2" />
    <rect x="530" y="55" width="160" height="100" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="610" y="100" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Apply</text>
    <text x="610" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:12px">gradual</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="710" :y1="105" :x2="760" :y2="105" color="#3a4d68" :width="2" />
    <rect x="770" y="55" width="120" height="100" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="830" y="115" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Revert</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="160" y="190" width="600" height="55" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="225" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Examples: Terraform · CloudFormation — same discipline as application code</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

زیرساخت و پیکربندی را مثل کد رفتار کنید: در کنترل نسخه نگه دارید، بازبینی کنید، تدریجی اعمال کنید، و مسیر ⁨revert⁩ روشن داشته باشید. ابزارهایی مثل ⁨Terraform⁩ و ⁨CloudFormation⁩ نمونه‌اند—نه تنها گزینه‌ها—ولی اصل مهم‌تر از ابزار است: تاریخچه، تکرارپذیری، و برگشت‌پذیری.

وقتی تغییر زیرساخت فقط روی کنسول ابری یا دستِ یک اپراتور زندگی می‌کند، همان مشکل سرور ⁨snowflake⁩ را در لایه‌ی بالاتر تکرار کرده‌اید.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Decision</div>

# Roll Back or Roll Forward?

<div class="sc-lead">Reduce user impact first when the release is the likely cause — unless rollback is impossible.</div>

<table class="sc-table mt-2" style="font-size:0.86rem">
  <thead>
    <tr>
      <th style="width:22%"></th>
      <th class="up" style="width:39%">Favor rollback</th>
      <th style="width:39%; color:#fdba74">Consider roll-forward</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.05s">
      <td>Users</td>
      <td class="up">Already affected</td>
      <td>Impact still limited / contained</td>
    </tr>
    <tr class="sc-in" style="--d:.1s">
      <td>Cause</td>
      <td class="up">Release likely · unclear root cause</td>
      <td>Cause clear · fix is small</td>
    </tr>
    <tr class="sc-in" style="--d:.15s">
      <td>Confidence</td>
      <td class="up">Low confidence in proposed fix</td>
      <td>High confidence · fast pipeline</td>
    </tr>
    <tr class="sc-in" style="--d:.2s">
      <td>Constraint</td>
      <td class="up">Prior version still compatible</td>
      <td>Data/schema blocks rollback</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

جدول تصمیم را این‌طور بخوانید. وقتی کاربران آسیب دیده‌اند، انتشار جدید محتمل‌ترین علت است، علت هنوز مبهم است، یا به فیکس پیشنهادی اعتماد کمی دارید، معمولاً ⁨rollback⁩ را ترجیح دهید. وقتی علت روشن است، اصلاح کوچک است، پایپ‌لاین سریع است، یا ناسازگاری داده/اسکیما برگشت را غیرممکن کرده، ممکن است ⁨roll-forward⁩ منطقی‌تر باشد.

قانون سرانگشتی درس: اول ⁨rollback⁩ کنید تا اثر روی کاربر کم شود، بعد تحقیق کنید—مگر برگشت واقعاً ممکن نباشد.

</div>
-->

---
layout: default
class: sc
section: Automation
---

<div class="sc-kicker">Automation</div>

# Automated Rollbacks and Bake Time

<div class="sc-lead">Monitor error rate and latency during a bake window · revert on predefined thresholds.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="50" width="160" height="90" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="120" y="90" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Deploy v42</text>
    <text x="120" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Shift traffic</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="220" :y1="95" :x2="270" :y2="95" color="#f4c14a" :width="2.2" flow />
    <rect x="280" y="40" width="280" height="110" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="420" y="80" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Bake time</text>
    <text x="420" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Watch errors · latency</text>
    <text x="420" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Predefined thresholds</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="580" :y1="95" :x2="630" :y2="95" color="#f87171" :width="2.2" />
    <rect x="640" y="50" width="240" height="90" rx="12" fill="rgba(248,113,113,0.12)" stroke="#f87171" />
    <text x="760" y="90" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Auto rollback</text>
    <text x="760" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Traffic / version revert</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="120" y="185" width="680" height="60" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="222" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Automation limits blast radius — it does not replace investigation</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Bake time⁩ پنجره‌ی نظارتی بعد از استقرار است: نرخ خطا و تأخیر را زیر نظر می‌گیرید و اگر از آستانه‌های ازپیش‌تعریف‌شده رد شد، سیستم به‌طور خودکار ترافیک یا نسخه را برمی‌گرداند. شرط‌ها باید از قبل روشن باشند—نه اینکه در لحظه‌ی حادثه اختراع شوند.

اتوماسیون شعاع آسیب را محدود می‌کند، ولی جای مهندس را برای فهم علت نمی‌گیرد. بعد از برگشت خودکار هنوز باید بفهمید چه چیزی شکست، آیا آستانه‌ها درست بودند، و آیا اثر داده‌ای ماندگار مانده است.

</div>
-->

---
layout: default
class: sc
section: Thresholds
---

<div class="sc-kicker">Threshold Tuning</div>

# Tune Thresholds and Notify the Team

<div class="sc-lead">Too lax misses harm · too sensitive causes false rollbacks and version flapping.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="40" width="270" height="140" rx="14" fill="rgba(248,113,113,0.1)" stroke="#f87171" />
    <text x="165" y="90" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Too insensitive</text>
    <text x="165" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Misses real problems</text>
    <text x="165" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Users keep suffering</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="325" y="40" width="270" height="140" rx="14" fill="rgba(251,146,60,0.12)" stroke="#fb923c" />
    <text x="460" y="90" text-anchor="middle" fill="#fdba74" style="font-size:14px" font-weight="800">Too sensitive</text>
    <text x="460" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:12px">False rollbacks</text>
    <text x="460" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Version flapping</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="620" y="40" width="270" height="140" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="755" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Balanced + notify</text>
    <text x="755" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Meaningful thresholds</text>
    <text x="755" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Alert the on-call team</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="120" y="205" width="680" height="50" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="237" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Auto-rollback without notification hides the incident from operators</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

آستانه‌ی خیلی شُل مشکل واقعی را از دست می‌دهد و کاربران آسیب می‌بینند. آستانه‌ی خیلی حساس انتشار سالم را برمی‌گرداند و حتی ممکن است ⁨version flapping⁩ بسازد—نسخه‌ها مدام جلو و عقب بروند. تعادل یعنی سیگنال‌های معنادار و پنجره‌ی زمانی کافی.

و بعد از هر ⁨rollback⁩ خودکار، تیم باید خبردار شود. اگر سیستم بی‌صدا برگردد و کسی نداند، علت ریشه‌ای دفن می‌شود و همان باگ دوباره در انتشار بعد ظاهر می‌شود.

</div>
-->

---
layout: default
class: sc
section: Walkthrough
---

<div class="sc-kicker">Incident Walkthrough</div>

# Incident Walkthrough: v42 Fails

<div class="sc-lead">Keep v41 available · shift traffic back · then investigate — when your setup allows it.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="340" y="15" width="240" height="50" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="47" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Load balancer</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="400" :y1="75" :x2="200" :y2="110" color="#3a4d68" :width="2" />
    <ScArrow :x1="520" :y1="75" :x2="720" :y2="110" color="#f87171" :width="2.2" flow />
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="60" y="120" width="280" height="85" rx="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2" />
    <text x="200" y="155" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800">v41 healthy</text>
    <text x="200" y="182" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Still available</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="580" y="120" width="280" height="85" rx="14" fill="rgba(248,113,113,0.12)" stroke="#f87171" stroke-width="2" />
    <text x="720" y="155" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">v42 failing</text>
    <text x="720" y="182" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Errors rising</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="140" y="220" width="640" height="30" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="460" y="241" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Mitigate: shift traffic → v41 · then investigate</text>
  </g>
</svg>

<div class="sc-card sc-in mt-2" style="--d:.3s; padding:0.7rem 1rem">
  <div class="sc-card-sub" style="font-size:0.86rem">Traffic switching is not available in every deployment setup — retain a known-good version when your strategy allows it.</div>
</div>

<!--
<div dir="rtl" lang="fa">

سناریو: ⁨v42⁩ در پروداکشن خطا می‌دهد، ولی ⁨v41⁩ هنوز در دسترس است—مثلاً در یک چیدمان ⁨blue-green⁩ یا وقتی نمونه‌های قبلی عمداً نگه داشته شده‌اند. مسیر سریع کاهش آسیب: ترافیک را به ⁨v41⁩ برگردانید، کاربران را پایدار کنید، بعد علت ⁨v42⁩ را بررسی کنید.

مزیت نگه داشتن نسخه‌ی شناخته‌شده‌ی خوب دقیقاً همین است. ولی همه جا سوییچ ترافیک آنی وجود ندارد—مثلاً در بعضی ⁨rolling⁩ها برگشت خودش تدریجی است. پس این ⁨walkthrough⁩ الگوی کاهش آسیب است، نه ادعای سوییچ ثانیه‌ای در همه‌ی استراتژی‌ها.

</div>
-->

---
layout: default
class: sc
section: Checklist
---

<div class="sc-kicker">Readiness</div>

# Operational Readiness Checklist

<div class="sc-lead">A practical pre-release guide — not an exhaustive industry standard.</div>

<div class="sc-grid-2 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.04s; padding:0.65rem 0.85rem">
    <div class="sc-card-sub" style="font-size:0.88rem; color:#eaf0f8">☐ Immutable, versioned artifacts</div>
  </div>
  <div class="sc-card sc-in" style="--d:.07s; padding:0.65rem 0.85rem">
    <div class="sc-card-sub" style="font-size:0.88rem; color:#eaf0f8">☐ Externalized configuration &amp; secrets</div>
  </div>
  <div class="sc-card sc-in" style="--d:.1s; padding:0.65rem 0.85rem">
    <div class="sc-card-sub" style="font-size:0.88rem; color:#eaf0f8">☐ Stateless application servers</div>
  </div>
  <div class="sc-card sc-in" style="--d:.13s; padding:0.65rem 0.85rem">
    <div class="sc-card-sub" style="font-size:0.88rem; color:#eaf0f8">☐ Retained rollback images (policy-based)</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.65rem 0.85rem">
    <div class="sc-card-sub" style="font-size:0.88rem; color:#eaf0f8">☐ Rollback through the normal pipeline</div>
  </div>
  <div class="sc-card sc-in" style="--d:.19s; padding:0.65rem 0.85rem">
    <div class="sc-card-sub" style="font-size:0.88rem; color:#eaf0f8">☐ Schema compatibility for app rollback</div>
  </div>
  <div class="sc-card sc-in" style="--d:.22s; padding:0.65rem 0.85rem">
    <div class="sc-card-sub" style="font-size:0.88rem; color:#eaf0f8">☐ Config / IaC review and revert path</div>
  </div>
  <div class="sc-card sc-in" style="--d:.25s; padding:0.65rem 0.85rem">
    <div class="sc-card-sub" style="font-size:0.88rem; color:#eaf0f8">☐ Monitoring, bake time, and notification</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

قبل از انتشار این‌ها را سریع چک کنید: آیا ⁨artifact⁩ تغییرناپذیر و نسخه‌دار دارید؟ پیکربندی و اسرار بیرون از ایمیج‌اند؟ سرورهای اپ بدون‌وضعیت‌اند؟ ایمیج‌های کافی برای ⁨rollback⁩ طبق سیاست نگه داشته‌اید؟ برگشت از همان پایپ‌لاین عادی ممکن است؟

اسکیما با نسخه‌ی قدیمی سازگار است؟ تغییر پیکربندی و ⁨IaC⁩ بازبینی و مسیر ⁨revert⁩ دارند؟ مانیتورینگ، ⁨bake time⁩، و اطلاع‌رسانی بعد از برگشت خودکار آماده‌اند؟ این راهنمای عملی کوتاه است، نه استاندارد جامع. چند مورد خالی یعنی دکمه‌ی ⁨rollback⁩ فقط روی کاغذ است.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Takeaways</div>

# Summary: Make the Known-Good State Recoverable

<div class="sc-lead">Reliable rollback is a system property — not just a command.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="20" y="40" width="170" height="80" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="105" y="75" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Immutable image</text>
    <text x="105" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:11px">versioned · retained</text>
  </g>
  <g class="sc-in" style="--d:.08s">
    <ScArrow :x1="200" :y1="80" :x2="240" :y2="80" color="#3a4d68" :width="2" />
    <rect x="250" y="40" width="170" height="80" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="335" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Health-checked</text>
    <text x="335" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:11px">rollout</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="430" :y1="80" :x2="470" :y2="80" color="#3a4d68" :width="2" />
    <rect x="480" y="40" width="170" height="80" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="565" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Monitored</text>
    <text x="565" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:11px">bake · thresholds</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="660" :y1="80" :x2="700" :y2="80" color="#3a4d68" :width="2" />
    <rect x="710" y="40" width="190" height="80" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="805" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Path to prior</text>
    <text x="805" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:11px">same pipeline</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="80" y="150" width="760" height="80" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="460" y="185" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="800">Preserve artifacts · externalize state · version config · keep compatibility · rehearse recovery</text>
    <text x="460" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Immutable infrastructure reduces risk — it does not eliminate production failure</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی: ⁨rollback⁩ قابل اعتماد فقط یک دستور نیست؛ ویژگی کل سیستم است. ایمیج تغییرناپذیر و نسخه‌دار بسازید و نگه دارید؛ وضعیت را بیرون از سرور بگذارید؛ پیکربندی را نسخه‌بندی و بازبینی کنید؛ سازگاری اسکیما را حفظ کنید؛ و بازیابی را از همان پایپ‌لاین عادی تمرین کنید.

مسیر نهایی از ایمیج قابل بازتولید، به ⁨rollout⁩ با چک سلامت، انتشار تحت نظارت، و مسیر روشن به نسخه‌ی قبلی می‌رسد. زیرساخت تغییرناپذیر ریسک را کم می‌کند—ولی همه‌ی خطر پروداکشن را حذف نمی‌کند. وقتی وضعیت شناخته‌شده‌ی خوب واقعاً قابل بازیابی باشد، حادثه کوتاه‌تر می‌شود. ممنون که همراه بودید.

</div>
-->
