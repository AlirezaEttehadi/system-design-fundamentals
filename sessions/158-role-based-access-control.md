---
theme: default
title: Role-Based Access Control (RBAC)
info: |
  Role-Based Access Control (RBAC) — System Design Fundamentals, Session 158.
  A Persian-narrated educational video covering who-can-do-what, users → roles →
  permissions, request-time checks, deny by default, hierarchies, separation of
  duties, NIST levels, multi-tenant scoping, object-level IDOR risks, RBAC vs
  ACL/ABAC/ReBAC, caching and revocation, role explosion, permission creep, and
  auditing practices. All slide text is English; speaker notes are Persian.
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
  ogTitle: Role-Based Access Control (RBAC)
  ogDescription: Who can do what — roles, permissions, scoping, and management pitfalls
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 158</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Authorization</div>
<h1 style="font-size: 1.7rem; line-height: 1.12">Role-Based Access<br>Control <span style="color:#f4c14a">(RBAC)</span></h1>
<div class="mt-4 text-base muted leading-snug" style="max-width:26rem">
Who can do what — without drowning in per-user grants
</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip gold" style="font-size: 0.7rem; padding: 0.1rem 0.5rem">Roles</span>
<span class="sc-chip" style="font-size: 0.7rem; padding: 0.1rem 0.5rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">Request checks</span>
<span class="sc-chip good" style="font-size: 0.7rem; padding: 0.1rem 0.5rem">Scoping</span>
<span class="sc-chip bad" style="font-size: 0.7rem; padding: 0.1rem 0.5rem">Pitfalls</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 440 290" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="20" y="40" width="110" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2"/>
    <text x="75" y="80" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Users</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="140" :y1="75" :x2="175" :y2="75" color="#f4c14a" :width="2" flow/>
    <rect x="185" y="40" width="110" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2"/>
    <text x="240" y="80" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Roles</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="305" :y1="75" :x2="340" :y2="75" color="#f4c14a" :width="2" flow/>
    <rect x="350" y="40" width="70" height="70" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2"/>
    <text x="385" y="72" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="800">Perms</text>
    <text x="385" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:10px">actions</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <rect x="40" y="160" width="360" height="95" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc"/>
    <text x="220" y="195" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Roadmap</text>
    <text x="220" y="222" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Model · request-time checks · scope · pitfalls</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی صد و پنجاه و هشتم از ⁨System Design Fundamentals⁩. موضوع امروز ⁨Role-Based Access Control⁩ یا ⁨RBAC⁩ است—پاسخ به سؤال ساده ولی حیاتی: «چه کسی چه کاری می‌تواند بکند؟»

روی اسلاید مسیر جلسه را می‌بینید: اول مدل ⁨Users → Roles → Permissions⁩، بعد بررسی مجوز در زمان درخواست، بعد محدوده‌ی ⁨Tenant⁩ و شیء، و در پایان دام‌های مدیریتی مثل انفجار نقش و خزش دسترسی. در حدود دوازده تا پانزده دقیقه‌ی آینده، ⁨RBAC⁩ را از مشکل مقیاس تا چک‌لیست عملی می‌سازیم.

</div>
-->

---
layout: default
class: sc
section: Scale
---

<div class="sc-kicker">The Scaling Problem</div>

# Five People vs Thousands

<div class="sc-lead">Direct user-level grants work in a tiny team — then collapse at org scale.</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card good sc-in" style="--d:.06s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Five-person company</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">A handful of permissions</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">You can name who can refund, export, approve</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem; color:#a7f3d0">Per-user grants feel fine</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.14s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fecaca">Thousands of employees</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Many permissions across many apps</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Hires, moves, and exits every week</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem; color:#fecaca">Per-user matrices become unmanageable</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

در یک شرکت پنج‌نفره، دادن مجوز مستقیم به هر نفر ساده است: می‌دانید چه کسی می‌تواند استرداد بزند، خروجی بگیرد، یا تأیید کند. ولی وقتی هزاران کارمند و ده‌ها مجوز در چند اپ دارید، استخدام، جابه‌جایی، و خروج هر هفته تکرار می‌شود.

ماتریس «کاربر × مجوز» دیگر قابل مدیریت نیست. سؤال این نیست که آیا کنترل دسترسی لازم است—سؤال این است که مدل مدیریت آن چگونه مقیاس می‌گیرد. در اسلاید بعد می‌بینیم چرا اعطای مستقیم به کاربر عملاً می‌شکند.

</div>
-->

---
layout: default
class: sc
section: Breakdown
---

<div class="sc-kicker">Why Per-User Grants Fail</div>

# Direct Grants Break Down

<div class="sc-lead">Scattered rules, forgotten changes, and leftover access after every move.</div>

<div class="sc-grid-3 mt-2" style="gap:0.55rem">
  <div class="sc-card bad sc-in" style="--d:.05s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#fecaca">Hardcoded IDs</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">User IDs buried in conditionals</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.09s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#fecaca">Scattered rules</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Logic spread across services</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.13s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#fecaca">Hard audits</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">“Who can refund?” needs archaeology</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.17s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#fecaca">Forgotten changes</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Updates miss half the places</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.21s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#fecaca">Temp access sticks</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Emergency grants never expire</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.25s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#fecaca">Team-move residue</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Old team powers linger forever</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

اعطای مستقیم چند شکست کلاسیک دارد: شناسه‌ی کاربر داخل شرط‌ها ⁨hardcode⁩ می‌شود، قوانین در سرویس‌ها پخش می‌شوند، و برای ممیزی سؤال ساده‌ی «چه کسی می‌تواند استرداد بزند؟» تبدیل به باستان‌شناسی کد می‌شود.

تغییرات فراموش می‌شوند، دسترسی موقت بعد از حادثه می‌ماند، و وقتی کسی تیم عوض می‌کند، مجوزهای قدیمی مثل رسوب باقی می‌مانند. ⁨RBAC⁩ دقیقاً برای شکستن این الگو آمده: مجوز را به نقش می‌دهید، نه به فرد. مدل هسته را ببینیم.

</div>
-->

---
layout: default
class: sc
section: Model
---

<div class="sc-kicker">Core Model</div>

