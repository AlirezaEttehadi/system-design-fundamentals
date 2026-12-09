---
theme: default
title: Deployment Strategies Overview
info: |
  Deployment Strategies: Releasing Changes Safely — System Design Fundamentals,
  Session 138. A Persian-narrated educational video covering why production
  releases are risky, the four comparison questions (downtime, blast radius,
  rollback, infrastructure), Recreate, Rolling, Blue-Green, Canary, and Shadow
  deployments, feature flags as a release control, observability and database
  expand-and-contract compatibility, and how to combine strategies into a
  release workflow. Running example: ten-server fleet moving from v1 to v2.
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
  ogTitle: Deployment Strategies — Releasing Changes Safely
  ogDescription: How traffic moves from version 1 to version 2
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 138</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Release Engineering</div>
<h1 style="font-size: 1.65rem; line-height: 1.12">Deployment Strategies<br><span style="color:#f4c14a">Releasing Changes Safely</span></h1>
<div class="mt-4 text-base muted leading-snug" style="max-width:26rem">
How traffic moves from version 1 to version 2
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 300" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <text x="230" y="28" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Ten-server fleet</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="20" y="50" width="36" height="36" rx="8" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" stroke-width="1.5" />
    <text x="38" y="73" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">v1</text>
    <rect x="64" y="50" width="36" height="36" rx="8" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" stroke-width="1.5" />
    <text x="82" y="73" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">v1</text>
    <rect x="108" y="50" width="36" height="36" rx="8" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" stroke-width="1.5" />
    <text x="126" y="73" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">v1</text>
    <rect x="152" y="50" width="36" height="36" rx="8" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" stroke-width="1.5" />
    <text x="170" y="73" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">v1</text>
    <rect x="196" y="50" width="36" height="36" rx="8" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" stroke-width="1.5" />
    <text x="214" y="73" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">v1</text>
    <rect x="240" y="50" width="36" height="36" rx="8" fill="rgba(52,211,153,0.2)" stroke="#34d399" stroke-width="1.5" />
    <text x="258" y="73" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="800">v2</text>
    <rect x="284" y="50" width="36" height="36" rx="8" fill="rgba(52,211,153,0.2)" stroke="#34d399" stroke-width="1.5" />
    <text x="302" y="73" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="800">v2</text>
    <rect x="328" y="50" width="36" height="36" rx="8" fill="rgba(52,211,153,0.2)" stroke="#34d399" stroke-width="1.5" />
    <text x="346" y="73" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="800">v2</text>
    <rect x="372" y="50" width="36" height="36" rx="8" fill="rgba(52,211,153,0.2)" stroke="#34d399" stroke-width="1.5" />
    <text x="390" y="73" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="800">v2</text>
    <rect x="416" y="50" width="36" height="36" rx="8" fill="rgba(52,211,153,0.2)" stroke="#34d399" stroke-width="1.5" />
    <text x="434" y="73" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="800">v2</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="40" y="120" width="160" height="50" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="120" y="150" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Traffic</text>
    <ScArrow :x1="210" :y1="145" :x2="280" :y2="145" color="#f4c14a" :width="2.2" flow />
    <rect x="290" y="120" width="130" height="50" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
    <text x="355" y="150" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Users</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <ScArrow :x1="230" :y1="190" :x2="230" :y2="230" color="#fb7185" :width="2" />
    <rect x="140" y="235" width="180" height="42" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" />
    <text x="230" y="261" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Rollback path</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی صد و سی‌وهشتم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع امروز ⁨Deployment Strategies⁩ است: چطور تغییر را از نسخه‌ی یک به نسخه‌ی دو روی ناوگان سرورها برسانیم، بدون اینکه ریسک را نادیده بگیریم.

روی اسلاید یک ناوگان ده‌سروره می‌بینید که بخشی هنوز ⁨v1⁩ است و بخشی به ⁨v2⁩ رسیده؛ ترافیک به کاربران می‌رود و یک مسیر ⁨rollback⁩ هم هست. ⁨Deployment⁩ فقط کپی‌کردن کد روی سرور نیست—مدیریت ریسک است: کاربر واقعی، داده، وابستگی‌ها، و اثر جانبی. در حدود دوازده تا پانزده دقیقه‌ی آینده پنج استراتژی اصلی، ⁨feature flag⁩، سازگاری پایگاه‌داده، و ترکیب آن‌ها را مرور می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Risk
---

<div class="sc-kicker">Why It Matters</div>

# Why Production Releases Are Risky

<div class="sc-lead">Staging proves a lot — production still differs in ways that matter.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="20" width="400" height="230" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="2" />
    <text x="230" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">Staging</text>
    <text x="230" y="95" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Synthetic users · limited traffic</text>
    <text x="230" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Sample / sanitized data</text>
    <text x="230" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Fewer dependencies</text>
    <text x="230" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Controlled load</text>
    <text x="230" y="215" text-anchor="middle" fill="#93a6bd" style="font-size:13px">No real money at stake</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="490" y="20" width="400" height="230" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="2" />
    <text x="690" y="55" text-anchor="middle" fill="#fecaca" style="font-size:16px" font-weight="800">Production</text>
    <text x="690" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Real users · real traffic shape</text>
    <text x="690" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Live data · side effects</text>
    <text x="690" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Load-dependent deps · caches</text>
    <text x="690" y="185" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">In-flight requests · open conns</text>
    <text x="690" y="215" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Background jobs still running</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

چرا بعد از ⁨staging⁩ هنوز انتشار در تولید خطرناک است؟ چون محیط آزمایش نمی‌تواند تولید را کامل بازتولید کند. در ⁨staging⁩ کاربر مصنوعی، ترافیک محدود، داده نمونه‌ای، وابستگی کمتر، و بار کنترل‌شده دارید. در تولید کاربر واقعی، شکل واقعی ترافیک، داده زنده با اثر جانبی، وابستگی‌هایی که فقط زیر بار خراب می‌شوند، درخواست‌های در حال پرواز، اتصالات باز، ⁨cache⁩، و جاب‌های پس‌زمینه وجود دارند.

یک باگ ممکن است فقط وقتی هزار کاربر هم‌زمان روی یک مسیر گرم فشار می‌آورند ظاهر شود. به همین خاطر استراتژی استقرار می‌پرسیم چطور ترافیک را جابه‌جا کنیم و اگر اشتباه بود چطور عقب بکشیم—نه فقط «آیا بیلد سبز است».

</div>
-->

---
layout: default
class: sc
section: Lens
---

<div class="sc-kicker">Comparison Lens</div>

# Four Questions Every Strategy Answers

<div class="sc-lead">No strategy wins every dimension — pick the trade-offs you can live with.</div>

