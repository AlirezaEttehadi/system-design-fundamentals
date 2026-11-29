---
theme: default
title: Single Point of Failure (SPOF)
info: |
  Single Point of Failure (SPOF) — System Design Fundamentals.
  A Persian-narrated educational video explaining what makes a component, dependency, process, or decision point a Single Point of Failure; how to identify SPOFs in critical user flows and recovery paths; common technical and operational SPOFs; mitigation techniques; redundancy trade-offs; and why failover and backup recovery must be tested.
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
  ogTitle: Single Point of Failure (SPOF)
  ogDescription: Find the dependency whose failure can stop a critical user flow
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 49%">
<div class="sc-kicker">System Design Fundamentals · Session 06</div>
<h1 style="font-size: 3.85rem; line-height: 1.02">Single Point of Failure</h1>
<div class="mt-4 text-xl muted leading-snug">Find the dependency whose failure can stop a critical user flow.</div>
<div class="mt-5 text-sm leading-relaxed" style="color: #d5e0ee">
A <b>SPOF</b> can be a component, dependency, process, or decision point.
</div>
<div class="sc-chips mt-4">
<span class="sc-chip bad">Understand Risk</span>
<span class="sc-chip gold">Reduce Blast Radius</span>
<span class="sc-chip good">Predictable Recovery</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 480 340" class="sc-svg">
<g class="sc-in" style="--d:.1s">
<circle cx="240" cy="170" r="72" fill="rgba(248,113,113,0.08)" stroke="rgba(248,113,113,0.45)" stroke-width="2" stroke-dasharray="6 6" />
<rect x="195" y="70" width="90" height="24" rx="12" fill="rgba(248,113,113,0.2)" stroke="#f87171" stroke-width="1.5" />
<text x="240" y="86" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="800" letter-spacing="1.2">SPOF</text>
</g>
<g class="sc-in" style="--d:.25s">
<ScGlyph kind="user" :x="70" :y="170" :scale="0.82" label="Users" :labelSize="14" />
<ScGlyph kind="lb" :x="240" :y="170" :scale="0.95" state="hot" label="Critical Node" sub="No fallback" :labelSize="14" />
<ScGlyph kind="app" :x="408" :y="108" :scale="0.72" label="App A" :labelSize="13" />
<ScGlyph kind="app" :x="408" :y="232" :scale="0.72" label="App B" :labelSize="13" />
<ScArrow :x1="100" :y1="170" :x2="205" :y2="170" color="#f87171" flow />
<ScArrow :x1="275" :y1="154" :x2="380" :y2="116" color="#6d829b" dashed />
<ScArrow :x1="275" :y1="186" :x2="380" :y2="224" color="#6d829b" dashed />
</g>
<g class="sc-in" style="--d:.45s">
<rect x="82" y="286" width="316" height="32" rx="10" fill="rgba(16,27,43,0.9)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="240" y="306" text-anchor="middle" fill="#93a6bd" style="font-size: 12.5px" font-weight="600">If this single node fails, healthy servers stay unreachable</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام و خوش اومدید به جلسه‌ی ششم از مجموعه‌ی System Design Fundamentals. توی این ویدیو می‌خوایم درباره‌ی یکی از پایه‌ای‌ترین و کاربردی‌ترین مفاهیم طراحی سیستم صحبت کنیم: Single Point of Failure یا به اختصار SPOF.

وقتی اسم Single Point of Failure میاد، خیلی‌ها بلافاصله یاد یک سرور تکی می‌افتن که اگر خاموش بشه کل سایت می‌خوابه. اما واقعیت اینه که SPOF فقط یک سرور نیست. یک SPOF می‌تونه یک کامپوننت سخت‌افزاری یا نرم‌افزاری باشه، یک dependency بیرونی یا درونی، یک فرآیند تیمی، یا حتی یک نقطه‌ی تصمیم‌گیری انسانی.

تعریف ساده و دقیقش اینه: هر چیزی که اگر از کار بیفته، می‌تونه یک جریان حیاتی کاربر رو متوقف کنه. هدف ما توی این جلسه این نیست که به صورت کورکورانه همه چیز رو دو برابر کنیم؛ هدف اینه که ریسک رو دقیق بشناسیم، blast radius یا شعاع تخریب خرابی رو کم کنیم، و کاری کنیم که وقتی خرابی اتفاق افتاد، فرآیند بازیابی یا recovery قابل پیش‌بینی باشه.

توی حدود ۱۲ تا ۱۵ دقیقه‌ی آینده، می‌بینیم چه چیزی واقعاً یک SPOF حساب می‌شه، چطور SPOFها رو توی مسیرهای حیاتی کاربر و مسیرهای بازیابی پیدا کنیم، با SPOFهای فنی، عملیاتی و سیستم‌های AI/ML آشنا می‌شیم، تکنیک‌های کاهش ریسک و trade-offهای redundancy رو بررسی می‌کنیم و در نهایت می‌فهمیم چرا تست کردن failover و backup recovery حیاتی‌ه.

</div>
-->

---
layout: default
class: sc
section: Foundations
---

<div class="sc-kicker">What Makes Something a SPOF?</div>

# The Three Conditions

<div class="sc-lead">A failure is a <b>Single Point of Failure</b> only when all three conditions hold at the same time.</div>

<svg viewBox="0 0 920 235" class="sc-svg mt-2">
<!-- Step 1 -->
<g v-click="1">
<rect x="10" y="28" width="218" height="168" rx="16" fill="rgba(21,35,56,0.92)" stroke="#5eead4" stroke-width="2" />
<circle cx="42" cy="60" r="16" fill="#5eead4" />
<text x="42" y="65" text-anchor="middle" fill="#071018" style="font-size: 14px" font-weight="800">1</text>
<text x="68" y="65" fill="#99f6e4" style="font-size: 13px" font-weight="700" letter-spacing="1">DEPENDENCY</text>
<text x="28" y="106" fill="#eaf0f8" style="font-size: 18px" font-weight="700">A critical path</text>
<text x="28" y="130" fill="#eaf0f8" style="font-size: 18px" font-weight="700">depends on it</text>
<text x="28" y="164" fill="#93a6bd" style="font-size: 13px">Part of a core user flow</text>
<text x="28" y="182" fill="#93a6bd" style="font-size: 13px">or essential operation</text>
</g>

<!-- Plus 1->2 -->
<g v-click="2">
<circle cx="250" cy="112" r="14" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="1.8" />
<text x="250" y="117" text-anchor="middle" fill="#f4c14a" style="font-size: 18px" font-weight="800">+</text>

<!-- Step 2 -->
<rect x="272" y="28" width="218" height="168" rx="16" fill="rgba(21,35,56,0.92)" stroke="#f4c14a" stroke-width="2" />
<circle cx="304" cy="60" r="16" fill="#f4c14a" />
<text x="304" y="65" text-anchor="middle" fill="#071018" style="font-size: 14px" font-weight="800">2</text>
<text x="330" y="65" fill="#fde68a" style="font-size: 13px" font-weight="700" letter-spacing="1">NO FALLBACK</text>
<text x="290" y="106" fill="#eaf0f8" style="font-size: 18px" font-weight="700">No working</text>
<text x="290" y="130" fill="#eaf0f8" style="font-size: 18px" font-weight="700">alternative</text>
<text x="290" y="164" fill="#93a6bd" style="font-size: 13px">No failover, standby, or</text>
<text x="290" y="182" fill="#93a6bd" style="font-size: 13px">degraded path takes over</text>
</g>

<!-- Plus 2->3 -->
<g v-click="3">
<circle cx="512" cy="112" r="14" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="1.8" />
<text x="512" y="117" text-anchor="middle" fill="#f4c14a" style="font-size: 18px" font-weight="800">+</text>

<!-- Step 3 -->
<rect x="534" y="28" width="218" height="168" rx="16" fill="rgba(21,35,56,0.92)" stroke="#fb923c" stroke-width="2" />
<circle cx="566" cy="60" r="16" fill="#fb923c" />
<text x="566" y="65" text-anchor="middle" fill="#071018" style="font-size: 14px" font-weight="800">3</text>
<text x="592" y="65" fill="#fed7aa" style="font-size: 13px" font-weight="700" letter-spacing="1">IMPACT</text>
<text x="552" y="106" fill="#eaf0f8" style="font-size: 18px" font-weight="700">Unacceptable</text>
<text x="552" y="130" fill="#eaf0f8" style="font-size: 18px" font-weight="700">impact</text>
<text x="552" y="164" fill="#93a6bd" style="font-size: 13px">Outage or disruption</text>
<text x="552" y="182" fill="#93a6bd" style="font-size: 13px">exceeds acceptable risk</text>
</g>

<!-- Arrow to SPOF -->
<g v-click="4">
<ScArrow :x1="756" :y1="112" :x2="800" :y2="112" color="#f87171" :width="3" />
<rect x="804" y="54" width="106" height="116" rx="18" fill="rgba(248,113,113,0.18)" stroke="#f87171" stroke-width="3" />
<text x="857" y="106" text-anchor="middle" fill="#fecaca" style="font-size: 24px" font-weight="800">SPOF</text>
<text x="857" y="132" text-anchor="middle" fill="#fca5a5" style="font-size: 12px" font-weight="600">All 3 met</text>
</g>
</svg>

<div v-click="5" class="sc-card mt-3" style="padding: 0.85rem 1.2rem; border-color: rgba(244,193,74,0.45); background: rgba(244,193,74,0.08)">
<div class="text-xs uppercase tracking-widest gold font-bold">Scope Matters</div>
<div class="mt-1 text-base" style="color: var(--sc-ink)">
<b>Not every failed component is a SPOF for the whole product.</b> Analyze SPOFs per critical user flow — not just by counting servers.
</div>
</div>

<!--
<div dir="rtl">

قبل از اینکه بریم سراغ معماری‌ها، باید دقیق بدونیم چه چیزی واقعاً یک Single Point of Failure محسوب می‌شه. هر خرابی‌ای توی سیستم، الزاماً SPOF نیست. برای اینکه یک کامپوننت یا dependency رو SPOF بدونیم، هر سه تا شرط زیر باید هم‌زمان برقرار باشن:

شرط اول: یک مسیر حیاتی یا critical path بهش وابسته باشه.
شرط دوم: وقتی از کار افتاد، هیچ جایگزین فعالی براش وجود نداشته باشه که کار رو ادامه بده.
شرط سوم: اثری که از کار افتادنش می‌ذاره، غیرقابل قبول باشه.