# Users → Roles → Permissions

<div class="sc-lead">The intended model has <b>no</b> direct user-to-permission edge.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="70" width="180" height="110" rx="16" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2"/>
    <text x="130" y="115" text-anchor="middle" fill="#bae6fd" style="font-size:16px" font-weight="800">Users</text>
    <text x="130" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Ada · Linus · bot</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="240" :y1="125" :x2="300" :y2="125" color="#f4c14a" :width="2.5" flow/>
    <rect x="310" y="70" width="200" height="110" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2"/>
    <text x="410" y="115" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Roles</text>
    <text x="410" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">job-function bundles</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="530" :y1="125" :x2="590" :y2="125" color="#f4c14a" :width="2.5" flow/>
    <rect x="600" y="70" width="280" height="110" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2"/>
    <text x="740" y="115" text-anchor="middle" fill="#a7f3d0" style="font-size:16px" font-weight="800">Permissions</text>
    <text x="740" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">orders:refund · …</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <text x="460" y="230" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">✗ No direct user → permission link in the intended model</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مدل هسته‌ی ⁨RBAC⁩ همین سه جعبه است: کاربر به نقش وصل می‌شود، نقش به مجوز. ایده این است که لبه‌ی مستقیم «کاربر → مجوز» در مدل هدف وجود نداشته باشد. پروموشن یعنی تغییر نقش، نه حفاری در صدها اعطای پراکنده.

آدا چون نقشش ⁨Editor⁩ است منتشر می‌کند—نه چون کسی مستقیم به او ⁨posts:publish⁩ داده. یک ویرایش روی نقش، همه‌ی اعضای آن نقش را جابه‌جا می‌کند. حالا هر بلوک را دقیق‌تر تعریف می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Building
---

<div class="sc-kicker">Building Blocks</div>

# Users, Roles, and Permissions

<div class="sc-lead">Principals include humans <b>and</b> service accounts / workers.</div>

<div class="sc-grid-3 mt-2" style="gap:0.6rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:1rem; color:#bae6fd">Users</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">People who sign in</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Service accounts</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Background workers</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fde68a">Roles</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Named job-function bundles</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Stable relative to people</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Assigned to principals</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:1rem; color:#a7f3d0">Permissions</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">System capabilities</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Attached to roles</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Checked at request time</div>
  </div>
</div>

<div class="sc-chip gold mt-3 sc-in" style="--d:.28s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.8rem">
  A role collects permissions — a group that only collects users is not the same thing
</div>

<!--
<div dir="rtl" lang="fa">

سه بلوک را جدا نگه دارید. ⁨Users⁩ فقط انسان نیست: ⁨service account⁩ و ⁨worker⁩ پس‌زمینه هم ⁨principal⁩ هستند و باید نقش بگیرند. ⁨Roles⁩ بسته‌های نام‌دارِ کارکرد شغلی‌اند—نسبت به افراد پایدارترند. ⁨Permissions⁩ قابلیت‌های سیستم‌اند که به نقش وصل می‌شوند و در زمان درخواست چک می‌شوند.

نقش مجموعه‌ی مجوزهاست؛ گروهی که فقط کاربران را جمع می‌کند همان نقش نیست. حالا چگونه نقش‌های مفید نام‌گذاری کنیم؟

</div>
-->

---
layout: default
class: sc
section: RoleDesign
---

<div class="sc-kicker">Role Design</div>

# Designing Useful Roles

<div class="sc-lead">Name roles after job functions — not people or vague titles.</div>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card good sc-in" style="--d:.06s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#a7f3d0">Useful names</div>
    <div class="sc-mono mt-3" style="font-size:0.82rem; color:#eaf0f8; line-height:1.7">
      support_agent<br>
      billing_admin<br>
      warehouse_operator<br>
      security_auditor
    </div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.14s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">Hard to review</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Vague: <span class="sc-mono">power_user</span>, <span class="sc-mono">special</span></div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Person-specific: <span class="sc-mono">ada_access</span></div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Reviewers cannot tell intent from the name</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

نقش خوب نام کارکرد شغلی دارد: ⁨support_agent⁩، ⁨billing_admin⁩، ⁨warehouse_operator⁩، ⁨security_auditor⁩. ممیز با دیدن نام می‌فهمد این بسته برای چه کاری است.

نام‌های مبهم مثل ⁨power_user⁩ یا ⁨special⁩، و نقش‌های شخص‌محور مثل ⁨ada_access⁩، مرور را سخت می‌کنند—کسی نمی‌داند قصد سیاست چیست. نقش باید توضیح بدهد «چه کاری»، نه «چه کسی». گاهی کاربر چند نقش دارد؛ مفهوم اختیاری ⁨session⁩ اینجا وارد می‌شود.

</div>
-->

---
layout: default
class: sc
section: Sessions
---

<div class="sc-kicker">Optional Sessions</div>

# Sessions and Active Roles

<div class="sc-lead">A user may hold many roles but activate only a subset for a window.</div>

<svg viewBox="0 0 920 240" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="40" width="200" height="160" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc"/>
    <text x="130" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Assigned roles</text>
    <text x="130" y="115" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">member</text>
    <text x="130" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">billing_admin</text>
    <text x="130" y="175" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">security_auditor</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="250" :y1="120" :x2="320" :y2="120" color="#f4c14a" :width="2" flow/>
    <rect x="340" y="55" width="240" height="130" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="460" y="100" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">This session</text>
    <text x="460" y="135" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Activate: member</text>
    <text x="460" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Elevate only when approved</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <ScArrow :x1="600" :y1="120" :x2="670" :y2="120" color="#34d399" :width="2" flow/>
    <rect x="690" y="70" width="200" height="100" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
    <text x="790" y="115" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Effective perms</text>
    <text x="790" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">From active roles only</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مفهوم اختیاری ⁨session⁩ می‌گوید: کاربر ممکن است چند نقش داشته باشد، ولی در یک نشست فقط زیرمجموعه‌ای را فعال کند. ادمین می‌تواند روزمره با قدرت ⁨member⁩ بچرخد و فقط در پنجره‌ی تأییدشده نقش حساس را بالا ببرد.