<div class="sc-grid-2 mt-3" style="gap:0.85rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.9rem 1rem">
    <div class="sc-chip gold" style="font-size:0.72rem">1 · Downtime</div>
    <div class="sc-card-sub mt-2" style="font-size:0.95rem">Is the service unavailable while versions change?</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.9rem 1rem">
    <div class="sc-chip teal" style="font-size:0.72rem">2 · Exposure / blast radius</div>
    <div class="sc-card-sub mt-2" style="font-size:0.95rem">How many users see the new version first?</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.9rem 1rem">
    <div class="sc-chip" style="font-size:0.72rem; border-color:rgba(251,113,133,0.45); color:#fecaca; background:rgba(251,113,133,0.1)">3 · Rollback speed</div>
    <div class="sc-card-sub mt-2" style="font-size:0.95rem">How fast can you undo a bad release?</div>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:0.9rem 1rem">
    <div class="sc-chip" style="font-size:0.72rem; border-color:rgba(165,180,252,0.45); color:#c7d2fe; background:rgba(165,180,252,0.1)">4 · Extra infrastructure</div>
    <div class="sc-card-sub mt-2" style="font-size:0.95rem">Do you need near-duplicate capacity or tooling?</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

قبل از ورود به استراتژی‌ها، چهار سؤال مشترک بگذاریم روی میز. اول: آیا در حین تعویض نسخه ⁨downtime⁩ داریم؟ دوم: ⁨blast radius⁩ یا شعاع آسیب چقدر است—چند کاربر اول ⁨v2⁩ را می‌بینند؟ سوم: ⁨rollback⁩ چقدر سریع است؟ چهارم: آیا زیرساخت اضافه می‌خواهیم، مثلاً تقریباً دو برابر ظرفیت؟

هیچ استراتژی‌ای همه‌ی این ابعاد را هم‌زمان بهینه نمی‌کند. ⁨Recreate⁩ ساده است ولی قطعی دارد. ⁨Blue-Green⁩ سوییچ سریع می‌دهد ولی ظرفیت اضافه می‌خواهد. وقتی هر استراتژی را می‌بینیم، همین چهار لنز را نگه دارید.

</div>
-->

---
layout: default
class: sc
section: Overview
---

<div class="sc-kicker">The Map</div>

# The Five Deployment Strategies

<div class="sc-lead">Feature flags are a release control — not a sixth server-replacement pattern.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="10" y="30" width="168" height="150" rx="14" fill="rgba(248,113,113,0.1)" stroke="#f87171" />
    <text x="94" y="70" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Recreate</text>
    <text x="94" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Stop all → start all</text>
    <text x="94" y="140" text-anchor="middle" fill="#f87171" style="font-size:11px" font-weight="700">gap = downtime</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="192" y="30" width="168" height="150" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="276" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Rolling</text>
    <text x="276" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Batch by batch</text>
    <text x="276" y="140" text-anchor="middle" fill="#5eead4" style="font-size:11px" font-weight="700">v1 + v2 coexist</text>
  </g>
  <g class="sc-in" style="--d:.15s">
    <rect x="374" y="30" width="168" height="150" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="458" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Blue-Green</text>
    <text x="458" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Two envs · switch</text>
    <text x="458" y="140" text-anchor="middle" fill="#7dd3fc" style="font-size:11px" font-weight="700">fast cutover</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="556" y="30" width="168" height="150" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="640" y="70" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Canary</text>
    <text x="640" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Small % first</text>
    <text x="640" y="140" text-anchor="middle" fill="#f4c14a" style="font-size:11px" font-weight="700">grow with evidence</text>
  </g>
  <g class="sc-in" style="--d:.25s">
    <rect x="738" y="30" width="168" height="150" rx="14" fill="rgba(216,180,254,0.1)" stroke="#d8b4fe" />
    <text x="822" y="70" text-anchor="middle" fill="#e9d5ff" style="font-size:14px" font-weight="800">Shadow</text>
    <text x="822" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Mirror · discard</text>
    <text x="822" y="140" text-anchor="middle" fill="#d8b4fe" style="font-size:11px" font-weight="700">users stay on v1</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <text x="460" y="225" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Plus feature flags: deploy code ≠ release a feature to users</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

پنج الگوی استقرار سرور را می‌بینید: ⁨Recreate⁩ همه‌چیز را قطع و دوباره روشن می‌کند؛ ⁨Rolling⁩ دسته به دسته عوض می‌کند؛ ⁨Blue-Green⁩ دو محیط دارد و سوییچ می‌کند؛ ⁨Canary⁩ درصد کوچکی از ترافیک واقعی را می‌گیرد و بزرگ می‌شود؛ ⁨Shadow⁩ درخواست را آینه می‌کند ولی پاسخ ⁨v2⁩ را دور می‌ریزد و کاربر روی ⁨v1⁩ می‌ماند.

⁨Feature flag⁩ را به‌عنوان استراتژی ششم جایگزینی سرور حساب نکنید—کنترل انتشار ویژگی است و کنار هر کدام از این‌ها کار می‌کند. حالا از ساده‌ترین شروع می‌کنیم: ⁨Recreate⁩.

</div>
-->

---
layout: default
class: sc
section: Recreate
---

<div class="sc-kicker">Recreate</div>

# Recreate: Replace the Whole Fleet

<div class="sc-lead">Stop all ten v1 servers · outage window · start ten v2 — rollback also needs downtime.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <text x="150" y="28" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">1 · All v1</text>
    <rect x="30" y="45" width="28" height="28" rx="6" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="64" y="45" width="28" height="28" rx="6" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="98" y="45" width="28" height="28" rx="6" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="132" y="45" width="28" height="28" rx="6" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="166" y="45" width="28" height="28" rx="6" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="40" y="82" width="28" height="28" rx="6" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="74" y="82" width="28" height="28" rx="6" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="108" y="82" width="28" height="28" rx="6" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="142" y="82" width="28" height="28" rx="6" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="176" y="82" width="28" height="28" rx="6" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="230" :y1="80" :x2="300" :y2="80" color="#f87171" :width="2.2" />
    <text x="380" y="28" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">2 · Outage</text>
    <rect x="310" y="45" width="140" height="100" rx="14" fill="rgba(248,113,113,0.12)" stroke="#f87171" stroke-width="2" />
    <text x="380" y="90" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Downtime</text>
    <text x="380" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:11px">no serving capacity</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="470" :y1="80" :x2="540" :y2="80" color="#34d399" :width="2.2" />
    <text x="700" y="28" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">3 · All v2</text>
    <rect x="560" y="45" width="28" height="28" rx="6" fill="rgba(52,211,153,0.25)" stroke="#34d399" />
    <rect x="594" y="45" width="28" height="28" rx="6" fill="rgba(52,211,153,0.25)" stroke="#34d399" />
    <rect x="628" y="45" width="28" height="28" rx="6" fill="rgba(52,211,153,0.25)" stroke="#34d399" />
    <rect x="662" y="45" width="28" height="28" rx="6" fill="rgba(52,211,153,0.25)" stroke="#34d399" />
    <rect x="696" y="45" width="28" height="28" rx="6" fill="rgba(52,211,153,0.25)" stroke="#34d399" />
    <rect x="570" y="82" width="28" height="28" rx="6" fill="rgba(52,211,153,0.25)" stroke="#34d399" />
    <rect x="604" y="82" width="28" height="28" rx="6" fill="rgba(52,211,153,0.25)" stroke="#34d399" />
    <rect x="638" y="82" width="28" height="28" rx="6" fill="rgba(52,211,153,0.25)" stroke="#34d399" />
    <rect x="672" y="82" width="28" height="28" rx="6" fill="rgba(52,211,153,0.25)" stroke="#34d399" />
    <rect x="706" y="82" width="28" height="28" rx="6" fill="rgba(52,211,153,0.25)" stroke="#34d399" />
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="200" y="185" width="520" height="50" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="460" y="216" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="700">Rollback: stop v2 · restore v1 · another outage window</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در ⁨Recreate⁩ همه‌ی ده سرور ⁨v1⁩ را متوقف می‌کنید، یک پنجره‌ی قطعی می‌آید، بعد ده سرور ⁨v2⁩ را بالا می‌آورید. مزیتش سادگی و این است که دو نسخه‌ی کد هم‌زمان اجرا نمی‌شوند—پس نگرانی سازگاری هم‌زمانی کمتر است.