این نکته‌ی آخر خیلی مهمه: هر کامپوننتی که خراب می‌شه، برای کل محصول SPOF نیست. بذارید یه مثال ملموس بزنیم. فرض کنید یک سرویس پیشنهاد محصول یا recommendation service دارید. اگر این سرویس از کار بیفته، ممکنه برای بخش «پیشنهادهای شخصی‌سازی‌شده» یک SPOF باشه. اما آیا برای کل فروشگاه یا فرآیند checkout هم SPOF هست؟ نه، به شرط اینکه فروشگاه بتونه به‌جای پیشنهاد شخصی‌سازی‌شده، کالاهای محبوب یا popular items رو نشون بده و کاربر همچنان بتونه خریدش رو تکمیل کنه.

پس تحلیل SPOF یعنی بررسی جریان‌های کاربری و وابستگی‌هاشون، نه صرفاً شمردن تعداد سرورها توی دیاگرام.

</div>
-->

---
layout: default
class: sc
section: Foundations
---

<div class="sc-kicker">Read the Dependency Graph</div>

# Direct SPOF vs. Cascading Risk

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
<!-- Nodes -->
<ScGlyph kind="user" :x="72" :y="132" :scale="0.88" label="Clients" :labelSize="14" />

<!-- Load Balancer: Direct SPOF -->
<rect x="194" y="72" width="128" height="120" rx="14" fill="rgba(248,113,113,0.09)" stroke="#f87171" stroke-width="2" stroke-dasharray="5 4" />
<text x="258" y="90" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="800" letter-spacing="1">DIRECT SPOF</text>
<ScGlyph kind="lb" :x="258" :y="134" :scale="0.88" state="hot" label="Load Balancer" :labelSize="13" />

<!-- App Servers: Conditional Redundancy -->
<rect x="404" y="20" width="144" height="224" rx="14" fill="rgba(52,211,153,0.06)" stroke="#34d399" stroke-width="1.8" stroke-dasharray="5 4" />
<text x="476" y="38" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="800" letter-spacing="0.8">REDUNDANT?</text>
<ScGlyph kind="app" :x="476" :y="88" :scale="0.78" label="App Server 1" :labelSize="12.5" />
<ScGlyph kind="app" :x="476" :y="194" :scale="0.78" label="App Server 2" :labelSize="12.5" />

<!-- Cache: Cascading Risk -->
<rect x="646" y="16" width="198" height="106" rx="14" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-width="2" stroke-dasharray="5 4" />
<text x="745" y="34" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="800" letter-spacing="0.9">CASCADING RISK</text>
<ScGlyph kind="cache" :x="745" :y="74" :scale="0.78" label="Cache" :labelSize="13" />

<!-- Database: Direct SPOF -->
<rect x="646" y="140" width="198" height="114" rx="14" fill="rgba(248,113,113,0.09)" stroke="#f87171" stroke-width="2" stroke-dasharray="5 4" />
<text x="745" y="158" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="800" letter-spacing="1">DIRECT SPOF</text>
<ScGlyph kind="db" :x="745" :y="200" :scale="0.82" state="hot" label="Database" :labelSize="13" />

<!-- Arrows -->
<ScArrow :x1="102" :y1="132" :x2="225" :y2="132" color="#5eead4" flow />
<ScArrow :x1="288" :y1="122" :x2="444" :y2="88" color="#a5b4fc" />
<ScArrow :x1="288" :y1="146" :x2="444" :y2="194" color="#a5b4fc" />
<ScArrow :x1="506" :y1="82" :x2="715" :y2="74" color="#f4c14a" />
<ScArrow :x1="506" :y1="184" :x2="715" :y2="86" color="#f4c14a" dashed />
<ScArrow :x1="506" :y1="104" :x2="715" :y2="192" color="#f87171" />
<ScArrow :x1="506" :y1="196" :x2="715" :y2="204" color="#f87171" />

<!-- Fallback overload arrow from Cache to DB -->
<g v-click="2">
<ScArrow :x1="820" :y1="84" :x2="820" :y2="188" color="#f4c14a" :width="2.6" flow label="Fallback load" :lx="46" :ly="4" :labelSize="11.5" />
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.7rem">
<div v-click="1" class="sc-card bad" style="padding: 0.65rem 0.95rem">
<div class="text-sm font-bold" style="color: #fecaca">Direct SPOFs: Load Balancer &amp; Database</div>
<div class="text-xs mt-1" style="color: #e2e8f0">LB fails → healthy app servers unreachable. DB fails → data reads &amp; writes stop.</div>
</div>
<div v-click="2" class="sc-card" style="padding: 0.65rem 0.95rem; border-color: rgba(244,193,74,0.45); background: rgba(244,193,74,0.08)">
<div class="text-sm font-bold gold">Cascading Risk: Cache</div>
<div class="text-xs mt-1" style="color: #e2e8f0">Fallback traffic hits the database directly and can overwhelm it.</div>
</div>
</div>
<div v-click="3" class="sc-card good mt-2" style="padding: 0.6rem 0.95rem">
<div class="text-xs" style="color: #d1fae5"><b style="color: #34d399">Two App Servers:</b> Redundant <b>only if</b> routing, capacity, health checks, and failure isolation actually work.</div>
</div>

<!--
<div dir="rtl">

بیایید یک معماری خیلی رایج رو روی dependency graph بخونیم و ببینیم تفاوت بین یک Direct SPOF و یک Cascading Risk چیه.

از سمت چپ شروع می‌کنیم: کلاینت‌ها به یک Load Balancer وصل می‌شن، بعد دو تا App Server داریم، و پشتشون یک Cache و یک Database.

اینجا دو تا Direct SPOF خیلی واضح داریم: اول Load Balancer. اگر این Load Balancer از کار بیفته، حتی اگر هر دو App Server کاملاً سالم باشن، کاربرا هیچ راهی ندارن بهشون برسن. دوم Database. اگر دیتابیس از کار بیفته، تمام خواندن‌ها و نوشتن‌های وابسته به داده متوقف می‌شن.

اما وضعیت Cache خیلی ظریف‌تره. روی کاغذ ممکنه بگیم Cache فقط برای سرعته و اگر از کار بیفته درخواست‌ها می‌رن سراغ Database، پس SPOF نیست. اما در عمل، وقتی Cache می‌خوابه، حجم عظیمی از fallback load یک‌باره به سمت Database سرازیر می‌شه و ممکنه Database رو از پا دربیاره. به این می‌گیم Cascading Risk یا ریسک خرابی آبشاری.

و حالا به دو تا App Server نگاه کنید. روی کاغذ redundant به نظر می‌رسن، درسته؟ ولی در عمل فقط وقتی واقعاً redundant هستن که مسیریابی یا routing درست کار کنه، سرور باقی‌مونده ظرفیت یا capacity کافی برای تحمل کل ترافیک رو داشته باشه، health checkها خرابی رو تشخیص بدن، و failure isolation برقرار باشه؛ یعنی هر دو به خاطر یک دلیل مشترک با هم نخوابن.

</div>
-->

---
layout: default
class: sc
section: Taxonomy
---

<div class="sc-kicker">Common SPOFs</div>

# SPOFs Hide Beyond Servers

<div class="sc-lead">Request-serving components can look redundant while control-plane, network, or operational dependencies remain single points of failure.</div>

<div class="sc-grid-3 mt-3" style="gap: 0.85rem">
<div v-click="1" class="sc-card" style="padding: 0.85rem 1rem; border-color: rgba(94,234,212,0.4)">
<div class="text-xs uppercase tracking-widest teal font-bold">Traffic</div>
<div class="sc-card-title mt-1" style="font-size: 1.05rem">Entry &amp; Routing</div>
<div class="sc-card-sub" style="font-size: 0.9rem">Load Balancer · Ingress · DNS provider</div>
</div>

<div v-click="1" class="sc-card" style="padding: 0.85rem 1rem; border-color: rgba(165,180,252,0.4)">
<div class="text-xs uppercase tracking-widest font-bold" style="color: #a5b4fc">Compute</div>
<div class="sc-card-title mt-1" style="font-size: 1.05rem">Execution Layer</div>
<div class="sc-card-sub" style="font-size: 0.9rem">App instance · Availability Zone</div>
</div>

<div v-click="2" class="sc-card" style="padding: 0.85rem 1rem; border-color: rgba(244,193,74,0.4)">
<div class="text-xs uppercase tracking-widest gold font-bold">Data &amp; Storage</div>
<div class="sc-card-title mt-1" style="font-size: 1.05rem">Stateful Tier</div>
<div class="sc-card-sub" style="font-size: 0.9rem">Database primary · Bucket · Volume · Metadata server</div>
</div>

<div v-click="2" class="sc-card" style="padding: 0.85rem 1rem; border-color: rgba(216,180,254,0.4)">
<div class="text-xs uppercase tracking-widest font-bold" style="color: #d8b4fe">Messaging &amp; Config</div>
<div class="sc-card-title mt-1" style="font-size: 1.05rem">Coordination</div>
<div class="sc-card-sub" style="font-size: 0.9rem">Broker · Queue · Config service · Feature flags</div>
</div>

<div v-click="3" class="sc-card" style="padding: 0.85rem 1rem; border-color: rgba(251,146,60,0.4)">
<div class="text-xs uppercase tracking-widest font-bold" style="color: #fb923c">Network &amp; Secrets</div>
<div class="sc-card-title mt-1" style="font-size: 1.05rem">Connectivity &amp; Trust</div>
<div class="sc-card-sub" style="font-size: 0.9rem">NAT · Route · Firewall · Private link · Secrets manager</div>
</div>

<div v-click="3" class="sc-card bad" style="padding: 0.85rem 1rem">
<div class="text-xs uppercase tracking-widest font-bold" style="color: #fecaca">Operations</div>
<div class="sc-card-title mt-1" style="font-size: 1.05rem">People &amp; Processes</div>
<div class="sc-card-sub" style="font-size: 0.9rem; color: #e2e8f0">Deployment pipeline · Account · Runbook · Single expert</div>
</div>
</div>

<!--
<div dir="rtl">

یکی از اشتباهات رایج اینه که وقتی دنبال SPOF می‌گردیم، فقط لایه‌ی app server و دیتابیس رو نگاه می‌کنیم. در حالی که SPOFها اغلب پشت لایه‌های دیگه پنهان می‌شن. بیایید شش دسته‌ی اصلی از SPOFهای رایج رو ببینیم:

دسته‌ی اول، لایه‌ی Traffic: یک Load Balancer، یک ingress، یا حتی DNS provider تکی.
دسته‌ی دوم، لایه‌ی Compute: یک app instance تکی، یا اینکه کل سرویس‌هاتون فقط توی یک Availability Zone باشن.
دسته‌ی سوم، Data & storage: یک Database primary، یک bucket یا volume، یا یک metadata server.
دسته‌ی چهارم، Messaging & configuration: یک broker یا queue، یک config service، یا سرویس feature flags. اگر سرویس feature flags بخوابه و کد ندونه چه رفتاری نشون بده، کل جریان می‌تونه متوقف بشه.
دسته‌ی پنجم، Network & secrets: مواردی مثل NAT، route، firewall، private link و secrets manager.
و دسته‌ی ششم که خیلی وقت‌ها نادیده گرفته می‌شه: Operations. یک deployment pipeline که بدون اون نمی‌تونید fix بدید، یک اکانت کلود تکی، یک Runbook ناقص یا ناموجود، یا یک متخصص تکی توی تیم که فقط اون بلده سیستم رو برگردونه.