مجوزهای مؤثر فقط از نقش‌های فعال می‌آیند—نه از همه‌ی نقش‌های اختصاص‌یافته. این الگو برای دسترسی ارتقایافته‌ی موقت مفید است. حالا به خودِ مجوزها برگردیم: چگونه نام‌گذاری شوند؟

</div>
-->

---
layout: default
class: sc
section: Naming
---

<div class="sc-kicker">Permission Naming</div>

# Resource and Action

<div class="sc-lead">Permissions describe system capabilities — not people.</div>

<div class="sc-grid-3 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.9rem; text-align:center">
    <div class="sc-mono" style="font-size:1.05rem; color:#a7f3d0; font-weight:800">orders:refund</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Refund an order</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.9rem; text-align:center">
    <div class="sc-mono" style="font-size:1.05rem; color:#fde68a; font-weight:800">products:archive</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Archive a product</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.9rem; text-align:center">
    <div class="sc-mono" style="font-size:1.05rem; color:#bae6fd; font-weight:800">invoices:approve</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Approve an invoice</div>
  </div>
</div>

<div class="sc-chip teal mt-3 sc-in" style="--d:.28s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.82rem">
  Pattern: <span class="sc-mono">resource:action</span> — readable, groupable, stable across reorgs
</div>

<!--
<div dir="rtl" lang="fa">

مجوزها قابلیت سیستم را توصیف می‌کنند، نه افراد را. الگوی رایج ⁨resource:action⁩ است: ⁨orders:refund⁩، ⁨products:archive⁩، ⁨invoices:approve⁩. خوانا، قابل گروه‌بندی، و نسبت به تغییر چارت سازمانی پایدارند.

نقش‌ها عوض می‌شوند؛ کاتالوگ مجوز معمولاً پایدارتر می‌ماند. قبل از جریان درخواست، یک تمایز مهم را قفل کنیم: احراز هویت در برابر مجوزدهی.

</div>
-->

---
layout: default
class: sc
section: AuthNvsZ
---

<div class="sc-kicker">AuthN vs AuthZ</div>

# Authentication vs Authorization

<div class="sc-lead">Two distinct questions — both required, in order.</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:1.1rem; border-color: rgba(94,234,212,0.4)">
    <div class="sc-chip teal" style="font-size:0.7rem; padding:0.08rem 0.5rem">AuthN</div>
    <div class="sc-card-title mt-3" style="font-size:1.25rem; color:#99f6e4">Who is making the request?</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Identity · session · token validation</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:1.1rem; border-color: rgba(244,193,74,0.4)">
    <div class="sc-chip gold" style="font-size:0.7rem; padding:0.08rem 0.5rem">AuthZ</div>
    <div class="sc-card-title mt-3" style="font-size:1.25rem; color:#fde68a">Is this user allowed to do this?</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Roles → permissions → allow or deny</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Authentication⁩ می‌پرسد: چه کسی این درخواست را می‌فرستد؟ هویت، نشست، یا توکن را تأیید می‌کند. ⁨Authorization⁩ می‌پرسد: آیا این کاربر اجازه‌ی انجام این عمل را دارد؟ از نقش‌ها به مجوزها می‌رود و اجازه یا رد می‌دهد.

هر دو لازم‌اند و به ترتیب. بدون هویت معتبر، مجوز معنا ندارد؛ با هویت معتبر ولی بدون چک مجوز، سیستم باز است. حالا جریان کامل یک درخواست استرداد را قدم‌به‌قدم می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Flow
---

<div class="sc-kicker">Request-Time Flow</div>

# Refund Authorization Path

<div class="sc-lead">Validate identity, load roles, gather permissions, check the action.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="10" y="30" width="140" height="80" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="80" y="65" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">1 · Session</text>
    <text x="80" y="88" text-anchor="middle" fill="#93a6bd" style="font-size:11px">/ token OK?</text>
  </g>
  <g class="sc-in" style="--d:.08s">
    <ScArrow :x1="160" :y1="70" :x2="190" :y2="70" color="#f4c14a" :width="2"/>
    <rect x="200" y="30" width="130" height="80" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc"/>
    <text x="265" y="65" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">2 · User</text>
    <text x="265" y="88" text-anchor="middle" fill="#93a6bd" style="font-size:11px">identify</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="340" :y1="70" :x2="370" :y2="70" color="#f4c14a" :width="2"/>
    <rect x="380" y="30" width="130" height="80" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="445" y="65" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">3 · Roles</text>
    <text x="445" y="88" text-anchor="middle" fill="#93a6bd" style="font-size:11px">load</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="520" :y1="70" :x2="550" :y2="70" color="#f4c14a" :width="2"/>
    <rect x="560" y="30" width="140" height="80" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe"/>
    <text x="630" y="65" text-anchor="middle" fill="#e9d5ff" style="font-size:12px" font-weight="800">4 · Perms</text>
    <text x="630" y="88" text-anchor="middle" fill="#93a6bd" style="font-size:11px">gather</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="710" :y1="70" :x2="740" :y2="70" color="#f4c14a" :width="2"/>
    <rect x="750" y="30" width="155" height="80" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
    <text x="827" y="58" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="800">5 · Check</text>
    <text x="827" y="80" text-anchor="middle" fill="#eaf0f8" style="font-size:11px" class="sc-mono">orders:refund</text>
    <text x="827" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:10px">allow / 403</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="180" y="150" width="560" height="75" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c"/>
    <text x="460" y="185" text-anchor="middle" fill="#d5e0ee" style="font-size:14px" font-weight="700">Refund request → allow, or return 403 Forbidden</text>
    <text x="460" y="208" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Authorization runs on every sensitive request</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جریان یک درخواست استرداد: اول نشست یا توکن را اعتبارسنجی کنید. بعد کاربر را شناسایی کنید. نقش‌ها را بارگذاری کنید، مجوزها را جمع کنید، و در نهایت وجود ⁨orders:refund⁩ را چک کنید. اگر بود اجازه؛ وگرنه ⁨403 Forbidden⁩.

این چک روی هر درخواست حساس تکرار می‌شود—نه فقط یک‌بار هنگام لاگین. اصل بعدی این جریان را سخت‌گیرانه‌تر می‌کند: پیش‌فرض، رد است.