هزینه روشن است: همه‌ی کاربران در آن پنجره سرویس نمی‌گیرند، و اگر ⁨v2⁩ بد باشد، ⁨rollback⁩ هم دوباره قطعی می‌خواهد: ⁨v2⁩ را خاموش کنید و ⁨v1⁩ را برگردانید. اسلاید بعد می‌گوید کجا این سادگی هنوز منطقی است.

</div>
-->

---
layout: default
class: sc
section: Recreate
---

<div class="sc-kicker">Recreate · Fit</div>

# When Recreate Is Reasonable

<div class="sc-lead">Accept downtime — or refuse overlapping versions — and keep the plan honest.</div>

<div class="sc-grid-2 mt-3" style="gap:0.75rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.85rem 1rem">
    <div class="sc-chip gold" style="font-size:0.7rem">Maintenance window</div>
    <div class="sc-card-sub mt-2">Planned outage users already expect</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.85rem 1rem">
    <div class="sc-chip teal" style="font-size:0.7rem">Batch job</div>
    <div class="sc-card-sub mt-2">Work that already stops between runs</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.85rem 1rem">
    <div class="sc-chip" style="font-size:0.7rem; border-color:rgba(165,180,252,0.45); color:#c7d2fe; background:rgba(165,180,252,0.1)">Internal tool</div>
    <div class="sc-card-sub mt-2">Small audience · brief downtime OK</div>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:0.85rem 1rem">
    <div class="sc-chip" style="font-size:0.7rem; border-color:rgba(216,180,254,0.45); color:#e9d5ff; background:rgba(216,180,254,0.1)">No safe overlap</div>
    <div class="sc-card-sub mt-2">Stateful system that cannot run two versions together</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Recreate⁩ همیشه بد نیست. اگر پنجره‌ی نگهداری برنامه‌ریزی‌شده دارید، یا جاب ⁨batch⁩ که بین اجراها خودش متوقف است، یا ابزار داخلی با مخاطب کوچک، یا سیستم ⁨stateful⁩ که دو نسخه نمی‌توانند با هم ایمن کار کنند—ساده‌ترین استراتژی می‌تواند درست باشد.

روی کارت‌ها همین چهار موقعیت را می‌بینید. در هر کدام یا قطعی از قبل پذیرفته شده، یا هم‌پوشانی نسخه‌ها خودش خطرناک‌تر از یک پنجره‌ی کوتاه قطع است. نکته‌ی آموزشی این است: استراتژی «بهترین» وجود ندارد؛ تناسب با تحمل قطعی و محدودیت سازگاری مهم است. وقتی قطعی قابل قبول نیست، سراغ ⁨Rolling⁩ می‌رویم.

</div>
-->

---
layout: default
class: sc
section: Rolling
---

<div class="sc-kicker">Rolling</div>

# Rolling: Upgrade in Batches

<div class="sc-lead">Remove a batch · upgrade · health-check · return — keep enough capacity online.</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <text x="460" y="22" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Fleet of 10 · batch size 2</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="40" y="45" width="40" height="40" rx="8" fill="rgba(52,211,153,0.25)" stroke="#34d399" />
    <text x="60" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="800">v2</text>
    <rect x="90" y="45" width="40" height="40" rx="8" fill="rgba(52,211,153,0.25)" stroke="#34d399" />
    <text x="110" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="800">v2</text>
    <rect x="140" y="45" width="40" height="40" rx="8" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" stroke-dasharray="4 3" opacity="0.45" />
    <text x="160" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:10px">…</text>
    <rect x="190" y="45" width="40" height="40" rx="8" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" stroke-dasharray="4 3" opacity="0.45" />
    <rect x="240" y="45" width="40" height="40" rx="8" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" />
    <text x="260" y="70" text-anchor="middle" fill="#fde68a" style="font-size:10px" font-weight="800">↑</text>
    <rect x="290" y="45" width="40" height="40" rx="8" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" />
    <text x="310" y="70" text-anchor="middle" fill="#fde68a" style="font-size:10px" font-weight="800">↑</text>
    <rect x="340" y="45" width="40" height="40" rx="8" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <text x="360" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">v1</text>
    <rect x="390" y="45" width="40" height="40" rx="8" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <text x="410" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">v1</text>
    <rect x="440" y="45" width="40" height="40" rx="8" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <text x="460" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">v1</text>
    <rect x="490" y="45" width="40" height="40" rx="8" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <text x="510" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">v1</text>
    <rect x="540" y="45" width="40" height="40" rx="8" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <text x="560" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">v1</text>
    <rect x="590" y="45" width="40" height="40" rx="8" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <text x="610" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">v1</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="80" y="120" width="760" height="55" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="460" y="153" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Drain 2 → upgrade → health-check → return → next batch</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="160" y="195" width="600" height="45" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="460" y="223" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">Remaining healthy capacity can keep serving if sized for it</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در ⁨Rolling⁩ ناوگان ده‌تایی را دسته به دسته جلو می‌بریم—مثلاً دو تا را از چرخش خارج می‌کنیم، به ⁨v2⁩ ارتقا می‌دهیم، ⁨health check⁩ می‌کنیم، برمی‌گردانیم، و ادامه می‌دهیم. روی دیاگرام دو تا در حال ارتقا هستند، چند تا قبلاً ⁨v2⁩ شده‌اند، و بقیه هنوز ⁨v1⁩ سرویس می‌دهند.

اگر ظرفیت باقی‌مانده برای بار کافی باشد، کاربران می‌توانند سرویس بگیرند در حالی که ارتقا پیش می‌رود. این «بدون قطعی تضمینی» نیست—بستگی به سایز دسته، سلامت، و ظرفیت دارد. کنترل‌های ⁨Kubernetes⁩ را بعداً می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Rolling
---

<div class="sc-kicker">Rolling · Controls</div>

# Rolling Controls: `maxUnavailable` and `maxSurge`