نکته‌ی کلیدی اینه: ممکنه کامپوننت‌هایی که مستقیم ترافیک کاربر رو جواب می‌دن کاملاً redundant باشن، اما یک وابستگی توی control plane، شبکه، تنظیمات یا عملیات، SPOF واقعی سیستم باشه.

</div>
-->

---
layout: default
class: sc
section: Taxonomy
---

<div class="sc-kicker">SPOFs in AI and ML Systems</div>

# AI/ML Dependency Risks

<svg viewBox="0 0 920 225" class="sc-svg mt-1">
<ScGlyph kind="user" :x="62" :y="108" :scale="0.76" label="Client" :labelSize="13" />

<!-- Model Gateway -->
<rect x="148" y="54" width="136" height="110" rx="14" fill="rgba(248,113,113,0.09)" stroke="#f87171" stroke-width="2" />
<ScGlyph kind="lb" :x="216" :y="104" :scale="0.78" state="hot" label="Model Gateway" sub="No regional failover" :labelSize="12" />

<!-- Quota / Policy Service -->
<rect x="334" y="10" width="212" height="62" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.8" />
<text x="440" y="36" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Central Quota / Policy Service</text>
<text x="440" y="55" text-anchor="middle" fill="#cbd5e1" style="font-size: 11.5px">No fallback (may fail-closed)</text>

<!-- Model Serving -->
<ScGlyph kind="app" :x="440" :y="138" :scale="0.82" label="Inference Service" :labelSize="12.5" />

<!-- Shared Dependencies -->
<rect x="630" y="10" width="276" height="58" rx="12" fill="rgba(248,113,113,0.09)" stroke="#f87171" stroke-width="1.8" />
<text x="768" y="34" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="700">Shared Vector Database</text>
<text x="768" y="52" text-anchor="middle" fill="#cbd5e1" style="font-size: 11.5px">Retrieval path blocks if unavailable</text>

<rect x="630" y="82" width="276" height="58" rx="12" fill="rgba(248,113,113,0.09)" stroke="#f87171" stroke-width="1.8" />
<text x="768" y="106" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="700">Embedding / Feature Store</text>
<text x="768" y="124" text-anchor="middle" fill="#cbd5e1" style="font-size: 11.5px">Required at serving time</text>

<rect x="630" y="154" width="276" height="58" rx="12" fill="rgba(248,113,113,0.09)" stroke="#f87171" stroke-width="1.8" />
<text x="768" y="178" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="700">Single Queue for Batch Inference</text>
<text x="768" y="196" text-anchor="middle" fill="#cbd5e1" style="font-size: 11.5px">Stalls asynchronous workloads</text>

<!-- Arrows -->
<ScArrow :x1="90" :y1="108" :x2="146" :y2="108" color="#5eead4" flow />
<ScArrow :x1="286" :y1="108" :x2="408" :y2="132" color="#a5b4fc" />
<ScArrow :x1="440" :y1="108" :x2="440" :y2="74" color="#f4c14a" both :head="8" />
<ScArrow :x1="472" :y1="126" :x2="626" :y2="42" color="#f87171" />
<ScArrow :x1="472" :y1="138" :x2="626" :y2="112" color="#f87171" />
<ScArrow :x1="472" :y1="150" :x2="626" :y2="184" color="#f87171" />
</svg>

<div v-click="1" class="sc-card mt-3" style="padding: 0.8rem 1.15rem; border-color: rgba(244,193,74,0.48); background: rgba(244,193,74,0.08)">
<div class="text-xs uppercase tracking-widest gold font-bold">Intentional Fail-Closed</div>
<div class="mt-1 text-base" style="color: var(--sc-ink)">
<b>Fail-closed behavior can be intentional for safety</b> — rejecting high-risk requests when a policy service is unavailable can be the right choice, as long as it is <b>explicitly documented</b>.
</div>
</div>

<!--
<div dir="rtl">

توی سیستم‌های AI و ML هم دقیقاً همین الگو تکرار می‌شه، با این تفاوت که وابستگی‌های مشترک خیلی خاصی دارن که راحت تبدیل به SPOF می‌شن.

به این جریان model serving نگاه کنید:
اول، یک Model Gateway بدون regional failover؛ اگر اون gateway یا منطقه‌اش دچار مشکل بشه، کل دسترسی به مدل قطع می‌شه.
دوم، یک Shared Vector Database که چند سرویس یا کل مسیر retrieval بهش وابسته‌ست.
سوم، یک سرویس embedding یا feature store که موقع serving الزامی‌ه؛ بدون اون، مدل اصلاً ورودی لازم رو نمی‌گیره.
چهارم، یک queue تکی برای batch inference که اگر متوقف بشه، کل پردازش‌های دسته‌ای متوقف می‌شن.
و پنجم، یک سرویس مرکزی quota یا policy بدون fallback.

اما اینجا یک نکته‌ی بسیار مهم وجود داره: توی سیستم‌های حساس، اگر یک policy service در دسترس نباشه، رد کردن درخواست‌های پرریسک — یعنی رفتار fail-closed — می‌تونه کاملاً عمدی و برای ایمنی تصمیم درستی باشه. مهم اینه که این رفتار مخفی و تصادفی نباشه، بلکه آگاهانه انتخاب و به‌صورت شفاف مستند شده باشه.

</div>
-->

---
layout: default
class: sc
section: Identification
---

<div class="sc-kicker">Identify SPOFs: Map User Flows</div>

# Start With Critical User Flows

<div class="sc-chips mt-1">
<span class="sc-chip teal" style="font-size: 0.9rem">Sign-in</span>
<span class="sc-chip gold" style="font-size: 0.9rem">Checkout</span>
<span class="sc-chip teal" style="font-size: 0.9rem">Payment</span>
<span class="sc-chip" style="font-size: 0.9rem">Search</span>
<span class="sc-chip" style="font-size: 0.9rem">Upload</span>
<span class="sc-chip" style="font-size: 0.9rem">Inference</span>
<span class="sc-chip bad" style="font-size: 0.9rem">Rollback</span>
</div>

<div class="text-xs uppercase tracking-widest muted font-bold mt-4 mb-1">Example Expanded Flow: Checkout Request Path</div>

<svg viewBox="0 0 920 148" class="sc-svg">
<g v-click="1">
<rect x="6" y="34" width="110" height="72" rx="12" fill="rgba(21,35,56,0.92)" stroke="#5eead4" stroke-width="1.8" />
<text x="61" y="66" text-anchor="middle" fill="#eaf0f8" style="font-size: 13.5px" font-weight="700">DNS &amp;</text>
<text x="61" y="84" text-anchor="middle" fill="#99f6e4" style="font-size: 12.5px" font-weight="600">Network Path</text>

<ScArrow :x1="120" :y1="70" :x2="152" :y2="70" color="#5eead4" />

<rect x="156" y="34" width="114" height="72" rx="12" fill="rgba(21,35,56,0.92)" stroke="#5eead4" stroke-width="1.8" />
<text x="213" y="66" text-anchor="middle" fill="#eaf0f8" style="font-size: 13.5px" font-weight="700">Load</text>
<text x="213" y="84" text-anchor="middle" fill="#99f6e4" style="font-size: 12.5px" font-weight="600">Balancer</text>

<ScArrow :x1="274" :y1="70" :x2="306" :y2="70" color="#a5b4fc" />

<rect x="310" y="34" width="122" height="72" rx="12" fill="rgba(21,35,56,0.92)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="371" y="66" text-anchor="middle" fill="#eaf0f8" style="font-size: 13.5px" font-weight="700">Checkout</text>
<text x="371" y="84" text-anchor="middle" fill="#c7d2fe" style="font-size: 12.5px" font-weight="600">Service</text>
</g>

<g v-click="2">
<ScArrow :x1="436" :y1="52" :x2="486" :y2="34" color="#f4c14a" />
<ScArrow :x1="436" :y1="70" :x2="486" :y2="70" color="#f4c14a" />
<ScArrow :x1="436" :y1="88" :x2="486" :y2="108" color="#d8b4fe" />

<rect x="490" y="6" width="180" height="40" rx="10" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.6" />
<text x="580" y="31" text-anchor="middle" fill="#fde68a" style="font-size: 12.5px" font-weight="700">Database &amp; Queues</text>

<rect x="490" y="52" width="180" height="40" rx="10" fill="rgba(251,146,60,0.1)" stroke="#fb923c" stroke-width="1.6" />
<text x="580" y="77" text-anchor="middle" fill="#fed7aa" style="font-size: 12.5px" font-weight="700">Secrets &amp; Control Plane</text>

<rect x="490" y="98" width="180" height="40" rx="10" fill="rgba(216,180,254,0.1)" stroke="#d8b4fe" stroke-width="1.6" />
<text x="580" y="123" text-anchor="middle" fill="#e9d5ff" style="font-size: 12.5px" font-weight="700">Third-Party APIs</text>

<ScArrow :x1="674" :y1="70" :x2="718" :y2="70" color="#f87171" />

<rect x="722" y="24" width="190" height="94" rx="14" fill="rgba(248,113,113,0.12)" stroke="#f87171" stroke-width="2" />
<text x="817" y="56" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="800" letter-spacing="0.8">THE KEY QUESTION</text>
<text x="817" y="79" text-anchor="middle" fill="#eaf0f8" style="font-size: 13.5px" font-weight="700">If this dependency fails,</text>
<text x="817" y="99" text-anchor="middle" fill="#eaf0f8" style="font-size: 13.5px" font-weight="700">what happens to this flow?</text>
</g>
</svg>

<div v-click="3" class="sc-card mt-3" style="padding: 0.75rem 1.1rem">
<div class="text-sm" style="color: #d5e0ee">
For each critical flow, list <b>every dependency</b> in the request path — services, databases, queues, secrets, DNS, network paths, third-party APIs, and control-plane services.
</div>
</div>

<!--
<div dir="rtl">

حالا سؤال عملی اینه: چطور SPOFهای یک سیستم واقعی رو پیدا کنیم؟

یک تحلیل خوب SPOF از نگاه کردن به نمودار سرورها شروع نمی‌شه؛ از فهرست کردن جریان‌های حیاتی کاربر یا critical user flows شروع می‌شه. جریان‌هایی مثل Sign-in، Checkout، Payment، Search، Upload، Inference، و حتی Rollback.