</div>
-->

---
layout: default
class: sc
section: Deny
---

<div class="sc-kicker">Fail Closed</div>

# Deny by Default

<div class="sc-lead">Missing permission or missing rule means <b>deny</b> — never imply allow.</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card bad sc-in" style="--d:.06s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fecaca">Fail open (dangerous)</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">“No rule found → allow”</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem; color:#fecaca">Gaps become silent access</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.14s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Fail closed</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">“No explicit allow → deny”</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem; color:#a7f3d0">Access requires a deliberate grant</div>
  </div>
</div>

<div class="sc-chip gold mt-3 sc-in" style="--d:.26s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.82rem">
  An explicit allow is necessary for access — silence is not consent
</div>

<!--
<div dir="rtl" lang="fa">

⁨Deny by default⁩ یعنی رفتار ⁨fail-closed⁩: اگر مجوز یا قاعده گم باشد، دسترسی رد می‌شود. ⁨Fail open⁩ خطرناک است—جاهای خالی تبدیل به دسترسی خاموش می‌شوند.

اجازه باید صریح باشد؛ سکوت به معنای رضایت نیست. این اصل را در کد هم حفظ کنید. و یک قاعده‌ی پیاده‌سازی حیاتی: در منطق کسب‌وکار، مجوز را چک کنید—نه نام نقش را.

</div>
-->

---
layout: default
class: sc
section: CheckPerms
---

<div class="sc-kicker">Implementation Rule</div>

# Check Permissions, Not Role Names

<div class="sc-lead">New roles can receive permissions without rewriting business logic.</div>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card bad sc-in" style="--d:.06s; padding:0.85rem">
    <div class="sc-chip bad" style="font-size:0.65rem; padding:0.05rem 0.4rem">Brittle</div>
    <pre class="sc-mono mt-3" style="margin:0; font-size:0.78rem; line-height:1.55; color:#fecaca; white-space:pre-wrap">if (role === 'admin') {
  refund(order)
}</pre>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Every new role edits every handler</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.14s; padding:0.85rem">
    <div class="sc-chip good" style="font-size:0.65rem; padding:0.05rem 0.4rem">Stable</div>
    <pre class="sc-mono mt-3" style="margin:0; font-size:0.78rem; line-height:1.55; color:#a7f3d0; white-space:pre-wrap">if (!can('orders:refund')) {
  return 403
}
refund(order)</pre>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Role edits stay in data, not code</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

کدی که فقط ⁨admin⁩ را چک می‌کند شکننده است: هر نقش جدید باید همه‌ی ⁨handler⁩ها را لمس کند. کدی که ⁨orders:refund⁩ را می‌پرسد پایدار است—نقش جدید فقط در داده مجوز می‌گیرد، بدون تغییر منطق کسب‌وکار.

بازتعریف نقش می‌شود تغییر داده، نه ⁨refactor⁩. حالا قابلیت اختیاری بعدی: سلسله‌مراتب نقش‌ها.

</div>
-->

---
layout: default
class: sc
section: Hierarchy
---

<div class="sc-kicker">Hierarchies</div>

# Role Hierarchies

<div class="sc-lead">Inheritance reduces duplication — deep trees become hard to reason about.</div>

<svg viewBox="0 0 920 240" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="60" y="85" width="160" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="140" y="115" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">viewer</text>
    <text x="140" y="138" text-anchor="middle" fill="#93a6bd" style="font-size:11px">read</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="240" :y1="120" :x2="300" :y2="120" color="#f4c14a" :width="2" flow/>
    <rect x="310" y="85" width="160" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="390" y="115" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">editor</text>
    <text x="390" y="138" text-anchor="middle" fill="#93a6bd" style="font-size:11px">+ edit</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="490" :y1="120" :x2="550" :y2="120" color="#f4c14a" :width="2" flow/>
    <rect x="560" y="85" width="160" height="70" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
    <text x="640" y="115" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">admin</text>
    <text x="640" y="138" text-anchor="middle" fill="#93a6bd" style="font-size:11px">+ delete</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <text x="460" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Benefit: less duplication · Caution: avoid deep hierarchies</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سلسله‌مراتب نقش مثل ⁨viewer → editor → admin⁩ ارث‌بری می‌آورد: ویرایشگر خواندن را هم دارد، ادمین ویرایش و حذف را. فایده، کاهش تکرار تعریف مجوز است.

هشدار: درخت‌های عمیق سخت فهمیده می‌شوند و ممیزی را تیره می‌کنند. سلسله‌مراتب کم‌عمق معمولاً کافی است. قید بعدی مهم‌تر است: جداسازی وظایف.

</div>
-->

---
layout: default
class: sc
section: SoD
---

<div class="sc-kicker">Constraints</div>

# Separation of Duties

<div class="sc-lead">Payment creator and approver must not be the same unchecked power.</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fde68a">Static separation</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">At assignment time</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Forbid holding both creator and approver roles</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#bae6fd">Dynamic separation</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">At request / session time</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">May hold both — cannot activate both together</div>
  </div>
</div>

<div class="sc-chip teal mt-3 sc-in" style="--d:.26s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.8rem">
  Fraud prevention expressed as a role constraint — not a hope in process docs
</div>

<!--
<div dir="rtl" lang="fa">

جداسازی وظایف یعنی سازنده‌ی پرداخت و تأییدکننده‌اش نباید یک قدرت کنترل‌نشده باشند. جداسازی ایستا در زمان اختصاص نقش، نگه‌داشتن هم‌زمان هر دو نقش را ممنوع می‌کند. جداسازی پویا اجازه می‌دهد هر دو را داشته باشید، ولی در یک نشست یا درخواست هر دو را با هم فعال نکنید.

این پیشگیری از تقلب است که به‌صورت قید نقش بیان شده—نه فقط امید در سند فرایند. حالا سطوح رسمی ⁨NIST⁩ را کوتاه مرور می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: NIST
---

<div class="sc-kicker">NIST Levels</div>

# Formal RBAC Levels

<div class="sc-lead">Useful labels for comparing designs — not a memorization drill.</div>