<div class="sc-lead">Two knobs — how many can leave rotation, and how many extra can start.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="30" width="400" height="180" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="2" />
    <text x="240" y="70" text-anchor="middle" fill="#fecaca" style="font-size:16px" font-weight="800">maxUnavailable</text>
    <text x="240" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:13px">How many instances may be</text>
    <text x="240" y="138" text-anchor="middle" fill="#93a6bd" style="font-size:13px">down or not ready at once</text>
    <text x="240" y="175" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Pace vs serving capacity</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="480" y="30" width="400" height="180" rx="16" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="2" />
    <text x="680" y="70" text-anchor="middle" fill="#c7d2fe" style="font-size:16px" font-weight="800">maxSurge</text>
    <text x="680" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:13px">How many extra instances</text>
    <text x="680" y="138" text-anchor="middle" fill="#93a6bd" style="font-size:13px">may start above desired count</text>
    <text x="680" y="175" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Temporary capacity · cost</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در ⁨Kubernetes Deployment⁩ دو کنترل مهم دارید. سمت چپ ⁨maxUnavailable⁩ است: چند نمونه هم‌زمان می‌تواند از سرویس خارج یا ناسالم باشد—روی سرعت ارتقا و ظرفیت سرویس‌دهی اثر می‌گذارد. سمت راست ⁨maxSurge⁩: چند نمونه‌ی اضافه موقت بالاتر از تعداد مطلوب می‌تواند بالا بیاید—ظرفیت موقت می‌دهد ولی هزینه و فشار روی خوشه دارد.

اگر ⁨maxUnavailable⁩ را بالا ببرید، ارتقا تندتر می‌شود ولی ظرفیت زنده‌ی کمتری می‌ماند. اگر ⁨maxSurge⁩ را بالا ببرید، می‌توانید همزمان نمونه‌ی جدید بسازید و قدیم را دیرتر بردارید، اما منابع بیشتری می‌خواهید. مقدار ثابت جهان‌شمول وجود ندارد؛ مهم این است که این دو را به‌عنوان دسته‌ی کنترل بفهمید، نه جادو.

</div>
-->

---
layout: default
class: sc
section: Rolling
---

<div class="sc-kicker">Rolling · Compatibility</div>

# Rolling Trade-Off: Old and New Coexist

<div class="sc-lead">Any request may hit v1 or v2 — APIs, schema, cache, and queues must stay compatible.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="60" y="30" width="70" height="50" rx="10" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" />
    <text x="95" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">v1</text>
    <rect x="150" y="30" width="70" height="50" rx="10" fill="rgba(52,211,153,0.2)" stroke="#34d399" />
    <text x="185" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">v2</text>
    <rect x="240" y="30" width="70" height="50" rx="10" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" />
    <text x="275" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">v1</text>
    <rect x="330" y="30" width="70" height="50" rx="10" fill="rgba(52,211,153,0.2)" stroke="#34d399" />
    <text x="365" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">v2</text>
    <rect x="420" y="30" width="70" height="50" rx="10" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" />
    <text x="455" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">v1</text>
    <text x="560" y="60" fill="#93a6bd" style="font-size:13px">… mixed fleet</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="40" y="120" width="200" height="100" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="140" y="165" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">API formats</text>
    <text x="140" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:12px">request / response</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="260" y="120" width="200" height="100" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="360" y="165" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">DB schema</text>
    <text x="360" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:12px">shared database</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="480" y="120" width="200" height="100" rx="12" fill="rgba(216,180,254,0.1)" stroke="#d8b4fe" />
    <text x="580" y="165" text-anchor="middle" fill="#e9d5ff" style="font-size:14px" font-weight="800">Cache values</text>
    <text x="580" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:12px">shape &amp; meaning</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="700" y="120" width="180" height="100" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="790" y="165" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Queue msgs</text>
    <text x="790" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:12px">producers / consumers</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

بهای ⁨Rolling⁩ این است که ⁨v1⁩ و ⁨v2⁩ هم‌زمان زندگی می‌کنند. هر درخواست ممکن است به هر کدام برسد. پس فرمت ⁨API⁩، اسکیمای پایگاه‌داده مشترک، شکل مقادیر ⁨cache⁩، و پیام‌های صف باید سازگار بمانند—گاهی هم سازگاری روبه‌عقب و هم روبه‌جلو لازم است.

اگر ⁨v2⁩ فرض کند ستونی هست که ⁨v1⁩ هنوز نمی‌شناسد، یا پیام صف را به شکلی بنویسد که ⁨v1⁩ نتواند بخواند، ارتقای تدریجی خودش منبع خرابی می‌شود. این موضوع را بعداً با ⁨expand-and-contract⁩ جمع می‌بندیم.

</div>
-->

---
layout: default
class: sc
section: Rolling
---

<div class="sc-kicker">Rolling · Rollback</div>

# Rolling Rollback Is Gradual

<div class="sc-lead">Defect at 8/10 on v2 — restore v1 in reverse batches; users may still hit v2 meanwhile.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <text x="460" y="24" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Rollout paused at 8 × v2 · 2 × v1</text>
    <rect x="70" y="45" width="36" height="36" rx="7" fill="rgba(52,211,153,0.25)" stroke="#34d399" />
    <rect x="114" y="45" width="36" height="36" rx="7" fill="rgba(52,211,153,0.25)" stroke="#34d399" />
    <rect x="158" y="45" width="36" height="36" rx="7" fill="rgba(52,211,153,0.25)" stroke="#34d399" />
    <rect x="202" y="45" width="36" height="36" rx="7" fill="rgba(52,211,153,0.25)" stroke="#34d399" />
    <rect x="246" y="45" width="36" height="36" rx="7" fill="rgba(52,211,153,0.25)" stroke="#34d399" />
    <rect x="290" y="45" width="36" height="36" rx="7" fill="rgba(52,211,153,0.25)" stroke="#34d399" />
    <rect x="334" y="45" width="36" height="36" rx="7" fill="rgba(52,211,153,0.25)" stroke="#34d399" />
    <rect x="378" y="45" width="36" height="36" rx="7" fill="rgba(52,211,153,0.25)" stroke="#34d399" />
    <rect x="422" y="45" width="36" height="36" rx="7" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <rect x="466" y="45" width="36" height="36" rx="7" fill="rgba(125,211,252,0.25)" stroke="#7dd3fc" />
    <text x="700" y="68" fill="#fecaca" style="font-size:13px" font-weight="700">Defect detected</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="460" :y1="100" :x2="460" :y2="130" color="#fb7185" :width="2.2" />
    <rect x="160" y="140" width="600" height="50" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="460" y="171" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="700">Rollback: restore v1 batch by batch — not an instant switch</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <text x="460" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:13px">During rollback, some traffic can still reach remaining v2 instances</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

فرض کنید هشت سرور از ده تا به ⁨v2⁩ رسیده‌اند و نقص پیدا می‌شود. ⁨Rollback⁩ در ⁨Rolling⁩ آنی نیست؛ باید ⁨v1⁩ را دوباره دسته به دسته برگردانید. تا وقتی آن کار تمام شود، بخشی از ترافیک هنوز ممکن است به ⁨v2⁩ برسد.

این را با سوییچ آنی ⁨Blue-Green⁩ یا قطع سریع ⁨Canary⁩ اشتباه نگیرید. سرعت عقب‌گرد یکی از چهار سؤال ماست—و در ⁨Rolling⁩ معمولاً تدریجی است. حالا به دو محیط جدا می‌رسیم.

</div>
-->

---
layout: default
class: sc
section: Blue-Green
---

<div class="sc-kicker">Blue-Green</div>

# Blue-Green: Two Environments