برای هر کدوم از این جریان‌ها، باید تک‌تک وابستگی‌هایی که توی مسیر درخواست قرار دارن رو لیست کنید. نه فقط سرویس‌ها و دیتابیس‌ها، بلکه queueها، secrets، DNS، مسیرهای شبکه، third-party APIها و سرویس‌های control-plane.

بعد برای هر وابستگی روی این زنجیره، یک سؤال ساده ولی بسیار قوی بپرسید: «اگر همین الان این dependency از کار بیفته، چه اتفاقی برای این جریان می‌افته؟» جواب این سؤال خیلی سریع بهتون نشون می‌ده کجاها واقعاً نقطه‌ی شکست تکی دارید و کجاها مسیر جایگزین کار می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Identification
---

<div class="sc-kicker">Runtime and Recovery Dependencies</div>

# Two Dependency Graphs

<div class="sc-grid-2 mt-2" style="gap: 1rem">
<div class="sc-card" style="padding: 0.9rem 1.1rem; border-color: rgba(94,234,212,0.4)">
<div class="flex items-center justify-between">
<span class="sc-chip teal" style="font-size: 0.85rem; padding: 0.2rem 0.7rem">Runtime Graph</span>
<span class="text-xs muted">Serving live traffic</span>
</div>
<div class="text-sm mt-2" style="color: #d5e0ee">What is needed to <b>serve traffic</b> right now?</div>
<svg viewBox="0 0 400 135" class="sc-svg mt-2">
<ScGlyph kind="user" :x="44" :y="64" :scale="0.65" label="Traffic" :labelSize="12" />
<ScGlyph kind="app" :x="168" :y="64" :scale="0.7" label="Running App" sub="Cached secrets" :labelSize="12" />
<ScGlyph kind="db" :x="316" :y="64" :scale="0.7" label="Primary DB" :labelSize="12" />
<ScArrow :x1="70" :y1="64" :x2="140" :y2="64" color="#5eead4" flow />
<ScArrow :x1="196" :y1="64" :x2="288" :y2="64" color="#34d399" flow />
</svg>
</div>

<div v-click="1" class="sc-card bad" style="padding: 0.9rem 1.1rem">
<div class="flex items-center justify-between">
<span class="sc-chip bad" style="font-size: 0.85rem; padding: 0.2rem 0.7rem">Recovery Graph</span>
<span class="text-xs" style="color: #fca5a5">Repairing after failure</span>
</div>
<div class="text-sm mt-2" style="color: #e2e8f0">What is needed to <b>repair and recover</b> the system?</div>
<svg viewBox="0 0 400 135" class="sc-svg mt-2">
<rect x="10" y="18" width="112" height="50" rx="10" fill="rgba(248,113,113,0.16)" stroke="#f87171" stroke-width="1.8" />
<text x="66" y="40" text-anchor="middle" fill="#fecaca" style="font-size: 11.5px" font-weight="700">Secrets Manager</text>
<text x="66" y="56" text-anchor="middle" fill="#fca5a5" style="font-size: 10.5px">Needed on restart</text>

<rect x="142" y="18" width="116" height="50" rx="10" fill="rgba(248,113,113,0.16)" stroke="#f87171" stroke-width="1.8" />
<text x="200" y="40" text-anchor="middle" fill="#fecaca" style="font-size: 11.5px" font-weight="700">Manual DB Failover</text>
<text x="200" y="56" text-anchor="middle" fill="#fca5a5" style="font-size: 10.5px">Single operator</text>

<rect x="278" y="18" width="112" height="50" rx="10" fill="rgba(248,113,113,0.16)" stroke="#f87171" stroke-width="1.8" />
<text x="334" y="40" text-anchor="middle" fill="#fecaca" style="font-size: 11.5px" font-weight="700">DNS Failover</text>
<text x="334" y="56" text-anchor="middle" fill="#fca5a5" style="font-size: 10.5px">&amp; Restore Perms</text>

<rect x="44" y="92" width="312" height="32" rx="8" fill="rgba(7,16,24,0.65)" stroke="#f87171" stroke-width="1.2" />
<text x="200" y="112" text-anchor="middle" fill="#fecaca" style="font-size: 11.5px" font-weight="600">Traffic may still flow while recovery is completely blocked</text>
</svg>
</div>
</div>

<div v-click="2" class="sc-card mt-3" style="padding: 0.75rem 1.15rem; border-color: rgba(244,193,74,0.45); background: rgba(244,193,74,0.08)">
<div class="text-sm" style="color: var(--sc-ink)">
<b class="gold">Hidden Recovery SPOFs:</b> Secrets Manager · Manual DB Failover · DNS Failover · Restore Permissions
</div>
</div>

<!--
<div dir="rtl">

اینجا به یکی از مهم‌ترین تفکیک‌ها توی تحلیل SPOF می‌رسیم: ما در واقع یک dependency graph نداریم؛ دو تا داریم!

اول، Runtime Graph: یعنی چیزهایی که الان برای سرویس دادن به ترافیک زنده لازم‌ان.
دوم، Recovery Graph: یعنی چیزهایی که وقتی یک مشکل پیش اومد، برای تعمیر و بازیابی سیستم بهشون نیاز داریم.

خیلی وقت‌ها سرویس همچنان داره به ترافیک جواب می‌ده و از بیرون همه چیز سالم به نظر می‌رسه، اما مسیر بازیابی کاملاً قفل شده! بذارید دو تا مثال دقیق بزنیم:
فرض کنید App شما کلیدها و secretها رو توی حافظه کش کرده و الان داره ترافیک رو جواب می‌ده، ولی Secrets Manager از کار افتاده. به محض اینکه یک instance بخواد restart بشه یا deploy جدید بیاد بالا، نمی‌تونه استارت بخوره و بازیابی قفل می‌شه.
یا فرض کنید یک failover دستی دیتابیس دارید که فقط یک نفر توی تیم دسترسی یا دانش انجامش رو داره، یا برای بازیابی بکاپ، دسترسی‌های restore یا تغییر DNS failover در دسترس نیست.

پس همیشه هم Runtime Graph رو بررسی کنید و هم Recovery Graph رو؛ چون SPOFهای مسیر بازیابی معمولاً درست در بدترین لحظه خودشون رو نشون می‌دن.

</div>
-->

---
layout: default
class: sc
section: Identification
---

<div class="sc-kicker">Shared Fate and Failure Reviews</div>

# Test Whether Redundancy Is Real

<div class="sc-grid-2 mt-2" style="gap: 1rem; align-items: stretch">
<div class="sc-card" style="padding: 0.85rem 1rem">
<div class="text-xs uppercase tracking-widest gold font-bold">Shared Fate Illusion</div>
<svg viewBox="0 0 410 230" class="sc-svg mt-2">
<ScGlyph kind="app" :x="110" :y="48" :scale="0.76" label="Instance A" :labelSize="12.5" />
<ScGlyph kind="app" :x="300" :y="48" :scale="0.76" label="Instance B" :labelSize="12.5" />

<ScArrow :x1="126" :y1="96" :x2="188" :y2="146" color="#f87171" :width="2.4" />
<ScArrow :x1="284" :y1="96" :x2="222" :y2="146" color="#f87171" :width="2.4" />

<rect x="46" y="148" width="318" height="72" rx="14" fill="rgba(248,113,113,0.14)" stroke="#f87171" stroke-width="2.2" />
<text x="205" y="176" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">ONE SHARED FAILURE SOURCE</text>
<text x="205" y="198" text-anchor="middle" fill="#e2e8f0" style="font-size: 11.5px">Same zone · DNS record · network path · control plane</text>
<text x="205" y="213" text-anchor="middle" fill="#cbd5e1" style="font-size: 11px">Same DB · queue partition · account · backup location</text>
</svg>
</div>

<div v-click="1" class="sc-card" style="padding: 0.9rem 1.1rem">
<div class="text-xs uppercase tracking-widest teal font-bold">Failure Review Questions</div>
<div class="text-xs muted mt-1">Ask of every dependency — not just "what if it crashes?":</div>
<div class="grid grid-cols-2 gap-2 mt-3">
<div class="p-2.5 rounded-xl" style="background: rgba(244,193,74,0.1); border: 1px solid rgba(244,193,74,0.35)">
<div class="text-sm font-bold gold">Slow?</div>
<div class="text-xs muted">Hangs threads &amp; connections</div>
</div>
<div class="p-2.5 rounded-xl" style="background: rgba(248,113,113,0.09); border: 1px solid rgba(248,113,113,0.3)">
<div class="text-sm font-bold" style="color: #fecaca">Errors?</div>
<div class="text-xs muted">Returning 5xx / exceptions</div>
</div>
<div class="p-2.5 rounded-xl" style="background: rgba(248,113,113,0.09); border: 1px solid rgba(248,113,113,0.3)">
<div class="text-sm font-bold" style="color: #fecaca">Bad data?</div>
<div class="text-xs muted">Corrupt or wrong responses</div>
</div>
<div class="p-2.5 rounded-xl" style="background: rgba(248,113,113,0.09); border: 1px solid rgba(248,113,113,0.3)">
<div class="text-sm font-bold" style="color: #fecaca">Unreachable?</div>
<div class="text-xs muted">Network partition or drop</div>
</div>
<div class="p-2.5 rounded-xl" style="background: rgba(216,180,254,0.09); border: 1px solid rgba(216,180,254,0.3)">
<div class="text-sm font-bold" style="color: #e9d5ff">Stale recovery state?</div>
<div class="text-xs muted">Outdated standby or backup</div>
</div>
<div class="p-2.5 rounded-xl" style="background: rgba(94,234,212,0.09); border: 1px solid rgba(94,234,212,0.3)">
<div class="text-sm font-bold teal">Reduced capacity?</div>
<div class="text-xs muted">After failover under load</div>
</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

Redundancy فقط وقتی کمک می‌کنه که خرابی‌ها به اندازه‌ی کافی از هم مستقل باشن. به این موضوع می‌گیم Shared Fate یا سرنوشت مشترک.

توی دیاگرام سمت چپ، دو تا کامپوننت ظاهراً redundant می‌بینیم: Instance A و Instance B. اما هر دو به یک منبع خرابی مشترک وصل‌ان. این منبع مشترک می‌تونه یک Availability Zone مشترک باشه، یک رکورد DNS مشترک، یک مسیر شبکه یا global control plane مشترک، یا یک دیتابیس، queue partition، اکانت کلود، یا حتی محل ذخیره‌ی backup مشترک. اگر اون نقطه‌ی مشترک بخوابه، هر دو با هم می‌خوابن و redundancy شما فقط روی کاغذ بوده.