<table class="sc-table mt-2" style="font-size:0.78rem">
  <thead>
    <tr>
      <th style="width:18%">Level</th>
      <th style="width:32%">Name</th>
      <th style="width:50%">Adds</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.04s">
      <td style="color:#bae6fd">RBAC0</td>
      <td>Core model</td>
      <td>Users, roles, permissions (sessions optional)</td>
    </tr>
    <tr class="sc-in" style="--d:.08s">
      <td style="color:#fde68a">RBAC1</td>
      <td>Hierarchies</td>
      <td>Role inheritance on top of RBAC0</td>
    </tr>
    <tr class="sc-in" style="--d:.12s">
      <td style="color:#c7d2fe">RBAC2</td>
      <td>Constraints</td>
      <td>Separation of duties on top of RBAC0</td>
    </tr>
    <tr class="sc-in" style="--d:.16s">
      <td style="color:#a7f3d0">RBAC3</td>
      <td>Consolidated</td>
      <td>RBAC1 + RBAC2 together</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

سطوح ⁨NIST⁩ برچسب مقایسه‌اند، نه چیزی برای حفظ طوطی‌وار. ⁨RBAC0⁩ مدل هسته است. ⁨RBAC1⁩ سلسله‌مراتب اضافه می‌کند. ⁨RBAC2⁩ قیود مثل جداسازی وظایف را می‌آورد. ⁨RBAC3⁩ هر دو را با هم دارد.

وقتی طراحی‌ها را مقایسه می‌کنید، این برچسب‌ها کمک می‌کنند بگویید کدام قابلیت را عمداً دارید یا ندارید. حالا مقیاس واقعی محصول: چندمستأجری.

</div>
-->

---
layout: default
class: sc
section: Tenant
---

<div class="sc-kicker">Multi-Tenant</div>

# Scoped by Tenant / Workspace

<div class="sc-lead">Admin in workspace A has <b>no</b> implied authority in workspace B.</div>

<svg viewBox="0 0 920 235" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="25" width="380" height="185" rx="16" fill="rgba(125,211,252,0.08)" stroke="#7dd3fc" stroke-width="2"/>
    <text x="230" y="55" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Workspace A</text>
    <text x="230" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Ada → billing_admin</text>
    <text x="230" y="135" text-anchor="middle" fill="#a7f3d0" style="font-size:12px">Can manage billing here</text>
    <text x="230" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:12px">user_roles includes tenant_id</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="500" y="25" width="380" height="185" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="2"/>
    <text x="690" y="55" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Workspace B</text>
    <text x="690" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Ada → member only</text>
    <text x="690" y="135" text-anchor="middle" fill="#fecaca" style="font-size:12px">No admin powers implied</text>
    <text x="690" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Separate assignment row</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در ⁨multi-tenant RBAC⁩، اختصاص نقش با ⁨tenant⁩ یا ⁨workspace⁩ محدود می‌شود. آدا در فضای کاری ⁨A⁩ ممکن است ⁨billing_admin⁩ باشد، ولی همان نقش به‌طور ضمنی در فضای ⁨B⁩ قدرت نمی‌دهد.

هر اختصاص، ردیف جدا با ⁨tenant_id⁩ است. فراموش کردن این مرز، نشت داده بین مشتری‌ها می‌سازد. نوع دیگری از نقش هم وجود دارد: نقش‌های سراسری پلتفرم.

</div>
-->

---
layout: default
class: sc
section: Platform
---

<div class="sc-kicker">Platform Roles</div>

# Platform-Wide vs Tenant Roles

<div class="sc-lead">Internal support spanning tenants must be modeled separately and reviewed carefully.</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#bae6fd">Tenant roles</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Owner · admin · member · billing</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Bound inside one customer workspace</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:1rem; border-color: rgba(244,193,74,0.45)">
    <div class="sc-card-title" style="font-size:1rem; color:#fde68a">Platform-wide roles</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Internal support across tenants</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Separate model · stricter review · audit heavily</div>
  </div>
</div>

<div class="sc-chip bad mt-3 sc-in" style="--d:.26s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.8rem">
  Do not silently reuse tenant “admin” as a cross-tenant superpower
</div>

<!--
<div dir="rtl" lang="fa">

نقش‌های داخل ⁨Tenant⁩ مثل مالک، ادمین، عضو، یا صورتحساب، داخل یک فضای مشتری می‌مانند. نقش‌های سراسری پلتفرم—مثل پشتیبانی داخلی که چند ⁨Tenant⁩ را می‌بیند—باید جدا مدل شوند، سخت‌گیرانه‌تر مرور شوند، و سنگین ممیزی شوند.

هرگز «ادمین ⁨Tenant⁩» را بی‌صدا تبدیل به قدرت چندمستأجری نکنید. و حتی با نقش درست، مجوز عمل به‌تنهایی برای هر شناسه‌ی شیء کافی نیست.

</div>
-->

---
layout: default
class: sc
section: Object
---

<div class="sc-kicker">Object Scope · IDOR</div>

# Action Permission Is Not Enough

<div class="sc-lead"><span class="sc-mono">documents:edit</span> does not authorize editing <b>any</b> document ID.</div>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card bad sc-in" style="--d:.06s; padding:0.9rem">
    <div class="sc-chip bad" style="font-size:0.65rem; padding:0.05rem 0.4rem">IDOR risk</div>
    <pre class="sc-mono mt-3" style="margin:0; font-size:0.78rem; line-height:1.5; color:#fecaca; white-space:pre-wrap">can('documents:edit')
// then edit /documents/456
// no ownership check</pre>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Changing the ID bypasses intent</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.14s; padding:0.9rem">
    <div class="sc-chip good" style="font-size:0.65rem; padding:0.05rem 0.4rem">Scoped</div>
    <pre class="sc-mono mt-3" style="margin:0; font-size:0.78rem; line-height:1.5; color:#a7f3d0; white-space:pre-wrap">can('documents:edit')
&amp;&amp; owner / team / tenant
matches this document</pre>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Permission + object scope together</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨documents:edit⁩ به‌تنهایی اجازه‌ی ویرایش هر شناسه‌ی سند را نمی‌دهد. اگر فقط مجوز عمل را چک کنید و مالکیت، تیم، یا ⁨Tenant⁩ را نبینید، با ⁨IDOR⁩ روبه‌رو می‌شوید—عوض کردن ⁨ID⁩ در مسیر، نیت کنترل را دور می‌زند.