<div class="sc-lead">Blue/v1 serves users · green/v2 deploys, warms, and smoke-tests · then the router flips.</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="280" height="160" rx="16" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2" />
    <text x="180" y="85" text-anchor="middle" fill="#bae6fd" style="font-size:18px" font-weight="800">Blue · v1</text>
    <text x="180" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Live production traffic</text>
    <text x="180" y="155" text-anchor="middle" fill="#7dd3fc" style="font-size:13px" font-weight="700">Serving users</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="360" y="70" width="200" height="100" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="115" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Router</text>
    <text x="460" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">points to Blue</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="600" y="40" width="280" height="160" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="2" stroke-dasharray="6 4" />
    <text x="740" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:18px" font-weight="800">Green · v2</text>
    <text x="740" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Deploy · warm · smoke</text>
    <text x="740" y="155" text-anchor="middle" fill="#34d399" style="font-size:13px" font-weight="700">Not live yet</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <text x="460" y="235" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">After checks pass → flip router to Green</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در ⁨Blue-Green⁩ دو محیط تقریباً کامل نگه می‌دارید. آبی یا ⁨v1⁩ ترافیک تولید را سرو می‌کند. سبز یا ⁨v2⁩ جداگانه مستقر می‌شود، گرم می‌شود، و ⁨smoke test⁩ می‌گیرد—هنوز کاربر واقعی نمی‌بیند. ⁨Router⁩ وسط، فعلاً به آبی اشاره دارد.

وقتی چک‌ها قبول شدند، اشاره‌ی ⁨router⁩ را به سبز می‌چرخانید. تکرار محیط هزینه‌ی زیرساخت است، ولی سوییچ کنترل‌شده و سریع می‌دهد—و معمولاً آبی را برای برگشت سریع نگه می‌دارید. اسلاید بعد همان سرعت را با سه محدودیت مهم متعادل می‌کند: ظرفیت اضافه، مواجهه‌ی یک‌جا، و پایگاه‌داده‌ی مشترک.

</div>
-->

---
layout: default
class: sc
section: Blue-Green
---

<div class="sc-kicker">Blue-Green · Caveats</div>

# Blue-Green: Fast Switch, Important Caveats

<div class="sc-lead">Quick cutover and rollback — still all-at-once exposure, and shared DB may block a safe return.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="20" width="400" height="90" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="240" y="55" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Before: Router → Blue (v1)</text>
    <text x="240" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Green idle / warming</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="480" y="20" width="400" height="90" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="680" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">After: Router → Green (v2)</text>
    <text x="680" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Blue kept for fast rollback</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="40" y="140" width="270" height="90" rx="12" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="175" y="180" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Near-duplicate capacity</text>
    <text x="175" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:11px">infrastructure cost</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="325" y="140" width="270" height="90" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="180" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">All-at-once exposure</text>
    <text x="460" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:11px">100% after the flip</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="610" y="140" width="270" height="90" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="745" y="180" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Shared DB changes</text>
    <text x="745" y="205" text-anchor="middle" fill="#93a6bd" style="font-size:11px">may block safe rollback</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سوییچ و برگرداندن ترافیک در ⁨Blue-Green⁩ می‌تواند خیلی سریع باشد—آبی را برای ⁨rollback⁩ نگه می‌دارید. اما سه هشدار مهم هست: تقریباً ظرفیت دو برابر می‌خواهید؛ بعد از سوییچ تقریباً همه‌ی کاربران یک‌جا ⁨v2⁩ را می‌بینند؛ و اگر تغییر ناسازگار روی پایگاه‌داده‌ی مشترک داده باشید، برگرداندن ترافیک به کد قدیم ممکن است امن نباشد.

پس «سوییچ سریع» به معنی «هر اثر جانبی برگشت‌پذیر است» نیست. وقتی می‌خواهید شعاع آسیب را کوچک نگه دارید، ⁨Canary⁩ مناسب‌تر است.

</div>
-->

---
layout: default
class: sc
section: Canary
---

<div class="sc-kicker">Canary</div>

# Canary: Start with a Small Slice

<div class="sc-lead">v1 keeps 99% · v2 takes 1% — then expand only with evidence.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="30" width="520" height="70" rx="14" fill="rgba(125,211,252,0.15)" stroke="#7dd3fc" stroke-width="2" />
    <text x="300" y="72" text-anchor="middle" fill="#bae6fd" style="font-size:16px" font-weight="800">v1 · 99% of traffic</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <rect x="580" y="30" width="300" height="70" rx="14" fill="rgba(52,211,153,0.15)" stroke="#34d399" stroke-width="2" />
    <text x="730" y="72" text-anchor="middle" fill="#a7f3d0" style="font-size:16px" font-weight="800">v2 · 1%</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <text x="460" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Staged progression</text>
    <rect x="60" y="160" width="140" height="55" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="130" y="194" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">1%</text>
    <ScArrow :x1="215" :y1="187" :x2="250" :y2="187" color="#3a4d68" :width="2" />
    <rect x="260" y="160" width="140" height="55" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="330" y="194" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">5%</text>
    <ScArrow :x1="415" :y1="187" :x2="450" :y2="187" color="#3a4d68" :width="2" />
    <rect x="460" y="160" width="140" height="55" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="530" y="194" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">25%</text>
    <ScArrow :x1="615" :y1="187" :x2="650" :y2="187" color="#3a4d68" :width="2" />
    <rect x="660" y="160" width="100" height="55" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="710" y="194" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">50%</text>
    <ScArrow :x1="775" :y1="187" :x2="805" :y2="187" color="#3a4d68" :width="2" />
    <rect x="815" y="160" width="70" height="55" rx="12" fill="rgba(52,211,153,0.2)" stroke="#34d399" />
    <text x="850" y="194" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">100%</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Canary⁩ شعاع آسیب اولیه را کوچک می‌کند: بیشتر ترافیک روی ⁨v1⁩ می‌ماند و مثلاً یک درصد واقعی به ⁨v2⁩ می‌رود. اگر سیگنال‌ها خوب بود، مرحله‌به‌مرحله گسترش می‌دهید—مثل یک، پنج، بیست‌وپنج، پنجاه، صد درصد. این اعداد نمونه‌ی رایج‌اند، نه قانون مقدس زمان‌بندی.

ایده این است که قبل از گسترش، شواهد از ترافیک واقعی بگیرید. هنوز بعضی کاربران ⁨canary⁩ را می‌بینند—صفر ریسک نیست، کنترل‌شده‌تر است. برای این کار به سیگنال درست نیاز دارید.

</div>
-->

---
layout: default
class: sc
section: Canary
---

<div class="sc-kicker">Canary · Signals</div>

# Canary Needs Useful Signals