توی مرور خرابی‌ها یا failure reviews، نباید فقط به رفتار مورد انتظار روی دیاگرام اعتماد کنیم و نباید فقط بپرسیم «اگر کرش کرد چی می‌شه؟». برای هر dependency باید این شش تا سؤال رو بپرسیم:
اگر کند شد چی؟ — که dependencyهای کند به‌طور ویژه خطرناک‌ان، چون منابع و threadها رو معطل و قفل می‌کنن.
اگر خطا برگردوند چی؟ اگر داده‌ی خراب برگردوند چی؟ اگر غیرقابل دسترس شد چی؟ اگر وضعیت بازیابی قدیمی و stale بود چی؟ و بعد از failover، آیا ظرفیت باقی‌مونده کفاف ترافیک رو می‌ده؟

</div>
-->

---
layout: default
class: sc
section: Verification
---

<div class="sc-kicker">Test the Assumptions</div>

# Controlled Failure Tests

<div class="sc-grid-2 mt-2" style="gap: 1rem; align-items: stretch">
<div class="sc-card" style="padding: 0.9rem 1.05rem">
<div class="text-xs uppercase tracking-widest teal font-bold">Failure Test Ladder</div>
<svg viewBox="0 0 415 225" class="sc-svg mt-2">
<!-- Step 1: Start Small -->
<rect x="12" y="138" width="185" height="78" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="2" />
<text x="26" y="160" fill="#a7f3d0" style="font-size: 12px" font-weight="800" letter-spacing="0.8">1. START SMALL</text>
<text x="26" y="180" fill="#eaf0f8" style="font-size: 11.5px">• Kill one app instance</text>
<text x="26" y="196" fill="#eaf0f8" style="font-size: 11.5px">• Disable a cache node</text>
<text x="26" y="210" fill="#cbd5e1" style="font-size: 11px">• Block replica / rebalance</text>

<!-- Step 2: Broader Scenarios -->
<g v-click="1">
<ScArrow :x1="199" :y1="148" :x2="226" :y2="108" color="#f4c14a" :width="2.4" />
<rect x="210" y="16" width="194" height="94" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2" />
<text x="224" y="38" fill="#fde68a" style="font-size: 12px" font-weight="800" letter-spacing="0.8">2. BROADER FAILURES</text>
<text x="224" y="58" fill="#eaf0f8" style="font-size: 11.5px">• Zone failure</text>
<text x="224" y="74" fill="#eaf0f8" style="font-size: 11.5px">• DNS failure</text>
<text x="224" y="90" fill="#eaf0f8" style="font-size: 11.5px">• Backup restore</text>
<text x="224" y="105" fill="#eaf0f8" style="font-size: 11.5px">• Regional failover</text>
</g>
</svg>
</div>

<div class="flex flex-col gap-3">
<div v-click="2" class="sc-card" style="padding: 0.9rem 1.1rem">
<div class="text-xs uppercase tracking-widest gold font-bold">Discipline First</div>
<div class="sc-card-title mt-1" style="font-size: 1.15rem">Use Explicit Hypotheses</div>
<div class="sc-card-sub" style="font-size: 0.95rem">
Avoid random tests with no expected outcome. Define the exact failure, measurable thresholds, and abort criteria before running the test.
</div>
</div>

<div v-click="3" class="sc-card good" style="padding: 0.95rem 1.1rem">
<div class="text-xs uppercase tracking-widest font-bold" style="color: #a7f3d0">Example Targeted Hypothesis</div>
<div class="sc-mono mt-2 p-3 rounded-xl text-sm font-bold leading-relaxed" style="background: rgba(7,16,24,0.65); color: #eaf0f8; border: 1px solid rgba(52,211,153,0.35)">
Cache A fails →<br/>
<span class="teal">checkout latency &lt; 300 ms</span><br/>
and <span class="gold">DB CPU &lt; 70%</span>
</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

فقط فکر کردن به خرابی‌ها کافی نیست؛ باید فرضیه‌هامون رو با تست‌های کنترل‌شده‌ی خرابی یا controlled failure tests بسنجیم تا ببینیم سیستم در عمل چه رفتاری نشون می‌ده، نه روی کاغذ.

مسیر درست مثل یک نردبانه: اول از تست‌های کوچک و کم‌ریسک شروع کنید. یک app instance رو خاموش کنید، یک نود cache رو غیرفعال کنید، یک replica رو مسدود کنید، یا rebalance شدن consumerها رو تست کنید.

وقتی روی این سطح مطمئن شدید، برید سراغ سناریوهای بزرگ‌تر: خرابی یک Availability Zone، خرابی DNS، تست واقعی backup restore، و regional failover.

یک قانون طلایی اینجا وجود داره: هرگز تست تصادفی و بدون نتیجه‌ی مورد انتظار اجرا نکنید! همیشه با یک فرضیه‌ی دقیق و قابل اندازه‌گیری وارد تست بشید. مثلاً این فرضیه‌ی هدفمند: «اگر Cache A از کار بیفته، انتظار داریم checkout latency زیر ۳۰۰ میلی‌ثانیه بمونه و CPU دیتابیس از ۷۰ درصد بالاتر نره.» اگر توی تست واقعی دیدید CPU دیتابیس رفت روی ۹۵ درصد، همین الان یک ریسک آبشاری واقعی رو قبل از کاربرهاتون کشف کردید.

</div>
-->

---
layout: default
class: sc
section: Mitigation
---

<div class="sc-kicker">Redundancy and Load Balancing</div>

# Redundancy That Can Take Over

<div class="sc-grid-2 mt-2" style="gap: 1rem">
<div class="sc-card good" style="padding: 0.85rem 1rem">
<div class="flex items-center justify-between">
<span class="sc-chip good" style="font-size: 0.85rem; padding: 0.2rem 0.7rem">Active-Active</span>
<span class="text-xs" style="color: #a7f3d0">Serve traffic together</span>
</div>
<svg viewBox="0 0 400 135" class="sc-svg mt-2">
<ScGlyph kind="lb" :x="68" :y="68" :scale="0.76" label="Redundant LB" :labelSize="11.5" />
<ScGlyph kind="app" :x="275" :y="34" :scale="0.65" label="Node A (Active)" :labelSize="11.5" labelPos="above" />
<ScGlyph kind="app" :x="275" :y="102" :scale="0.65" label="Node B (Active)" :labelSize="11.5" />
<ScArrow :x1="96" :y1="58" :x2="246" :y2="36" color="#34d399" flow label="50%" :ly="-8" :labelSize="11" />
<ScArrow :x1="96" :y1="78" :x2="246" :y2="100" color="#34d399" flow label="50%" :ly="16" :labelSize="11" />
</svg>
</div>

<div v-click="1" class="sc-card" style="padding: 0.85rem 1rem; border-color: rgba(244,193,74,0.4)">
<div class="flex items-center justify-between">
<span class="sc-chip gold" style="font-size: 0.85rem; padding: 0.2rem 0.7rem">Active-Passive</span>
<span class="text-xs gold">Standby takes over</span>
</div>
<svg viewBox="0 0 400 135" class="sc-svg mt-2">
<ScGlyph kind="lb" :x="68" :y="68" :scale="0.76" label="Redundant LB" :labelSize="11.5" />
<ScGlyph kind="app" :x="275" :y="34" :scale="0.65" label="Primary (Active)" :labelSize="11.5" labelPos="above" />
<ScGlyph kind="app" :x="275" :y="102" :scale="0.65" state="dim" dashed label="Standby (Passive)" :labelSize="11.5" />
<ScArrow :x1="96" :y1="58" :x2="246" :y2="36" color="#5eead4" flow label="100%" :ly="-8" :labelSize="11" />
<ScArrow :x1="96" :y1="78" :x2="246" :y2="100" color="#f4c14a" dashed label="On failover" :ly="16" :labelSize="11" />
</svg>
</div>
</div>

<div v-click="2" class="sc-grid-2 mt-3" style="gap: 0.85rem">
<div class="sc-card" style="padding: 0.75rem 1rem">
<div class="text-xs uppercase tracking-widest teal font-bold">Readiness Health Checks</div>
<div class="text-sm mt-1" style="color: #d5e0ee">Test <b>readiness</b> to serve real work — not just process liveness.</div>
</div>
<div class="sc-card" style="padding: 0.75rem 1rem">
<div class="text-xs uppercase tracking-widest gold font-bold">Safe Traffic Transitions</div>
<div class="text-sm mt-1" style="color: #d5e0ee"><b>Drain</b> in-flight requests, <b>shed load</b> before collapse, and keep config recoverable.</div>
</div>
</div>

<!--
<div dir="rtl">

حالا بریم سراغ تکنیک‌های کاهش ریسک SPOF. اولی Redundancy و Load Balancing هست، اما نه هر نوع redundancy، بلکه redundancyای که واقعاً بتونه کار رو تحویل بگیره.

دو الگوی اصلی داریم:
اول، Active-Active: همه‌ی کامپوننت‌ها هم‌زمان ترافیک رو جواب می‌دن. این الگو معمولاً failover سریع‌تر و ظرفیت فعال بیشتری می‌ده، چون هر دو نود همین الان دارن کار می‌کنن.
دوم، Active-Passive: یک نود اصلی ترافیک رو می‌گیره و یک standby منتظر می‌مونه تا در صورت خرابی جایگزین بشه. درک و مدیریت Active-Passive ساده‌تره، اما یک ریسک بزرگ داره: اگر مرتب تمرین و تست نشه، ممکنه روز حادثه متوجه بشید standby اصلاً آماده نیست!

و یادتون باشه: خود Load Balancer هم نباید SPOF بشه؛ یعنی زیرساخت Load Balancer هم باید redundant باشه.

برای اینکه این جابه‌جایی تمیز انجام بشه، به سه چیز دیگه هم نیاز داریم:
health checkها باید readiness یعنی آمادگی واقعی برای سرویس‌دهی رو بسنجن، نه فقط زنده بودن پروسس رو.
موقع خروج یک نود باید درخواست‌های در حال اجرا رو drain کنیم، قبل از فروپاشی load shedding انجام بدیم، و تنظیمات Load Balancer رو هم قابل بازیابی نگه داریم.

</div>
-->

---
layout: default
class: sc
section: Mitigation
---

<div class="sc-kicker">Replication Is Not Backup</div>

# Protect Data and Prove Recovery