الگوی درست: مجوز عمل به‌علاوه‌ی چک محدوده‌ی شیء. ⁨RBAC⁩ می‌گوید «اصلاً مجاز به ویرایش هستی»؛ مالکیت یا رابطه می‌گوید «روی کدام شیء». برای همین مدل‌ها ترکیب می‌شوند.

</div>
-->

---
layout: default
class: sc
section: Compare
---

<div class="sc-kicker">Model Comparison</div>

# RBAC, ACL, ABAC, and ReBAC

<div class="sc-lead">Different decision bases — compose them instead of picking a religion.</div>

<table class="sc-table mt-1" style="font-size:0.68rem">
  <thead>
    <tr>
      <th style="width:14%">Model</th>
      <th style="width:28%">Decision basis</th>
      <th style="width:30%">Good fit</th>
      <th style="width:28%">Caution</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.04s">
      <td style="color:#fde68a">RBAC</td>
      <td>Job-function roles</td>
      <td>Stable org functions</td>
      <td>Role explosion</td>
    </tr>
    <tr class="sc-in" style="--d:.08s">
      <td style="color:#bae6fd">ACL</td>
      <td>Per-object entries</td>
      <td>Ad-hoc sharing</td>
      <td>List sprawl</td>
    </tr>
    <tr class="sc-in" style="--d:.12s">
      <td style="color:#c7d2fe">ABAC</td>
      <td>Attribute rules</td>
      <td>Context-heavy decisions</td>
      <td>Opaque policies</td>
    </tr>
    <tr class="sc-in" style="--d:.16s">
      <td style="color:#a7f3d0">ReBAC</td>
      <td>Relationships</td>
      <td>Ownership / membership graphs</td>
      <td>Graph complexity</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

جدول مقایسه: ⁨RBAC⁩ بر اساس نقش شغلی تصمیم می‌گیرد و برای کارکردهای پایدار خوب است، ولی خطر انفجار نقش دارد. ⁨ACL⁩ روی هر شیء ورودی دارد—برای اشتراک موردی عالی است، ولی لیست‌ها پخش می‌شوند.

⁨ABAC⁩ از ویژگی‌ها و زمینه تصمیم می‌گیرد؛ قدرتمند است ولی سیاست‌ها می‌توانند مات شوند. ⁨ReBAC⁩ روی روابط مثل مالکیت و عضویت کار می‌کند و در مقیاس می‌تواند پیچیده‌ی گرافی شود. این‌ها رقیب نیستند—لایه‌اند. الگوی عملی ترکیب را ببینیم.

</div>
-->

---
layout: default
class: sc
section: Combine
---

<div class="sc-kicker">Practical Pattern</div>

# Combining Access-Control Models

<div class="sc-lead">RBAC for broad job functions — ownership, attributes, or relationships for specific objects.</div>

<svg viewBox="0 0 920 220" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="40" width="250" height="140" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2"/>
    <text x="165" y="95" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">RBAC</text>
    <text x="165" y="130" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Broad job functions</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="310" :y1="110" :x2="370" :y2="110" color="#5eead4" :width="2" flow/>
    <rect x="390" y="40" width="490" height="140" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2"/>
    <text x="635" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Object-specific layer</text>
    <text x="635" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Ownership · attributes · relationships</text>
    <text x="635" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Which document / team / tenant?</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

الگوی عملی منبع: ⁨RBAC⁩ برای کارکردهای شغلی درشت؛ بعد لایه‌ی شیءمحور با مالکیت، ویژگی، یا رابطه برای این‌که کدام سند، تیم، یا ⁨Tenant⁩. سؤال طراحی «کدام مدل؟» نیست؛ «کدام لایه کدام تصمیم را می‌گیرد؟» است.

حالا به پیاده‌سازی داده برگردیم: جداول و جستجوی مجوز چگونه شکل می‌گیرند؟

</div>
-->

---
layout: default
class: sc
section: Schema
---

<div class="sc-kicker">Data Model</div>

# Tables and Permission Lookup

<div class="sc-lead">Users, roles, permissions, plus join tables — tenant on assignments when needed.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="20" y="30" width="150" height="55" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="95" y="63" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">users</text>
  </g>
  <g class="sc-in" style="--d:.09s">
    <rect x="210" y="30" width="150" height="55" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="285" y="63" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">roles</text>
  </g>
  <g class="sc-in" style="--d:.13s">
    <rect x="400" y="30" width="170" height="55" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
    <text x="485" y="63" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">permissions</text>
  </g>
  <g class="sc-in" style="--d:.17s">
    <rect x="620" y="30" width="280" height="55" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc"/>
    <text x="760" y="63" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">user_roles (+ tenant_id)</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="210" y="120" width="360" height="55" rx="10" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe"/>
    <text x="390" y="153" text-anchor="middle" fill="#e9d5ff" style="font-size:13px" font-weight="800">role_permissions</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="140" y="200" width="640" height="40" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c"/>
    <text x="460" y="225" text-anchor="middle" fill="#93a6bd" style="font-size:12px" class="sc-mono">JOIN user_roles → role_permissions → permissions</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مدل داده معمولاً شامل ⁨users⁩، ⁨roles⁩، ⁨permissions⁩، به‌علاوه‌ی ⁨user_roles⁩ و ⁨role_permissions⁩ است. جایی که چندمستأجری دارید، ⁨tenant_id⁩ را روی اختصاص نقش بگذارید—نه فقط در نام نقش.

جستجوی مجوز یک ⁨JOIN⁩ از نقش‌های کاربر به مجوزهای نقش است. برای کاهش تأخیر، تیم‌ها اغلب این مجموعه را کش می‌کنند—و همان‌جا دام تازگی ظاهر می‌شود.

</div>
-->

---
layout: default
class: sc
section: Cache
---

<div class="sc-kicker">Caching Trade-off</div>

# Fast Lookups vs Stale Access