<div class="sc-lead">Health checks alone are not enough — compare versions on errors, latency, saturation, and business outcomes.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="25" width="200" height="200" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="140" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:15px" font-weight="800">v1 baseline</text>
    <text x="140" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">errors</text>
    <text x="140" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:12px">p50 · p95 · p99</text>
    <text x="140" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">CPU · queues</text>
    <text x="140" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:12px">checkout success</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="280" y="25" width="200" height="200" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="380" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">v2 canary</text>
    <text x="380" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">errors</text>
    <text x="380" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:12px">p50 · p95 · p99</text>
    <text x="380" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">CPU · queues</text>
    <text x="380" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:12px">checkout success</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="520" y="25" width="360" height="200" rx="14" fill="rgba(216,180,254,0.1)" stroke="#d8b4fe" />
    <text x="700" y="80" text-anchor="middle" fill="#e9d5ff" style="font-size:15px" font-weight="800">Compare at each stage</text>
    <text x="700" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Process-up ≠ correct behavior</text>
    <text x="700" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Business metrics catch silent fails</text>
    <text x="700" y="190" text-anchor="middle" fill="#d8b4fe" style="font-size:13px" font-weight="700">Per-version dashboards</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Health check⁩ که فقط می‌گوید «فرایند بالاست» کافی نیست. روی اسلاید دو ستون ⁨v1⁩ و ⁨v2⁩ می‌بینید که باید کنار هم مقایسه شوند: نرخ خطا، صدک‌های تأخیر مثل ⁨p50⁩ و ⁨p95⁩ و ⁨p99⁩، اشباع مثل ⁨CPU⁩ و عمق صف، و متریک کسب‌وکار مثل موفقیت پرداخت یا ⁨checkout success⁩.

گاهی متریک فنی سبز است ولی نرخ تکمیل خرید می‌افتد—یعنی شکست خاموش که فقط با سیگنال کسب‌وکار دیده می‌شود. بدون داشبورد ⁨per-version⁩ در هر مرحله‌ی گسترش، ⁨Canary⁩ فقط ترافیک را کم می‌کند بدون اینکه بفهمید کدام نسخه بدتر است. اسلاید بعد مسیریابی چسبان و اتوماسیون را اضافه می‌کند.

</div>
-->

---
layout: default
class: sc
section: Canary
---

<div class="sc-kicker">Canary · Ops</div>

# Canary Routing and Automation

<div class="sc-lead">Sticky user_id · enough traffic sample · automate continue / hold / rollback — judgment still required.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="40" width="260" height="160" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="160" y="95" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Sticky by user_id</text>
    <text x="160" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Stable assignment</text>
    <text x="160" y="158" text-anchor="middle" fill="#93a6bd" style="font-size:12px">comparable sessions</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="330" y="40" width="260" height="160" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="460" y="95" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Enough traffic</text>
    <text x="460" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:12px">1% must still be</text>
    <text x="460" y="158" text-anchor="middle" fill="#93a6bd" style="font-size:12px">statistically useful</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="630" y="40" width="260" height="160" rx="14" fill="rgba(216,180,254,0.1)" stroke="#d8b4fe" />
    <text x="760" y="85" text-anchor="middle" fill="#e9d5ff" style="font-size:14px" font-weight="800">Automation loop</text>
    <text x="760" y="120" text-anchor="middle" fill="#a7f3d0" style="font-size:12px">Continue</text>
    <text x="760" y="145" text-anchor="middle" fill="#fde68a" style="font-size:12px">Hold</text>
    <text x="760" y="170" text-anchor="middle" fill="#fecaca" style="font-size:12px">Rollback</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

برای مقایسه‌ی منصفانه اغلب مسیریابی چسبان با ⁨user_id⁩ پایدار لازم است تا یک کاربر بین نسخه‌ها نپرد. همچنین ترافیک باید آن‌قدر باشد که یک درصد واقعاً نمونه‌ی معنادار بسازد—در سرویس کم‌ترافیک ⁨Canary⁩ ضعیف می‌شود.

اتوماسیون می‌تواند حلقه‌ی ادامه، توقف، یا ⁨rollback⁩ را بر اساس آستانه جلو ببرد، ولی جایگزین متریک درست و قضاوت انسانی نیست. بعضی کاربران همچنان ⁨canary⁩ را می‌بینند؛ هدف محدودکردن آسیب است نه حذف کامل آن. حالا الگویی که اصلاً پاسخ ⁨v2⁩ را به کاربر نشان نمی‌دهد.

</div>
-->

---
layout: default
class: sc
section: Shadow
---

<div class="sc-kicker">Shadow</div>

# Shadow: Mirror Requests, Discard Responses

<div class="sc-lead">Users get v1 answers — v2 still processes a copy under real production input.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="30" y="90" width="120" height="60" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="90" y="126" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Users</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="160" :y1="120" :x2="230" :y2="120" color="#f4c14a" :width="2.2" flow />
    <rect x="240" y="80" width="140" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="310" y="125" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Proxy</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="390" :y1="100" :x2="470" :y2="70" color="#7dd3fc" :width="2.2" />
    <rect x="480" y="30" width="160" height="70" rx="14" fill="rgba(125,211,252,0.15)" stroke="#7dd3fc" stroke-width="2" />
    <text x="560" y="72" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">v1 live</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="390" :y1="140" :x2="470" :y2="180" color="#d8b4fe" :width="2.2" />
    <rect x="480" y="155" width="160" height="70" rx="14" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="2" />
    <text x="560" y="197" text-anchor="middle" fill="#e9d5ff" style="font-size:14px" font-weight="800">v2 shadow</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="650" :y1="65" :x2="780" :y2="65" color="#34d399" :width="2.2" />
    <rect x="790" y="40" width="100" height="50" rx="12" fill="rgba(52,211,153,0.15)" stroke="#34d399" />
    <text x="840" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Response</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="650" :y1="190" :x2="780" :y2="190" color="#f87171" :width="2.2" />
    <rect x="790" y="165" width="100" height="50" rx="12" fill="rgba(248,113,113,0.12)" stroke="#f87171" />
    <text x="840" y="195" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Discard</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در ⁨Shadow⁩ یا ⁨traffic mirroring⁩ کاربر از مسیر ⁨proxy⁩ به ⁨v1⁩ می‌رود و همان پاسخ را می‌گیرد. هم‌زمان یک کپی از درخواست به ⁨v2⁩ فرستاده می‌شود تا با ورودی واقعی تولید تمرین کند، ولی پاسخ ⁨v2⁩ دور ریخته می‌شود.

این برای دیدن رفتار نسخه‌ی جدید زیر شکل واقعی ترافیک عالی است، بدون اینکه پاسخ اشتباه به کاربر برسد. اما دور ریختن پاسخ به معنی بی‌اثر بودن ⁨v2⁩ نیست—اسلاید بعد روی اثر جانبی هشدار می‌دهد.

</div>
-->

---
layout: default
class: sc
section: Shadow
---

<div class="sc-kicker">Shadow · Safety</div>

# Shadow Side Effects Must Be Isolated

<div class="sc-lead">Discarding the response does not undo writes, payments, orders, or emails.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="30" width="400" height="190" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="2" />
    <text x="240" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size:16px" font-weight="800">Safer for shadow</text>
    <text x="240" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Read-only paths</text>
    <text x="240" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Stubbed / test destinations</text>
    <text x="240" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Isolated test storage</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="480" y="30" width="400" height="190" rx="16" fill="rgba(248,113,113,0.1)" stroke="#f87171" stroke-width="2" />
    <text x="680" y="75" text-anchor="middle" fill="#fecaca" style="font-size:16px" font-weight="800">Dangerous if mirrored raw</text>
    <text x="680" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Payments · orders</text>
    <text x="680" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Emails · notifications</text>
    <text x="680" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Any double side effect</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اگر ⁨v2⁩ یک پرداخت را ثبت کند، سفارش بسازد، یا ایمیل بفرستد، دور ریختن پاسخ آن کار را خنثی نمی‌کند—ممکن است اثر دو بار بیفتد. سمت چپ اسلاید مسیرهای امن‌تر را نشان می‌دهد: فقط‌خواندنی، مقصدهای ⁨stub⁩، ذخیره‌ی آزمایشی ایزوله. سمت راست خطر را می‌گوید: پرداخت، سفارش، اعلان، هر اثر جانبی دوبل.