<svg viewBox="0 0 920 175" class="sc-svg mt-1">
<!-- Replication group -->
<rect x="8" y="8" width="548" height="158" rx="14" fill="rgba(21,35,56,0.75)" stroke="#2a3f5c" stroke-width="1.6" />
<text x="24" y="30" fill="#5eead4" style="font-size: 11.5px" font-weight="800" letter-spacing="1">REPLICATION (AVAILABILITY &amp; READ SCALE)</text>
<ScGlyph kind="db" :x="84" :y="92" :scale="0.76" label="Primary DB" :labelSize="12" />
<ScGlyph kind="db" :x="290" :y="92" :scale="0.72" label="Sync / Async" sub="Replica" :labelSize="11.5" />
<ScGlyph kind="db" :x="474" :y="92" :scale="0.72" label="Read Replica" sub="May lag" :labelSize="11.5" />
<ScArrow :x1="114" :y1="92" :x2="260" :y2="92" color="#f4c14a" flow label="Changes copy" :ly="-10" :labelSize="11" />
<ScArrow :x1="320" :y1="92" :x2="444" :y2="92" color="#5eead4" dashed label="Lag" :ly="-10" :labelSize="11" />

<!-- Backup group -->
<g v-click="2">
<rect x="580" y="8" width="332" height="158" rx="14" fill="rgba(52,211,153,0.08)" stroke="#34d399" stroke-width="2" />
<text x="596" y="30" fill="#a7f3d0" style="font-size: 11.5px" font-weight="800" letter-spacing="1">SEPARATE BACKUP &amp; RESTORE</text>
<ScGlyph kind="storage" :x="668" :y="92" :scale="0.74" label="Isolated Backup" sub="Point-in-time" :labelSize="11.5" />
<ScGlyph kind="db" :x="840" :y="92" :scale="0.72" label="Verified Restore" sub="Tested E2E" :labelSize="11.5" />
<ScArrow :x1="698" :y1="92" :x2="810" :y2="92" color="#34d399" flow label="Restore test" :ly="-10" :labelSize="11" />
</g>
</svg>

<div v-click="1" class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div class="sc-card" style="padding: 0.6rem 0.9rem">
<div class="text-xs font-bold teal">Synchronous vs. Asynchronous</div>
<div class="text-xs mt-1" style="color: #d5e0ee"><b>Sync:</b> waits for replica/quorum (fresher, higher latency). <b>Async:</b> acknowledges first (lower latency, possible loss on failover).</div>
</div>
<div class="sc-card" style="padding: 0.6rem 0.9rem">
<div class="text-xs font-bold gold">Multi-Primary &amp; Read Replicas</div>
<div class="text-xs mt-1" style="color: #d5e0ee"><b>Multi-primary:</b> multiple writers, conflicts must be handled. <b>Read replicas:</b> improve reads &amp; failover options, may lag.</div>
</div>
</div>

<div v-click="3" class="sc-card bad mt-2" style="padding: 0.65rem 1rem">
<div class="text-sm font-bold" style="color: #fecaca">Replication ≠ Backup — Replication copies corruption, deletion, bugs, mistakes, and ransomware too.</div>
</div>

<!--
<div dir="rtl">

توی لایه‌ی داده، چهار الگوی اصلی Replication داریم که هر کدوم trade-off خودشون رو دارن:
Synchronous replication: عملیات commit منتظر می‌مونه تا replica یا quorum داده رو دریافت کنه؛ داده تازه‌تره اما latency بالاتر می‌ره.
Asynchronous replication: اول primary تایید رو می‌فرسته و بعد داده کپی می‌شه؛ latency کمتره اما موقع failover ممکنه بخشی از داده‌های آخر از دست بره.
Multi-primary: چند نویسنده‌ی هم‌زمان داریم که باید conflictها رو مدیریت کنیم.
Read replicas: بار خواندن رو بهتر می‌کنن و گزینه‌ی failover می‌دن، ولی ممکنه lag داشته باشن.

اما یک هشدار حیاتی که نباید هرگز فراموش کنید: Replication جایگزین Backup نیست!
چرا؟ چون Replication هر تغییری رو خیلی سریع روی replicaها هم کپی می‌کنه — از جمله خرابی داده، حذف اشتباه توسط اپراتور، باگ نرم‌افزاری، یا ransomware.

به همین دلیل به یک مسیر جداگانه‌ی Backup و Restore نیاز دارید. و بکاپی که تست نشده، بکاپ نیست؛ باید کل فرآیند restore رو end-to-end تست کنید: از دسترسی‌ها و permissions گرفته تا درستی داده‌های برگشت‌داده شده و زمانی که طول می‌کشه.

</div>
-->

---
layout: default
class: sc
section: Mitigation
---

<div class="sc-kicker">Failure-Domain Isolation</div>

# Separate Shared Failure Domains

<svg viewBox="0 0 920 205" class="sc-svg mt-2">
<!-- Progression boxes -->
<rect x="8" y="54" width="124" height="96" rx="14" fill="rgba(21,35,56,0.92)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="70" y="96" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-weight="700">Processes</text>
<text x="70" y="118" text-anchor="middle" fill="#93a6bd" style="font-size: 11.5px">Smallest scope</text>

<ScArrow :x1="136" :y1="102" :x2="160" :y2="102" color="#5eead4" :head="8" />

<rect x="164" y="54" width="120" height="96" rx="14" fill="rgba(21,35,56,0.92)" stroke="#5eead4" stroke-width="1.8" />
<text x="224" y="96" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-weight="700">Hosts</text>
<text x="224" y="118" text-anchor="middle" fill="#93a6bd" style="font-size: 11.5px">Machine isolation</text>

<ScArrow :x1="288" :y1="102" :x2="312" :y2="102" color="#5eead4" :head="8" />

<rect x="316" y="54" width="120" height="96" rx="14" fill="rgba(21,35,56,0.92)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="376" y="96" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-weight="700">Racks</text>
<text x="376" y="118" text-anchor="middle" fill="#93a6bd" style="font-size: 11.5px">Power &amp; switch</text>

<ScArrow :x1="440" :y1="102" :x2="464" :y2="102" color="#34d399" :head="8" />

<rect x="468" y="34" width="144" height="136" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2.4" />
<text x="540" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size: 10.5px" font-weight="800" letter-spacing="0.8">FIRST BIG STEP</text>
<text x="540" y="98" text-anchor="middle" fill="#eaf0f8" style="font-size: 15.5px" font-weight="700">Availability</text>
<text x="540" y="118" text-anchor="middle" fill="#eaf0f8" style="font-size: 15.5px" font-weight="700">Zones</text>
<text x="540" y="144" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px">Multi-AZ baseline</text>

<ScArrow :x1="616" :y1="102" :x2="640" :y2="102" color="#f4c14a" :head="8" />

<rect x="644" y="46" width="124" height="112" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2" />
<text x="706" y="96" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-weight="700">Regions</text>
<text x="706" y="118" text-anchor="middle" fill="#fde68a" style="font-size: 11px">Global / DR</text>

<ScArrow :x1="772" :y1="102" :x2="796" :y2="102" color="#fb923c" :head="8" />

<rect x="800" y="46" width="112" height="112" rx="14" fill="rgba(251,146,60,0.1)" stroke="#fb923c" stroke-width="2" />
<text x="856" y="92" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Cloud</text>
<text x="856" y="112" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Accounts</text>
<text x="856" y="132" text-anchor="middle" fill="#fed7aa" style="font-size: 10.5px">Blast radius</text>
</svg>

<div class="sc-grid-3 mt-3" style="gap: 0.85rem">
<div v-click="1" class="sc-card good" style="padding: 0.75rem 1rem">
<div class="text-xs uppercase tracking-widest font-bold" style="color: #a7f3d0">Multi-AZ</div>
<div class="text-sm mt-1" style="color: #e2e8f0">A sensible first step for many production systems.</div>
</div>
<div v-click="2" class="sc-card" style="padding: 0.75rem 1rem; border-color: rgba(244,193,74,0.4)">
<div class="text-xs uppercase tracking-widest gold font-bold">Multi-Region</div>
<div class="text-sm mt-1" style="color: #e2e8f0">For regional recovery or low-latency global access.</div>
</div>
<div v-click="3" class="sc-card" style="padding: 0.75rem 1rem; border-color: rgba(251,146,60,0.4)">
<div class="text-xs uppercase tracking-widest font-bold" style="color: #fb923c">Multi-Provider</div>
<div class="text-sm mt-1" style="color: #e2e8f0">Only when the business case justifies the complexity.</div>
</div>
</div>

<!--
<div dir="rtl">

برای اینکه shared fate رو کم کنیم، باید دامنه‌های خرابی یا failure domains رو از هم جدا کنیم. این جداسازی یک طیف مرحله‌به‌مرحله داره:

از Processes شروع می‌شه، می‌ره به Hosts، بعد Racks، بعد Availability Zones، بعد Regions، و در نهایت حتی جداسازی Cloud Accounts برای محدود کردن blast radius در سطح اکانت و دسترسی‌ها.

برای خیلی از سیستم‌ها، Multi-AZ یک قدم اول منطقی و بسیار موثره؛ چون هم ریسک خرابی یک دیتاسنتر یا zone رو کم می‌کنه و هم پیچیدگی‌اش قابل کنترله.
Multi-region وقتی مطرح می‌شه که به بازیابی در سطح منطقه یا دسترسی جهانی با latency پایین نیاز داشته باشید.
و استفاده از چند provider یا multi-cloud فقط زمانی منطقیه که توجیه کسب‌وکاریش واقعاً ارزش اون پیچیدگی اضافه رو داشته باشه.

چون هر چقدر جداسازی جغرافیایی و سطح اکانت رو جلوتر می‌برید، shared fate کمتر می‌شه، اما در عوض با replication lag، تصمیم‌های سخت consistency، پیچیدگی failover و هزینه‌ی بیشتر روبه‌رو می‌شید.

</div>
-->

---
layout: default
class: sc
section: Mitigation
---

<div class="sc-kicker">Graceful Degradation</div>

# Keep Core Flows Working

<div class="sc-grid-2 mt-2" style="gap: 1rem; align-items: center">
<div>
<svg viewBox="0 0 420 245" class="sc-svg">
<ScGlyph kind="user" :x="56" :y="120" :scale="0.72" label="User" :labelSize="12.5" />
<ScGlyph kind="app" :x="198" :y="120" :scale="0.82" label="Core Flow" sub="Continues" :labelSize="12.5" />

<!-- Core Transaction -->
<rect x="308" y="20" width="106" height="62" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
<text x="361" y="48" text-anchor="middle" fill="#a7f3d0" style="font-size: 12.5px" font-weight="700">Core Txn</text>
<text x="361" y="66" text-anchor="middle" fill="#eaf0f8" style="font-size: 11px">Healthy</text>

<!-- Optional Service Failed -->
<rect x="308" y="102" width="106" height="52" rx="12" fill="rgba(248,113,113,0.12)" stroke="#f87171" stroke-width="1.8" stroke-dasharray="5 4" />
<text x="361" y="124" text-anchor="middle" fill="#fecaca" style="font-size: 11.5px" font-weight="700">Optional Svc</text>
<text x="361" y="142" text-anchor="middle" fill="#fca5a5" style="font-size: 10.5px">Unavailable</text>