<div class="sc-lead">Caches and long-lived JWT role claims speed checks — and delay revocation.</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card good sc-in" style="--d:.06s; padding:1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#a7f3d0">Latency win</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Avoid DB joins on every request</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Cached permission sets feel instant</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.14s; padding:1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fecaca">Stale risk</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Revoked access may linger in cache</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">JWT role claims live until expiry</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

کش کردن مجموعه‌ی مجوز، تأخیر را کم می‌کند و از ⁨JOIN⁩ روی هر درخواست می‌کاهد. هزینه‌اش تازگی است: ابطال ممکن است با تأخیر برسد. اگر نقش‌ها داخل ⁨JWT⁩ با عمر بلند بنشینند، تا انقضا دسترسی قدیمی زنده می‌ماند.

پس سرعت ارزان نیست—پنجره‌ی خطر می‌سازد. برای ابطال سریع باید عمداً طراحی کنید.

</div>
-->

---
layout: default
class: sc
section: Revoke
---

<div class="sc-kicker">Fast Revocation</div>

# Strategies When Access Must Die Quickly

<div class="sc-lead">Short lifetimes, invalidation, versions, fresh sensitive checks, deny lists.</div>

<div class="sc-grid-3 mt-2" style="gap:0.5rem">
  <div class="sc-card sc-in" style="--d:.05s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#bae6fd">Short lifetimes</div>
    <div class="sc-card-sub mt-2" style="font-size:0.75rem">Tokens / cache TTLs expire soon</div>
  </div>
  <div class="sc-card sc-in" style="--d:.09s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#fde68a">Cache invalidation</div>
    <div class="sc-card-sub mt-2" style="font-size:0.75rem">Drop entries on role change</div>
  </div>
  <div class="sc-card sc-in" style="--d:.13s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#c7d2fe">Permission version</div>
    <div class="sc-card-sub mt-2" style="font-size:0.75rem">Bump per-user version on revoke</div>
  </div>
  <div class="sc-card sc-in" style="--d:.17s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#a7f3d0">Fresh sensitive checks</div>
    <div class="sc-card-sub mt-2" style="font-size:0.75rem">Re-read source of truth for money moves</div>
  </div>
  <div class="sc-card sc-in" style="--d:.21s; padding:0.75rem; grid-column: span 2">
    <div class="sc-card-title" style="font-size:0.88rem; color:#fecaca">Deny list for urgent revocation</div>
    <div class="sc-card-sub mt-2" style="font-size:0.75rem">Block a principal immediately while caches catch up</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

استراتژی‌های ابطال سریع: عمر کوتاه برای توکن و کش؛ ابطال فوری کش هنگام تغییر نقش؛ نسخه‌ی مجوز به‌ازای کاربر که با ابطال بالا می‌رود؛ برای اعمال حساس، چک تازه از منبع حقیقت؛ و در فوریت، ⁨deny list⁩ تا وقتی کش‌ها برسند، ⁨principal⁩ را فوری مسدود کند.

بدون این‌ها، «حذف نقش» فقط روی کاغذ است. حالا به بیماری کلاسیک ⁨RBAC⁩ می‌رسیم: انفجار نقش.

</div>
-->

---
layout: default
class: sc
section: Explosion
---

<div class="sc-kicker">Role Explosion</div>

# Do Not Encode Context as Roles

<div class="sc-lead">Support-agent-with-export is often a scope problem — not a new role forever.</div>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card bad sc-in" style="--d:.06s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">Explosion path</div>
    <div class="sc-mono mt-2" style="font-size:0.72rem; color:#fecaca; line-height:1.65">
      support_agent<br>
      support_agent_export<br>
      support_agent_export_eu<br>
      support_agent_export_eu_team_a
    </div>
  </div>
  <div class="sc-card good sc-in" style="--d:.14s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#a7f3d0">Keep roles lean</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Role = job function</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Region / team / customer = scope or attribute</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Export may be a permission, not a role clone</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

مثال کلاسیک: از ⁨support_agent⁩ شروع می‌کنید، بعد ⁨support_agent_export⁩، بعد نسخه‌ی اروپا، بعد تیم ⁨A⁩—تا نقش‌ها از کاربران بیشتر شوند. ریشه‌ی مشکل این است که زمینه—منطقه، تیم، مشتری—داخل نام نقش کد شده.

نقش را کارکرد شغلی نگه دارید؛ تفاوت‌های زمینه‌ای را با محدوده یا ویژگی حل کنید. خروجی گرفتن ممکن است یک مجوز اضافه باشد، نه نقش همزاد بی‌پایان. بیماری خواهرِ این موضوع: خزش دسترسی.

</div>
-->

---
layout: default
class: sc
section: Creep
---

<div class="sc-kicker">Least Privilege</div>

# Permission Creep

<div class="sc-lead">Elevated access after incidents or team moves tends to linger.</div>

<div class="sc-grid-2 mt-2" style="gap:0.55rem">
  <div class="sc-card bad sc-in" style="--d:.06s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">How creep happens</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Incident grants never rolled back</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Team-move residue stays assigned</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.14s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#a7f3d0">Countermeasures</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Regular access reviews</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Expiring temporary access</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Automatic role changes on moves</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Audit trails of grants</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

خزش دسترسی یعنی بعد از حادثه یا جابه‌جایی تیم، دسترسی ارتقایافته می‌ماند. نقش‌ها فقط بزرگ می‌شوند مگر این‌که عمداً جمع شوند.

مقابله: مرور منظم دسترسی، دسترسی موقت با انقضا، تغییر خودکار نقش هنگام جابه‌جایی، و ردپای ممیزی برای اعطاها. حداقل دسترسی یک اصل است؛ ⁨RBAC⁩ فقط وقتی به آن می‌رسد که نقش‌ها منضبط بمانند. حالا روی شیوه‌های اجرا و ممیزی جمع می‌شویم.

</div>
-->

---
layout: default
class: sc
section: Audit
---

<div class="sc-kicker">Enforcement Practices</div>

# Auditing and Server-Side Control

<div class="sc-lead">Logs, reasons, centralized AuthZ, and tests — enforcement stays on the server.</div>