هر جا اثر جانبی بیرونی هست، باید جداسازی عمدی طراحی کنید؛ وگرنه تست واقعی تولید به فاجعه‌ی دوباره‌کاری تبدیل می‌شود. ⁨Shadow⁩ ابزار قدرتمندی است، ولی مرز ایمنی‌اش را خودتان باید بسازید. حالا از استقرار سرور فاصله می‌گیریم و به کنترل انتشار ویژگی می‌رسیم.

</div>
-->

---
layout: default
class: sc
section: Flags
---

<div class="sc-kicker">Deploy vs Release</div>

# Deploy vs. Release

<div class="sc-lead">Code can be in production with the feature off — flags control who can use it.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="260" height="150" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="170" y="95" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Deploy</text>
    <text x="170" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Code present on servers</text>
    <text x="170" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Flag still OFF</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="320" :y1="115" :x2="380" :y2="115" color="#f4c14a" :width="2.2" />
    <rect x="400" y="30" width="200" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="500" y="72" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Internal users</text>
    <rect x="400" y="120" width="200" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="500" y="162" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Small %</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <ScArrow :x1="620" :y1="115" :x2="680" :y2="115" color="#34d399" :width="2.2" />
    <rect x="700" y="40" width="180" height="150" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="790" y="100" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Release</text>
    <text x="790" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Wider access</text>
    <text x="790" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:12px">No redeploy to disable</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تمایز کلیدی: ⁨Deploy⁩ یعنی کد در تولید حاضر است؛ ⁨Release⁩ یعنی کاربر واقعاً به ویژگی دسترسی دارد. با ⁨feature flag⁩ می‌توانید کد را مستقر کنید در حالی که پرچم خاموش است، بعد برای کاربران داخلی روشن کنید، بعد درصد کوچکی از مشتری، بعد گسترده‌تر.

اگر مشکلی پیش آمد، پرچم را بدون ⁨redeploy⁩ خاموش می‌کنید. این کنترل لایه‌ی ویژگی است، نه جایگزین استراتژی حرکت ترافیک بین سرورها—هرچند خیلی خوب کنارشان کار می‌کند.

</div>
-->

---
layout: default
class: sc
section: Flags
---

<div class="sc-kicker">Flags · Combined</div>

# Feature Flags Work with Deployment Strategies

<div class="sc-lead">Different layers: fleet delivery · traffic exposure · feature access.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="40" y="40" width="260" height="150" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="170" y="95" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Rolling deploy</text>
    <text x="170" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Delivers code to fleet</text>
    <text x="170" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">v1 / v2 instances</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="330" y="40" width="260" height="150" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="95" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Canary traffic</text>
    <text x="460" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Controls who hits v2</text>
    <text x="460" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">blast-radius dial</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="620" y="40" width="260" height="150" rx="14" fill="rgba(216,180,254,0.1)" stroke="#d8b4fe" />
    <text x="750" y="95" text-anchor="middle" fill="#e9d5ff" style="font-size:15px" font-weight="800">Feature flag</text>
    <text x="750" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Controls feature access</text>
    <text x="750" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">even on same binary</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

این سه لایه را قاطی نکنید. ⁨Rolling⁩ کد را روی ناوگان می‌رساند. ⁨Canary⁩ مشخص می‌کند چه سهمی از ترافیک به نسخه‌ی جدید سرور برسد. ⁨Feature flag⁩ می‌گوید کدام کاربر کدام ویژگی را داخل همان باینری ببیند—حتی وقتی همه‌ی سرورها یک نسخه دارند.

می‌توانید هر سه را ترکیب کنید بدون اینکه یکی را مترادف دیگری بدانید. برای مثال کد را با ⁨Rolling⁩ برسانید، ترافیک را با ⁨Canary⁩ محدود کنید، و ویژگی حساس را پشت پرچم نگه دارید. بعد از استقرار کامل کد، پرچم هنوز می‌تواند خاموش بماند. حالا به پایگاه‌داده برگردیم—جایی که ⁨rollback⁩ ترافیک اغلب کافی نیست.

</div>
-->

---
layout: default
class: sc
section: Database
---

<div class="sc-kicker">Compatibility</div>

# Database Compatibility Across Versions

<div class="sc-lead">Expand and contract — traffic rollback does not reverse an incompatible schema.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="20" y="50" width="200" height="120" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="120" y="95" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">1 · Expand</text>
    <text x="120" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Add column</text>
    <text x="120" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:11px">old code still works</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="235" :y1="110" :x2="275" :y2="110" color="#3a4d68" :width="2" />
    <rect x="285" y="50" width="200" height="120" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="385" y="95" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">2 · Coexist</text>
    <text x="385" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Deploy dual-safe code</text>
    <text x="385" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:11px">v1 + v2 share DB</text>
  </g>
  <g class="sc-in" style="--d:.15s">
    <ScArrow :x1="500" :y1="110" :x2="540" :y2="110" color="#3a4d68" :width="2" />
    <rect x="550" y="50" width="170" height="120" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="635" y="95" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">3 · Migrate</text>
    <text x="635" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Shift usage</text>
    <text x="635" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:11px">to new shape</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="735" :y1="110" :x2="775" :y2="110" color="#3a4d68" :width="2" />
    <rect x="785" y="50" width="115" height="120" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="842" y="95" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">4 · Contract</text>
    <text x="842" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Drop old</text>
    <text x="842" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:11px">after v1 gone</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <text x="460" y="220" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Rolling · Blue-Green · Canary often share one database</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در ⁨Rolling⁩، ⁨Blue-Green⁩ و ⁨Canary⁩ معمولاً کد قدیم و جدید به یک پایگاه‌داده وصل‌اند. الگوی ⁨expand-and-contract⁩ این است: اول ستون سازگار با عقب اضافه کنید؛ بعد کدی مستقر کنید که هم‌زیستی را تحمل کند؛ استفاده را منتقل کنید؛ ستون قدیم را فقط وقتی ⁨v1⁩ رفته حذف کنید.

برگرداندن ترافیک، اسکیما را برنمی‌گرداند. اگر مهاجرت ناسازگار زود انجام شده باشد، ⁨rollback⁩ امن ترافیک ممکن است دیگر وجود نداشته باشد. این را در برنامه‌ی انتشار جدی بگیرید.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Decision Guide</div>

# Choosing a Strategy by Situation

<div class="sc-lead">Examples from the lesson — not universal prescriptions.</div>