<!-- Explicit Fallback -->
<rect x="308" y="174" width="106" height="56" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
<text x="361" y="198" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">Fallback</text>
<text x="361" y="216" text-anchor="middle" fill="#eaf0f8" style="font-size: 10.5px">Clearly labeled</text>

<ScArrow :x1="84" :y1="120" :x2="168" :y2="120" color="#5eead4" flow />
<ScArrow :x1="228" :y1="104" :x2="304" :y2="54" color="#34d399" flow />
<ScArrow :x1="228" :y1="122" :x2="304" :y2="128" color="#f87171" dashed />
<ScArrow :x1="228" :y1="140" :x2="304" :y2="198" color="#f4c14a" flow />
</svg>
</div>

<div>
<table class="sc-table" style="font-size: 0.92rem">
<thead>
<tr>
<th style="width: 44%">When This Degrades</th>
<th style="width: 56%">Explicit Fallback</th>
</tr>
</thead>
<tbody>
<tr v-click="1">
<td>Recommendations fail</td>
<td>Show <b>trending items</b></td>
</tr>
<tr v-click="1">
<td>Search degrades</td>
<td><b>Exact title matching</b> or cached results</td>
</tr>
<tr v-click="2">
<td>Vector index rebuilds</td>
<td>Show <b>ingestion status</b></td>
</tr>
<tr v-click="2">
<td>Analytics lag</td>
<td>Show <b>last-updated time</b></td>
</tr>
<tr v-click="3">
<td>Enrichment API fails</td>
<td><b>Continue the core transaction</b></td>
</tr>
</tbody>
</table>
</div>
</div>

<div v-click="4" class="sc-card mt-3" style="padding: 0.75rem 1.1rem; border-color: rgba(244,193,74,0.5); background: rgba(244,193,74,0.09)">
<div class="text-sm" style="color: var(--sc-ink)">
<b class="gold">Be Explicit:</b> Label limited or stale data clearly — never disguise incomplete results as a normal response.
</div>
</div>

<!--
<div dir="rtl">

گاهی بهترین راه برای کم کردن blast radius این نیست که همه چیز صددرصد کار کنه، بلکه اینه که جریان اصلی همچنان زنده بمونه. به این می‌گیم Graceful Degradation.

بیایید مثال‌های مشخصش رو ببینیم:
توی یک فروشگاه، اگر سرویس recommendations از کار افتاد، به‌جاش trending items یا کالاهای پرطرفدار رو نشون می‌دیم.
اگر search دچار افت شد، می‌تونیم به exact title matching یا نتایج کش‌شده برگردیم.
توی یک سیستم retrieval، اگر vector index در حال rebuild شدنه، وضعیت ingestion status رو نشون می‌دیم.
اگر analytics عقب افتاده، زمان last-updated رو کنار داده نمایش می‌دیم.
و اگر یک enrichment API جانبی از کار افتاد، تراکنش اصلی رو متوقف نمی‌کنیم و ادامه می‌دیم.

اما یک شرط اخلاقی و فنی خیلی مهم اینجاست: Graceful Degradation باید شفاف و صریح باشه. یک پاسخ در حالت محدود که به وضوح برچسب خورده، خیلی بهتر از یک پاسخ به ظاهر موفق و عادیه که مخفیانه داده‌ی قدیمی، ناقص یا stale به کاربر تحویل می‌ده.

</div>
-->

---
layout: default
class: sc
section: Mitigation
---

<div class="sc-kicker">Contain Slow and Failing Dependencies</div>

# Timeouts, Backpressure, and Circuit Breakers

<svg viewBox="0 0 920 155" class="sc-svg mt-1">
<ScGlyph kind="app" :x="110" :y="78" :scale="0.82" label="Core Service" sub="Protected" :labelSize="13" />

<!-- Protection Boundary -->
<rect x="266" y="16" width="320" height="124" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="2.2" />
<text x="426" y="40" text-anchor="middle" fill="#99f6e4" style="font-size: 11.5px" font-weight="800" letter-spacing="1">CONTAINMENT BOUNDARY</text>
<rect x="284" y="54" width="136" height="32" rx="8" fill="rgba(16,27,43,0.9)" stroke="#f4c14a" stroke-width="1.4" />
<text x="352" y="75" text-anchor="middle" fill="#fde68a" style="font-size: 11.5px" font-weight="700">Timeouts &amp; Retries</text>
<rect x="432" y="54" width="136" height="32" rx="8" fill="rgba(16,27,43,0.9)" stroke="#f4c14a" stroke-width="1.4" />
<text x="500" y="75" text-anchor="middle" fill="#fde68a" style="font-size: 11.5px" font-weight="700">Circuit Breakers</text>
<rect x="284" y="96" width="136" height="32" rx="8" fill="rgba(16,27,43,0.9)" stroke="#a5b4fc" stroke-width="1.4" />
<text x="352" y="117" text-anchor="middle" fill="#c7d2fe" style="font-size: 11.5px" font-weight="700">Bulkheads &amp; Queues</text>
<rect x="432" y="96" width="136" height="32" rx="8" fill="rgba(16,27,43,0.9)" stroke="#34d399" stroke-width="1.4" />
<text x="500" y="117" text-anchor="middle" fill="#a7f3d0" style="font-size: 11.5px" font-weight="700">Limits &amp; Idempotency</text>

<!-- Failing Dependency -->
<ScGlyph kind="db" :x="790" :y="78" :scale="0.82" state="hot" label="Slow / Failing" sub="Dependency" :labelSize="13" />

<ScArrow :x1="142" :y1="78" :x2="262" :y2="78" color="#34d399" flow />
<ScArrow :x1="590" :y1="78" :x2="754" :y2="78" color="#f87171" dashed label="Isolated" :ly="-10" :labelSize="12" />
</svg>

<div class="sc-grid-3 mt-2" style="gap: 0.8rem">
<div v-click="1" class="sc-card" style="padding: 0.7rem 0.95rem">
<div class="text-xs uppercase tracking-widest gold font-bold">Latency Controls</div>
<div class="text-sm mt-1" style="color: #d5e0ee">Timeouts · Bounded retries with jitter · Circuit Breakers</div>
</div>
<div v-click="2" class="sc-card" style="padding: 0.7rem 0.95rem">
<div class="text-xs uppercase tracking-widest font-bold" style="color: #a5b4fc">Resource Controls</div>
<div class="text-sm mt-1" style="color: #d5e0ee">Bulkheads · Queue limits · Load shedding</div>
</div>
<div v-click="3" class="sc-card" style="padding: 0.7rem 0.95rem">
<div class="text-xs uppercase tracking-widest teal font-bold">Boundary Controls</div>
<div class="text-sm mt-1" style="color: #d5e0ee">Rate limits · Idempotency Keys</div>
</div>
</div>

<div v-click="4" class="sc-card bad mt-2" style="padding: 0.65rem 1rem">
<div class="text-sm font-bold" style="color: #fecaca">Important: These controls contain failure — they do not remove the SPOF itself.</div>
</div>

<!--
<div dir="rtl">

قبلاً گفتیم یک dependency کند یا در حال شکست می‌تونه کل سیستم رو با خودش پایین بکشه؛ چون انتظار طولانی، retryهای پشت سر هم و ادامه‌ی ارسال ترافیک، تمام منابع سیستم رو می‌بلعه.

برای مهار این مشکل توی مرز dependency، سه دسته ابزار کنترلی داریم:
اول، Latency controls: شامل Timeouts، retryهای محدود همراه با jitter، و Circuit Breakers که وقتی یک dependency خراب شده، موقتاً مسیرش رو قطع می‌کنن.
دوم، Resource controls: شامل Bulkheads برای جدا کردن استخر منابع، محدودیت صف یا queue limits، و load shedding.
سوم، Boundary controls: شامل Rate limits و Idempotency Keys تا retryها اثر تکراری نذارن.

اما یک نکته‌ی کلیدی رو همیشه یادتون باشه: این ابزارها خرابی رو مهار می‌کنن و نمی‌ذارن کل سیستم بخوابه، اما خود SPOF رو حذف نمی‌کنن. اگر اون dependency یک بخش ضروری از جریان اصلی باشه، تا وقتی خود وابستگی یا مسیر جایگزینش حل نشه، ریسک همچنان باقیه.

</div>
-->

---
layout: default
class: sc
section: Operations
---

<div class="sc-kicker">Monitoring, Alerts, and Runbooks</div>

# Make Recovery Operational

<svg viewBox="0 0 920 150" class="sc-svg mt-1">
<!-- Loop boxes -->
<rect x="10" y="34" width="154" height="82" rx="14" fill="rgba(21,35,56,0.92)" stroke="#5eead4" stroke-width="2" />
<text x="87" y="68" text-anchor="middle" fill="#99f6e4" style="font-size: 13.5px" font-weight="800">1. DETECT</text>
<text x="87" y="90" text-anchor="middle" fill="#cbd5e1" style="font-size: 11.5px">Signals &amp; Alerts</text>

<ScArrow :x1="168" :y1="75" :x2="196" :y2="75" color="#5eead4" :head="8" />

<rect x="200" y="34" width="154" height="82" rx="14" fill="rgba(21,35,56,0.92)" stroke="#f4c14a" stroke-width="2" />
<text x="277" y="68" text-anchor="middle" fill="#fde68a" style="font-size: 13.5px" font-weight="800">2. FAIL OVER</text>
<text x="277" y="90" text-anchor="middle" fill="#cbd5e1" style="font-size: 11.5px">Switch traffic safely</text>

<ScArrow :x1="358" :y1="75" :x2="386" :y2="75" color="#f4c14a" :head="8" />

<rect x="390" y="34" width="154" height="82" rx="14" fill="rgba(21,35,56,0.92)" stroke="#fb923c" stroke-width="2" />
<text x="467" y="68" text-anchor="middle" fill="#fed7aa" style="font-size: 13.5px" font-weight="800">3. ROLL BACK</text>
<text x="467" y="90" text-anchor="middle" fill="#cbd5e1" style="font-size: 11.5px">Revert bad changes</text>

<ScArrow :x1="548" :y1="75" :x2="576" :y2="75" color="#34d399" :head="8" />

<rect x="580" y="34" width="154" height="82" rx="14" fill="rgba(21,35,56,0.92)" stroke="#34d399" stroke-width="2" />
<text x="657" y="68" text-anchor="middle" fill="#a7f3d0" style="font-size: 13.5px" font-weight="800">4. VERIFY</text>
<text x="657" y="90" text-anchor="middle" fill="#cbd5e1" style="font-size: 11.5px">Confirm health</text>

<ScArrow :x1="738" :y1="75" :x2="766" :y2="75" color="#a5b4fc" :head="8" />