<div class="sc-grid-3 mt-2" style="gap:0.5rem">
  <div class="sc-card sc-in" style="--d:.05s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#bae6fd">Append-only audit logs</div>
    <div class="sc-card-sub mt-2" style="font-size:0.75rem">Who changed which role / grant</div>
  </div>
  <div class="sc-card sc-in" style="--d:.09s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#fde68a">Reasons for privilege</div>
    <div class="sc-card-sub mt-2" style="font-size:0.75rem">Record why elevated access was given</div>
  </div>
  <div class="sc-card sc-in" style="--d:.13s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#a7f3d0">Server-side enforcement</div>
    <div class="sc-card-sub mt-2" style="font-size:0.75rem">UI hiding is not security</div>
  </div>
  <div class="sc-card sc-in" style="--d:.17s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#c7d2fe">Centralize AuthZ logic</div>
    <div class="sc-card-sub mt-2" style="font-size:0.75rem">One place to reason and test</div>
  </div>
  <div class="sc-card sc-in" style="--d:.21s; padding:0.75rem; grid-column: span 2">
    <div class="sc-card-title" style="font-size:0.88rem; color:#99f6e4">Explicit authorization tests</div>
    <div class="sc-card-sub mt-2" style="font-size:0.75rem">Assert allow and deny paths for critical actions</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

شیوه‌های اجرا: لاگ ممیزی فقط‌افزودنی برای تغییر نقش و اعطا؛ ثبت دلیل برای دسترسی ممتاز؛ اجرای سمت‌سرور—پنهان کردن دکمه در فرانت‌اند امنیت نیست؛ منطق ⁨AuthZ⁩ متمرکز تا قابل استدلال و تست باشد؛ و تست‌های صریح برای مسیرهای اجازه و رد روی اعمال بحرانی.

بدون این‌ها، مدل زیبا روی کاغذ می‌ماند و در پروداکشن سوراخ می‌شود. چک‌لیست اشتباهات رایج را جمع کنیم.

</div>
-->

---
layout: default
class: sc
section: Mistakes
---

<div class="sc-kicker">Checklist</div>

# Common Mistakes

<div class="sc-lead">Seven failure patterns that keep showing up in real systems.</div>

<div class="sc-list cons mt-2" style="gap:0.35rem">
  <div class="item sc-in" style="--d:.04s; font-size:0.95rem; padding:0.45rem 0.7rem 0.45rem 2rem !important">Role-name checks inside business code</div>
  <div class="item sc-in" style="--d:.08s; font-size:0.95rem; padding:0.45rem 0.7rem 0.45rem 2rem !important">Missing tenant or object-scope checks</div>
  <div class="item sc-in" style="--d:.12s; font-size:0.95rem; padding:0.45rem 0.7rem 0.45rem 2rem !important">Frontend-only enforcement</div>
  <div class="item sc-in" style="--d:.16s; font-size:0.95rem; padding:0.45rem 0.7rem 0.45rem 2rem !important">Deep role hierarchies</div>
  <div class="item sc-in" style="--d:.2s; font-size:0.95rem; padding:0.45rem 0.7rem 0.45rem 2rem !important">Stale permission caches / JWT claims</div>
  <div class="item sc-in" style="--d:.24s; font-size:0.95rem; padding:0.45rem 0.7rem 0.45rem 2rem !important">Role explosion from contextual attributes</div>
  <div class="item sc-in" style="--d:.28s; font-size:0.95rem; padding:0.45rem 0.7rem 0.45rem 2rem !important">Unreviewed grants that never expire</div>
</div>

<!--
<div dir="rtl" lang="fa">

چک‌لیست اشتباهات رایج: چک نام نقش در کد کسب‌وکار؛ نبود چک ⁨Tenant⁩ یا محدوده‌ی شیء؛ اتکا به اجرای فقط فرانت‌اند؛ سلسله‌مراتب عمیق؛ کش یا ادعای ⁨JWT⁩ کهنه؛ انفجار نقش از ویژگی‌های زمینه‌ای؛ و اعطاهای بی‌مرور که هرگز منقضی نمی‌شوند.

اگر فقط یکی را درست کنید، معمولاً «مجوز را چک کنید، نه نقش را» به‌علاوه‌ی محدوده‌ی شیء، بیشترین سود را می‌دهد. اسلاید آخر جمع‌بندی است.

</div>
-->

---
layout: default
class: sc
section: Close
---

<div class="sc-kicker">Summary</div>

# RBAC Closing Checklist

<div class="sc-lead">Indirection, deny by default, permission checks, scope, duties, continuous review.</div>

<div class="sc-grid-2 mt-1" style="gap:0.45rem">
  <div class="sc-card sc-in" style="--d:.05s; padding:0.55rem 0.75rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#bae6fd">Users → roles → permissions</div>
  </div>
  <div class="sc-card sc-in" style="--d:.08s; padding:0.55rem 0.75rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#fecaca">Deny by default</div>
  </div>
  <div class="sc-card sc-in" style="--d:.11s; padding:0.55rem 0.75rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#a7f3d0">Check permissions, not role names</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.55rem 0.75rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#fde68a">Scope by tenant and object</div>
  </div>
  <div class="sc-card sc-in" style="--d:.17s; padding:0.55rem 0.75rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#c7d2fe">Separate duties where needed</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.55rem 0.75rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#99f6e4">Review and revoke continuously</div>
  </div>
</div>

<div class="sc-chip gold mt-3 sc-in" style="--d:.28s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.8rem">
  RBAC manages who can do what at scale — only if you keep roles lean and enforcement honest
</div>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی: کاربر به نقش به مجوز؛ پیش‌فرض رد؛ در کد مجوز را چک کنید نه نام نقش؛ با ⁨Tenant⁩ و شیء محدود کنید؛ جایی که لازم است وظایف را جدا کنید؛ و دسترسی را پیوسته مرور و ابطال کنید.

⁨RBAC⁩ فقط وقتی «چه کسی چه کاری می‌تواند بکند» را در مقیاس مدیریت می‌کند که نقش‌ها لاغر بمانند و اجرا سمت‌سرور صادق باشد. ممنون که همراه بودید؛ اگر تجربه‌ی انفجار نقش یا ابطال سریع در سیستم‌تان دارید، در نظرات بنویسید.

</div>
-->