<table class="sc-table mt-2" style="font-size:0.72rem">
  <thead>
    <tr>
      <th style="width:52%">Situation</th>
      <th style="width:48%">Reasonable strategy</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.05s">
      <td>Maintenance window · batch · internal tool</td>
      <td style="color:#fecaca">Recreate</td>
    </tr>
    <tr class="sc-in" style="--d:.1s">
      <td>Stateless multi-instance service · e.g. internal dashboard</td>
      <td style="color:#99f6e4">Rolling</td>
    </tr>
    <tr class="sc-in" style="--d:.15s">
      <td>Critical API where quick rollback matters</td>
      <td style="color:#bae6fd">Blue-Green</td>
    </tr>
    <tr class="sc-in" style="--d:.2s">
      <td>Critical high-traffic service · strong per-version metrics</td>
      <td style="color:#fde68a">Canary</td>
    </tr>
    <tr class="sc-in" style="--d:.25s">
      <td>Real-traffic rewrite · side effects isolated</td>
      <td style="color:#e9d5ff">Shadow</td>
    </tr>
    <tr class="sc-in" style="--d:.3s">
      <td>Gradual feature exposure without redeploy</td>
      <td style="color:#c7d2fe">Feature flags</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

جدول را به‌عنوان نسخه‌ی تجویزی جهان‌شمول نخوانید—نمونه‌های درس است. ردیف‌به‌ردیف برویم: پنجره‌ی نگهداری یا جاب یا ابزار داخلی → ⁨Recreate⁩. سرویس بدون‌وضعیت چندنمونه‌ای مثل داشبورد داخلی → ⁨Rolling⁩. ⁨API⁩ حیاتی که ⁨rollback⁩ سریع می‌خواهد → ⁨Blue-Green⁩.

سرویس حیاتی پرترافیک با متریک ⁨per-version⁩ خوب → ⁨Canary⁩. بازنویسی با ترافیک واقعی وقتی اثر جانبی ایزوله است → ⁨Shadow⁩. انتشار تدریجی ویژگی بدون ⁨redeploy⁩ → ⁨feature flag⁩. در تیم خودتان همین جدول را با چهار سؤال قطعی، شعاع آسیب، سرعت برگشت، و هزینه‌ی زیرساخت دوباره وزن کنید؛ محدودیت سازگاری و کیفیت نظارت اغلب انتخاب را جابه‌جا می‌کنند.

</div>
-->

---
layout: default
class: sc
section: Workflow
---

<div class="sc-kicker">Release Workflow</div>

# Combine Strategies into a Release Workflow

<div class="sc-lead">Complementary controls — each stage catches a different class of risk.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="10" y="70" width="140" height="80" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="80" y="105" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">CI + tests</text>
    <text x="80" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:10px">obvious bugs</text>
  </g>
  <g class="sc-in" style="--d:.08s">
    <ScArrow :x1="160" :y1="110" :x2="190" :y2="110" color="#3a4d68" :width="2" />
    <rect x="200" y="70" width="120" height="80" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="260" y="105" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Staging</text>
    <text x="260" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:10px">integration</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="330" :y1="110" :x2="360" :y2="110" color="#3a4d68" :width="2" />
    <rect x="370" y="70" width="140" height="80" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="440" y="105" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Canary</text>
    <text x="440" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:10px">real traffic slice</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="520" :y1="110" :x2="550" :y2="110" color="#3a4d68" :width="2" />
    <rect x="560" y="70" width="140" height="80" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="630" y="105" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Rolling</text>
    <text x="630" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:10px">finish the fleet</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="710" :y1="110" :x2="740" :y2="110" color="#3a4d68" :width="2" />
    <rect x="750" y="70" width="150" height="80" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" />
    <text x="825" y="105" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="800">Feature flag</text>
    <text x="825" y="128" text-anchor="middle" fill="#93a6bd" style="font-size:10px">enable feature</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <text x="460" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:13px">New code can be fully deployed while the flag stays off</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یک جریان واقعی می‌تواند این‌ها را ترکیب کند: ⁨CI⁩ و تست باگ‌های آشکار را می‌گیرد؛ ⁨staging⁩ یکپارچگی را می‌سنجد؛ ⁨Canary⁩ تکه‌ی کوچکی از ترافیک واقعی را می‌آزماید؛ ⁨Rolling⁩ ناوگان را کامل می‌کند؛ بعد ⁨feature flag⁩ ویژگی را برای کاربران باز می‌کند.

هر مرحله ریسک متفاوتی را کم می‌کند و مترادف هم نیستند. حتی بعد از استقرار کامل کد، پرچم می‌تواند خاموش بماند تا انتشار ویژگی جداگانه و کنترل‌شده باشد. اسلاید آخر جمع‌بندی چهاربعدی است.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">Key Takeaways</div>

# Summary: Match Risk Controls to the Release

<table class="sc-table mt-1" style="font-size:0.62rem">
  <thead>
    <tr>
      <th style="width:18%">Strategy</th>
      <th style="width:20%">Downtime</th>
      <th style="width:22%">Exposure</th>
      <th style="width:22%">Rollback</th>
      <th style="width:18%">Infra</th>
    </tr>
  </thead>
  <tbody>
    <tr><td style="color:#fecaca">Recreate</td><td>Yes · planned</td><td>All users</td><td>Needs outage</td><td>Minimal</td></tr>
    <tr><td style="color:#99f6e4">Rolling</td><td>Often low*</td><td>Gradual</td><td>Gradual</td><td>Modest surge</td></tr>
    <tr><td style="color:#bae6fd">Blue-Green</td><td>Cutover brief</td><td>All after flip</td><td>Fast traffic</td><td>Near 2×</td></tr>
    <tr><td style="color:#fde68a">Canary</td><td>Usually none</td><td>Small → large</td><td>Fast shrink</td><td>Routing + metrics</td></tr>
    <tr><td style="color:#e9d5ff">Shadow</td><td>Users on v1</td><td>Responses unused</td><td>Stop mirror</td><td>Extra v2 path</td></tr>
    <tr><td style="color:#c7d2fe">Feature flags</td><td>N/A (release)</td><td>Who sees feature</td><td>Flip off</td><td>Flag system</td></tr>
  </tbody>
</table>

<div class="mt-2 sc-chip gold sc-in" style="--d:.08s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.78rem">
  Backward compatibility, reliable health checks, and useful monitoring are essential to safer releases
</div>
<div class="mt-2 text-center muted" style="font-size:0.72rem">*Depends on capacity, batch size, and health — not a universal zero-downtime guarantee</div>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی با همان چهار لنز: ⁨Recreate⁩ قطعی دارد و ساده است؛ ⁨Rolling⁩ تدریجی است ولی هم‌زیستی و ⁨rollback⁩ تدریجی می‌آورد؛ ⁨Blue-Green⁩ سوییچ سریع با ظرفیت اضافه و مواجهه‌ی یک‌جا؛ ⁨Canary⁩ شعاع کوچک با نیاز به متریک؛ ⁨Shadow⁩ بدون نشان‌دادن پاسخ به کاربر ولی با خطر اثر جانبی؛ ⁨feature flag⁩ لایه‌ی انتشار ویژگی.

اصل تصمیم: بر اساس تحمل قطعی، شعاع آسیب، نیاز ⁨rollback⁩، ظرفیت، سازگاری، نظارت، و محدودیت عملیاتی انتخاب کنید. سازگاری روبه‌عقب، ⁨health check⁩ قابل‌اعتماد، و مانیتورینگ مفید پایه‌ی انتشار امن‌ترند—نه وعده‌ی جادویی صفر ریسک. ممنون که همراه بودید؛ سؤال یا تجربه‌ی استقرارتان را در نظرات بنویسید.

</div>
-->