<rect x="770" y="34" width="142" height="82" rx="14" fill="rgba(21,35,56,0.92)" stroke="#a5b4fc" stroke-width="2" />
<text x="841" y="68" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">5. COMMUNICATE</text>
<text x="841" y="90" text-anchor="middle" fill="#cbd5e1" style="font-size: 11.5px">Report impact</text>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.85rem">
<div v-click="1" class="sc-card" style="padding: 0.75rem 1rem">
<div class="text-xs uppercase tracking-widest teal font-bold">What to Monitor</div>
<div class="text-sm mt-1" style="color: #d5e0ee">
Health checks · Errors · Latency · Saturation · Queue depth · Replication lag · Backup status · Failover events
</div>
</div>

<div v-click="2" class="sc-card" style="padding: 0.75rem 1rem">
<div class="text-xs uppercase tracking-widest gold font-bold">Actionable Alerts &amp; Runbooks</div>
<div class="text-sm mt-1" style="color: #d5e0ee">
Every alert should map to a clear action. A <b>Runbook</b> turns recovery from tribal knowledge into a repeatable procedure.
</div>
</div>
</div>

<div v-click="3" class="sc-card bad mt-2" style="padding: 0.65rem 1rem">
<div class="text-sm font-bold" style="color: #fecaca">Unowned alerts and undocumented recovery knowledge are operational SPOFs.</div>
</div>

<!--
<div dir="rtl">

Monitoring به‌تنهایی redundancy ایجاد نمی‌کنه، اما زمان تشخیص و زمان بازیابی رو به‌شدت کم می‌کنه.

چه چیزهایی رو باید زیر نظر بگیریم؟ Health checkها، خطاها، latency، saturation یا اشباع منابع، queue depth، replication lag، وضعیت backupها و رویدادهای failover.

اما فقط داشتن داشبورد و آلارم کافی نیست؛ هر alert باید مستقیم به یک اقدام مشخص وصل باشه. و اینجاست که نقش Runbook حیاتی می‌شه. یک Runbook خوب باید کل چرخه‌ی پاسخ رو مشخص کنه: چطور Detect کنیم، چطور Fail over انجام بدیم، چطور Roll back کنیم، چطور بعدش Verify کنیم که سیستم سالمه، و چطور impact رو به تیم و ذی‌نفع‌ها Communicate کنیم.

فراموش نکنید: آلارمی که صاحب مشخصی نداره و دانش بازیابی که فقط توی ذهن یک نفره و مستند نشده، خودشون یک SPOF عملیاتی هستن.

</div>
-->

---
layout: default
class: sc
section: Trade-Offs
---

<div class="sc-kicker">Redundancy Trade-Offs</div>

# Make the SPOF Decision Explicit

<div class="sc-lead">Redundancy adds <b>cost</b>, <b>complexity</b>, <b>moving parts</b>, and <b>failover states to test</b>.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.85rem">
<div v-click="1" class="sc-card bad" style="padding: 0.8rem 1rem">
<div class="flex items-center justify-between">
<span class="sc-chip bad" style="font-size: 0.8rem; padding: 0.18rem 0.6rem">High Impact · Core Path</span>
<span class="text-xs font-bold" style="color: #fecaca">Action 1</span>
</div>
<div class="sc-card-title mt-2" style="font-size: 1.1rem">Remove It Now</div>
<div class="sc-card-sub" style="font-size: 0.9rem">Add real redundancy, independent failure domains, and tested failover.</div>
</div>

<div v-click="2" class="sc-card" style="padding: 0.8rem 1rem; border-color: rgba(244,193,74,0.45); background: rgba(244,193,74,0.08)">
<div class="flex items-center justify-between">
<span class="sc-chip gold" style="font-size: 0.8rem; padding: 0.18rem 0.6rem">Partial / Optional Path</span>
<span class="text-xs font-bold gold">Action 2</span>
</div>
<div class="sc-card-title mt-2" style="font-size: 1.1rem">Mitigate With Graceful Degradation</div>
<div class="sc-card-sub" style="font-size: 0.9rem">Keep the core transaction alive with explicit, labeled fallbacks.</div>
</div>

<div v-click="3" class="sc-card good" style="padding: 0.8rem 1rem">
<div class="flex items-center justify-between">
<span class="sc-chip good" style="font-size: 0.8rem; padding: 0.18rem 0.6rem">Low Impact · Non-Critical</span>
<span class="text-xs font-bold" style="color: #a7f3d0">Action 3</span>
</div>
<div class="sc-card-title mt-2" style="font-size: 1.1rem">Monitor and Accept the Risk</div>
<div class="sc-card-sub" style="font-size: 0.9rem">Reasonable for internal tools, prototypes, or non-critical features.</div>
</div>

<div v-click="4" class="sc-card" style="padding: 0.8rem 1rem; border-color: rgba(94,234,212,0.45)">
<div class="flex items-center justify-between">
<span class="sc-chip teal" style="font-size: 0.8rem; padding: 0.18rem 0.6rem">Growing Risk</span>
<span class="text-xs font-bold teal">Action 4</span>
</div>
<div class="sc-card-title mt-2" style="font-size: 1.1rem">Put on the Roadmap With a Trigger</div>
<div class="sc-card-sub" style="font-size: 0.9rem">Define the clear growth or impact threshold when it must be removed.</div>
</div>
</div>

<div v-click="5" class="sc-chips mt-3">
<span class="sc-chip gold">Prioritize by Business Impact</span>
<span class="sc-chip teal sc-mono" style="font-size: 0.95rem">Checkout DB ≠ Badge-Count Cache</span>
</div>

<!--
<div dir="rtl">

یک سوءتفاهم رایج اینه که هر SPOFای رو باید فوراً حذف کرد. نه! Redundancy مجانی نیست؛ هزینه، پیچیدگی، قطعات متحرک بیشتر و حالت‌های failover جدیدی اضافه می‌کنه که همه‌شون باید نگهداری و تست بشن.

پس در برخورد با هر SPOF، باید یک تصمیم آگاهانه و مبتنی بر ریسک بگیرید. چهار گزینه روی میز دارید:
اول: همین الان حذفش کنید — برای مسیرهای حیاتی با اثر بالا.
دوم: با Graceful Degradation اثرش رو مهار کنید.
سوم: مانیتورش کنید و آگاهانه ریسکش رو بپذیرید — که برای یک ابزار داخلی، یک prototype یا یک ویژگی غیرحیاتی می‌تونه کاملاً منطقی باشه.
چهارم: بذاریدش توی roadmap همراه با یک trigger مشخص تا وقتی مقیاس یا اهمیتش از حدی رد شد، سراغش برید.

همیشه بر اساس اثر کسب‌وکاری اولویت‌بندی کنید: دیتابیس Checkout اصلاً هم‌وزن یک کش شمارنده‌ی badge نیست. مشکل واقعی، پذیرفتن آگاهانه‌ی یک SPOF کم‌اهمیت نیست؛ مشکل اینه که یک SPOF توی مسیر حیاتی داشته باشید و اصلاً ازش خبر نداشته باشید یا مدیریتش نکرده باشید.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Summary: The Practical Question</div>

# SPOF Review Checklist

<div class="sc-grid-2 mt-2" style="gap: 0.85rem">
<div v-click="1" class="sc-card flex items-start gap-3" style="padding: 0.85rem 1.05rem">
<span class="sc-chip" style="padding: 0"><span class="n">1</span></span>
<div>
<div class="sc-card-title" style="font-size: 1.08rem">Map Critical User Flows</div>
<div class="sc-card-sub" style="font-size: 0.92rem">Trace every dependency in the request path — not just servers.</div>
</div>
</div>

<div v-click="2" class="sc-card flex items-start gap-3" style="padding: 0.85rem 1.05rem">
<span class="sc-chip" style="padding: 0"><span class="n">2</span></span>
<div>
<div class="sc-card-title" style="font-size: 1.08rem">Check Runtime &amp; Recovery Graphs</div>
<div class="sc-card-sub" style="font-size: 0.92rem">Treat control planes, secrets, permissions, and Runbooks as architecture.</div>
</div>
</div>

<div v-click="3" class="sc-card flex items-start gap-3" style="padding: 0.85rem 1.05rem">
<span class="sc-chip" style="padding: 0"><span class="n">3</span></span>
<div>
<div class="sc-card-title" style="font-size: 1.08rem">Test Shared Fate, Failover &amp; Restore</div>
<div class="sc-card-sub" style="font-size: 0.92rem">Verify assumptions with hypotheses, and remember Replication ≠ Backup.</div>
</div>
</div>

<div v-click="4" class="sc-card flex items-start gap-3" style="padding: 0.85rem 1.05rem">
<span class="sc-chip" style="padding: 0"><span class="n">4</span></span>
<div>
<div class="sc-card-title" style="font-size: 1.08rem">Make Degradation &amp; Risks Explicit</div>
<div class="sc-card-sub" style="font-size: 0.92rem">Label limited modes clearly and document every accepted SPOF.</div>
</div>
</div>
</div>

<div v-click="5" class="sc-card mt-4" style="padding: 1rem 1.25rem; border-color: rgba(244,193,74,0.58); background: rgba(244,193,74,0.1)">
<div class="text-xs uppercase tracking-widest gold font-bold">The Practical Question</div>
<div class="mt-1 text-xl leading-snug font-semibold" style="color: var(--sc-ink)">
"If this fails now, what stops working, who notices, and how do we recover?"
</div>
</div>

<!--
<div dir="rtl">

بیایید کل درس امروز رو توی چهار مورد عملی جمع‌بندی کنیم:

اول، از جریان‌های حیاتی کاربر شروع کنید و همه‌ی وابستگی‌های مسیر درخواست رو نقشه بکشید، نه فقط سرورها رو.
دوم، هم Runtime Graph و هم Recovery Graph رو بررسی کنید و وابستگی‌های عملیاتی مثل دسترسی‌ها، Runbook و دانش تیمی رو جزئی از معماری بدونید.
سوم، فرضیه‌هاتون رو با تست‌های کنترل‌شده بسنجید: shared fate، failover و backup restore رو واقعاً امتحان کنید و همیشه یادتون باشه که Replication برابر با Backup نیست.
چهارم، هم Graceful Degradation و هم ریسک‌های پذیرفته‌شده رو صریح و مستند نگه دارید.

در پایان، هر بار که روی یک سرویس یا کامپوننت کار می‌کنید، این سؤال کاربردی رو از خودتون و تیمتون بپرسید:
«اگر این بخش همین الان از کار بیفته، دقیقاً چه چیزی متوقف می‌شه، چه کسی متوجه می‌شه، و چطور بازیابیش می‌کنیم؟»

ممنون که تا پایان جلسه‌ی ششم همراه بودید.

</div>
-->
