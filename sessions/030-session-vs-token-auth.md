---
theme: default
title: Session vs Token Authentication
info: |
  Session-Based vs. Token-Based Authentication — System Design Fundamentals, Session 30.
  A Persian-narrated educational video covering HTTP statelessness and identity proof,
  session mechanics and cookie hardening, session scaling patterns, opaque tokens vs JWTs,
  access/refresh lifecycles, browser storage risks, architectural trade-offs, selection
  heuristics, hybrid BFF patterns, and a production security checklist.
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
  ogTitle: Session-Based vs. Token-Based Authentication
  ogDescription: State Location · Revocation Dynamics · Security Boundaries in Distributed Systems
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 52%">
<div class="sc-kicker">System Design Foundations · Session 30</div>
<h1 style="font-size: 2.15rem; line-height: 1.05">Session-Based vs.<br>Token-Based Authentication</h1>
<div class="mt-3 text-base muted leading-snug">State Location · Revocation Dynamics · Security Boundaries in Distributed Systems</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip teal" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Sessions</span>
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">JWTs</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">Revocation</span>
<span class="sc-chip good" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">BFF</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 420 280" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="16" y="36" width="180" height="150" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
<rect x="58" y="62" width="96" height="52" rx="10" fill="rgba(21,35,56,0.95)" stroke="#99f6e4" stroke-width="1.6" />
<ScArrow :x1="88" :y1="88" :x2="124" :y2="88" color="#99f6e4" :width="3" />
<circle cx="132" cy="88" r="7" fill="none" stroke="#99f6e4" stroke-width="2.4"/>
<text x="106" y="140" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Server Session</text>
<text x="106" y="162" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">stateful anchor</text>
</g>
<g class="sc-in" style="--d:.22s">
<text x="210" y="112" text-anchor="middle" fill="#93a6bd" style="font-size: 22px" font-weight="700">vs</text>
</g>
<g class="sc-in" style="--d:.32s">
<rect x="224" y="36" width="180" height="150" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<rect x="258" y="62" width="112" height="52" rx="10" fill="rgba(21,35,56,0.95)" stroke="#fde68a" stroke-width="1.6" />
<text x="314" y="94" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Bearer ···</text>
<text x="314" y="140" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Signed Token</text>
<text x="314" y="162" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">cryptographic pass</text>
</g>
<g class="sc-in" style="--d:.48s">
<rect x="40" y="214" width="340" height="42" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="210" y="241" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="600">Where state lives · how fast you can revoke</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام، خوش اومدید به جلسه‌ی سی‌اُم از System Design Foundations. موضوع این ویدیو مقایسه‌ی Session-Based Authentication با Token-Based Authentication هست.

بعد از لاگین، HTTP خودش هویت رو به خاطر نمی‌سپاره. سؤال واقعی این نیست که «Session مقیاس‌پذیر نیست و Token هست». هر دو مقیاس می‌پذیرن. سؤال مهندسی اینه: وضعیت احراز هویت کجا زندگی می‌کنه، چقدر سریع می‌تونید باطلش کنید، و مرز امنیتی برای مرورگر، موبایل و سرویس‌ها کجاست.

توی حدود ۱۲ تا ۱۵ دقیقه‌ی آینده، مکانیک Session و سخت‌کاری Cookie، معماری‌های مقیاس‌دهی، JWT و چرخه‌ی Access و Refresh، ریسک ذخیره‌سازی توی مرورگر، مبادله‌های واقعی معماری، و الگوی Backend-for-Frontend رو می‌بینیم. هدف اینه که انتخاب رو بر اساس محل State و دینامیک Revocation انجام بدید، نه بر اساس شعار مقیاس‌پذیری.

</div>
-->

---
layout: default
class: sc
section: Core Problem
---

<div class="sc-kicker">Problem · Stateless HTTP</div>

# The Core Problem: Preserving Identity Over Stateless HTTP

<div class="sc-lead">Login once. Prove identity on every subsequent request.</div>

<svg viewBox="0 0 920 168" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="20" y="28" width="130" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="85" y="60" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">Client</text>
<text x="85" y="80" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">browser / app</text>
</g>
<g class="sc-in" style="--d:.14s">
<ScArrow :x1="160" :y1="55" :x2="250" :y2="55" color="#5eead4" :width="2.2" flow />
<text x="205" y="42" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">login once</text>
</g>
<g class="sc-in" style="--d:.22s">
<rect x="270" y="28" width="150" height="70" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="345" y="60" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Auth Server</text>
<text x="345" y="80" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">issues proof</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="160" :y1="120" :x2="430" :y2="120" color="#f4c14a" :width="2" dashed />
<text x="295" y="110" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">Req 1 · 2 · 3 → Who is this?</text>
<rect x="460" y="95" width="200" height="50" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="560" y="126" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Present proof each call</text>
</g>
</svg>

<div class="mt-3 sc-in" style="--d:.28s; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 0.55rem">
<div class="sc-card" style="padding: 0.7rem 0.65rem; text-align: center; min-height: 3.1rem; display: flex; align-items: center; justify-content: center">
<div style="font-size: 0.88rem; font-weight: 700; color: #99f6e4; line-height: 1.3">Identity proof</div>
</div>
<div class="sc-card" style="padding: 0.7rem 0.65rem; text-align: center; min-height: 3.1rem; display: flex; align-items: center; justify-content: center">
<div style="font-size: 0.88rem; font-weight: 700; color: #fde68a; line-height: 1.3">Expiry</div>
</div>
<div class="sc-card" style="padding: 0.7rem 0.65rem; text-align: center; min-height: 3.1rem; display: flex; align-items: center; justify-content: center">
<div style="font-size: 0.88rem; font-weight: 700; color: #fda4af; line-height: 1.3">Theft prevention</div>
</div>
<div class="sc-card" style="padding: 0.7rem 0.65rem; text-align: center; min-height: 3.1rem; display: flex; align-items: center; justify-content: center">
<div style="font-size: 0.88rem; font-weight: 700; color: #c7d2fe; line-height: 1.3">Client suitability</div>
</div>
<div class="sc-card" style="padding: 0.7rem 0.65rem; text-align: center; min-height: 3.1rem; display: flex; align-items: center; justify-content: center; grid-column: span 2">
<div style="font-size: 0.88rem; font-weight: 700; color: #a7f3d0; line-height: 1.3">Instant revocation</div>
</div>
</div>

<!--
<div dir="rtl">

HTTP به‌صورت پیش‌فرض Stateless هست. هر درخواست جداست و سرور به‌تنهایی یادش نمی‌مونه که قبلاً لاگین کردید. برای همین کلاینت یه بار Credential می‌فرسته، سرور احراز هویت یه اثبات صادر می‌کنه، و از اون به بعد روی درخواست‌های ۱ و ۲ و ۳ همون اثبات باید دوباره ارائه بشه. وگرنه سؤال تکراری سرور اینه: «این کیه؟».

اون اثبات هویت باید چند چیز رو پوشش بده. هویت رو ثابت کنه، تاریخ انقضا داشته باشه، در برابر سرقت تا جایی که ممکنه مقاوم باشه، با نوع کلاینت جور باشه، مرورگر، موبایل، یا ماشین، و در صورت نیاز قابل ابطال فوری باشه.

همین پنج معیار، انتخاب بین Session و Token رو هدایت می‌کنن. مرورگر، اپ بومی و فراخوانی سرویس‌به‌سرویس الزام‌های متفاوتی دارن. یه الگوی واحد برای همه کلاینت‌ها معمولاً غلطه.

</div>
-->

---
layout: default
class: sc
section: Sessions
---

<div class="sc-kicker">Sessions · Server State</div>

# Session-Based Architecture: State on the Server

<div class="sc-lead">Client holds a claim ticket. Server holds the full session record.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.75rem; align-items: start">
<div>
<svg viewBox="0 0 440 210" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="10" y="70" width="100" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="60" y="100" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Browser</text>
<text x="60" y="120" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">cookie ticket</text>
</g>
<g class="sc-in" style="--d:.16s">
<ScArrow :x1="120" :y1="105" :x2="170" :y2="105" color="#5eead4" :width="2.2" flow />
</g>
<g class="sc-in" style="--d:.22s">
<rect x="190" y="70" width="100" height="70" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="240" y="100" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">App</text>
<text x="240" y="120" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">lookup</text>
</g>
<g class="sc-in" style="--d:.3s">
<ScArrow :x1="300" :y1="105" :x2="350" :y2="105" color="#f4c14a" :width="2.2" flow />
</g>
<g class="sc-in" style="--d:.36s">
<rect x="370" y="70" width="60" height="70" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="1.8" />
<text x="400" y="100" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">Redis</text>
<text x="400" y="120" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">store</text>
</g>
<g class="sc-in" style="--d:.44s">
<rect x="40" y="20" width="360" height="32" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.3" />
<text x="220" y="41" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Random Session ID cookie · claim ticket only</text>
</g>
</svg>
<div class="sc-card good sc-in mt-2" style="--d:.5s; padding: 0.65rem 0.85rem">
<div style="font-size: 0.9rem; color: #a7f3d0; font-weight: 700">Best practice: store the <span style="color:#fde68a">hash</span> of the Session ID (e.g. Argon2id / keyed hash) — not the raw value</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding: 0.75rem 0.9rem">
<div class="sc-chip gold" style="font-size: 0.68rem; padding: 0.06rem 0.45rem">Server session record</div>
<div class="sc-list mt-3" style="gap: 0.28rem">
<div class="item" style="font-size: 0.88rem; padding: 0.35rem 0.6rem 0.35rem 1.85rem !important">User ID · Tenant</div>
<div class="item" style="font-size: 0.88rem; padding: 0.35rem 0.6rem 0.35rem 1.85rem !important">Device / client metadata</div>
<div class="item" style="font-size: 0.88rem; padding: 0.35rem 0.6rem 0.35rem 1.85rem !important">Created · Last Seen</div>
<div class="item" style="font-size: 0.88rem; padding: 0.35rem 0.6rem 0.35rem 1.85rem !important">Expiry</div>
<div class="item" style="font-size: 0.88rem; padding: 0.35rem 0.6rem 0.35rem 1.85rem !important">Revocation state</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

توی معماری مبتنی بر Session، کلاینت فقط یه بلیت ادعا نگه می‌داره. یه Session ID تصادفی داخل Cookie. رکورد کامل، شناسه‌ی کاربر، Tenant، دستگاه، زمان ساخت، آخرین بازدید، انقضا و وضعیت ابطال، روی سرور توی Session Store مثل Redis ذخیره می‌شه.

جریان ساده‌ست. مرورگر Cookie رو می‌فرسته، اپلیکیشن Session ID رو می‌خونه، و وضعیت رو از Store بازیابی می‌کنه. بهترین کار اینه که توی دیتابیس یا Redis، Hash همون Session ID رو ذخیره کنید، نه مقدار خام رو. اگه انبار سشن نشت کنه، مهاجم نباید بتونه با کپی کردن شناسه‌ها مستقیم وارد بشه.

پس Session مثل کلید گاوصندوق نیست که همه‌چیز رو داخل خودش حمل کنه. بلیت ادعاست و حقیقت روی سرور می‌مونه. همین ویژگی، ابطال فوری رو ساده می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Cookies
---

<div class="sc-kicker">Cookies · Hardening</div>

# Hardening Browser Cookies: Production Flags

<div class="sc-lead">A session cookie without the right flags is an open attack surface.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.7rem; align-items: start">
<div>
<table class="sc-table flat" style="font-size: 0.78rem">
<thead>
<tr>
<th style="width:28%">Flag</th>
<th>Effect</th>
</tr>
</thead>
<tbody>
<tr><td style="color:#99f6e4">Secure</td><td>Send only over HTTPS</td></tr>
<tr><td style="color:#99f6e4">HttpOnly</td><td>Block JS access · reduce XSS theft</td></tr>
<tr><td style="color:#fde68a">SameSite=Lax / Strict</td><td>Reduce CSRF · Lax is the safe default</td></tr>
<tr><td style="color:#c7d2fe">Path=/ · __Host-</td><td>Host-only cookie discipline</td></tr>
<tr><td style="color:#a7f3d0">Max-Age / Expires</td><td>Absolute / idle timeouts</td></tr>
</tbody>
</table>
<div class="sc-card bad sc-in mt-2" style="--d:.28s; padding: 0.55rem 0.75rem">
<div style="font-size: 0.82rem; color: #fecaca; font-weight: 700">SameSite alone ≠ complete CSRF defense for sensitive mutations — keep CSRF tokens / double-submit where needed</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.75rem 0.9rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.68rem; padding: 0.06rem 0.45rem">Hardened Set-Cookie</div>
<pre class="sc-mono mt-3" style="font-size: 0.72rem; line-height: 1.55; color: #eaf0f8; margin: 0; white-space: pre-wrap">Set-Cookie: __Host-sid=…;
  Secure; HttpOnly;
  SameSite=Lax;
  Path=/; Max-Age=3600</pre>
<div class="mt-3 sc-list" style="gap: 0.2rem">
<div class="item" style="font-size: 0.8rem; padding: 0.3rem 0.55rem 0.3rem 1.7rem !important">Rotate on login / privilege change</div>
<div class="item" style="font-size: 0.8rem; padding: 0.3rem 0.55rem 0.3rem 1.7rem !important">Invalidate on logout / breach</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

Cookie سشن بدون پرچم‌های درست، سطح حمله‌ی بازِ. Secure یعنی فقط روی HTTPS ارسال بشه. HttpOnly دسترسی JavaScript رو قطع می‌کنه و سرقت از مسیر XSS رو سخت‌تر می‌کنه. SameSite=Lax یا Strict ریسک CSRF رو کم می‌کنه. Lax معمولاً پیش‌فرض امن و عملیه.

پیشوند `__Host-` به‌همراه `Path=/` و بدون Domain، انضباط سخت‌گیرانه‌ی Host-only می‌ده. Max-Age و Expires مهلت مطلق یا بی‌فعالیتی رو تنظیم می‌کنن. توی لاگین و تغییر سطح دسترسی، Session ID رو بچرخونید. توی خروج یا رخداد امنیتی، باطل کنید.

نکته‌ی مهم: SameSite به‌تنهایی برای همه‌ی جهش‌های حساس کافی نیست. برای عملیات حساس هنوز به CSRF Token یا الگوی Double-Submit نیاز دارید. پرچم‌ها لایه‌ی اولن، نه کل دفاع.

</div>
-->

---
layout: default
class: sc
section: Scaling Sessions
---

<div class="sc-kicker">Sessions · Scaling</div>

# Scaling Session Storage: Operational Patterns

<div class="sc-lead">Sessions scale. The myth is that they do not.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.75rem 0.85rem">
<div class="sc-chip" style="font-size: 0.68rem; padding: 0.06rem 0.45rem; border-color: rgba(251,113,133,0.45); color: #fda4af">Single memory</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">Process RAM</div>
<div class="sc-card-sub mt-1" style="font-size: 0.82rem">Simple · fragile · lost on restart · no horizontal scale</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.75rem 0.85rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.68rem; padding: 0.06rem 0.45rem">Sticky sessions</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">LB affinity</div>
<div class="sc-card-sub mt-1" style="font-size: 0.82rem">Load-balancer lock-in · hard failover · uneven load</div>
</div>
<div class="sc-card good sc-in" style="--d:.2s; padding: 0.75rem 0.85rem">
<div class="sc-chip good" style="font-size: 0.68rem; padding: 0.06rem 0.45rem">Shared store</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">Redis / DB</div>
<div class="sc-card-sub mt-1" style="font-size: 0.82rem">Standard production · any node can validate · ultra-fast lookups</div>
</div>
<div class="sc-card sc-in" style="--d:.26s; padding: 0.75rem 0.85rem; border-color: rgba(165,180,252,0.4)">
<div class="sc-chip" style="font-size: 0.68rem; padding: 0.06rem 0.45rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">Replicated store</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">Multi-DC</div>
<div class="sc-card-sub mt-1" style="font-size: 0.82rem">Geo replication · higher operational complexity</div>
</div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.36s; padding: 0.65rem 0.95rem; text-align: center; border-color: rgba(94,234,212,0.4)">
<div style="font-size: 0.95rem; color: #99f6e4; font-weight: 700">Bottlenecks are usually DB queries &amp; business logic — not session lookups</div>
</div>

<!--
<div dir="rtl">

یه افسانه‌ی رایج می‌گه Session مقیاس نمی‌پذیره. واقعیت اینه که هر دو الگو مقیاس می‌پذیرن. فرق توی محل State و هزینه‌ی عملیاتیِ.

چهار تا الگوی عملیاتی. حافظه‌ی تک‌سرور ساده‌ست ولی شکننده‌ست و با Restart از بین می‌ره. Sticky Sessions کلاینت رو به یه نود قفل می‌کنه. Failover سخت می‌شه و توزیع بار نابرابر می‌شه. انبار مشترک مثل Redis رویکرد استاندارد production هست. هر نود می‌تونه سشن رو اعتبارسنجی کنه و جستجو فوق‌العاده سریعه. انبار تکرارشده برای چند مرکز داده پیچیدگی عملیاتی بیشتری داره.

توی عمل گلوگاه سیستم معمولاً کوئری دیتابیس و منطق کسب‌وکارِ، نه خوندن Session از Redis. پس «سشن مقیاس نمی‌شه» رو کنار بذارید و بپرسید State کجا باید باشه.

</div>
-->

---
layout: default
class: sc
section: Tokens
---

<div class="sc-kicker">Tokens · Self-Contained Proofs</div>

# Token-Based Architecture: Self-Contained Proofs

<div class="sc-lead">Not every token is a JWT — opaque references and signed JWTs differ sharply.</div>

<svg viewBox="0 0 920 150" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="10" y="40" width="95" height="60" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="57" y="75" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Client</text>
</g>
<g class="sc-in" style="--d:.14s">
<ScArrow :x1="115" :y1="70" :x2="155" :y2="70" color="#5eead4" :width="2" flow />
</g>
<g class="sc-in" style="--d:.2s">
<rect x="175" y="40" width="120" height="60" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="235" y="67" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">Auth Server</text>
<text x="235" y="86" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">signs JWT</text>
</g>
<g class="sc-in" style="--d:.28s">
<ScArrow :x1="305" :y1="70" :x2="350" :y2="70" color="#f4c14a" :width="2" flow />
<text x="330" y="55" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">Bearer</text>
</g>
<g class="sc-in" style="--d:.34s">
<rect x="370" y="40" width="110" height="60" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="425" y="67" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">API</text>
<text x="425" y="86" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">verify key</text>
</g>
<g class="sc-in" style="--d:.42s">
<ScArrow :x1="490" :y1="70" :x2="535" :y2="70" color="#34d399" :width="2" flow />
</g>
<g class="sc-in" style="--d:.48s">
<rect x="555" y="30" width="350" height="80" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="1.6" />
<text x="730" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">Cryptographic verify · no DB lookup required</text>
<text x="730" y="88" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Authorization: Bearer &lt;token&gt;</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.7rem">
<div class="sc-card sc-in" style="--d:.2s; padding: 0.75rem 0.9rem">
<div class="sc-chip" style="font-size: 0.68rem; padding: 0.06rem 0.45rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">Opaque reference</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">Random handle</div>
<div class="sc-card-sub mt-1" style="font-size: 0.85rem">Server must introspect / look up · central control · easier revoke</div>
</div>
<div class="sc-card sc-in" style="--d:.28s; padding: 0.75rem 0.9rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.68rem; padding: 0.06rem 0.45rem">Self-contained JWT</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">Signed claims</div>
<div class="sc-card-sub mt-1" style="font-size: 0.85rem">Local verify with public key · trades lookups for key mgmt &amp; revoke complexity</div>
</div>
</div>

<!--
<div dir="rtl">

توی معماری توکنی، کلاینت بعد از احراز هویت یه اثبات می‌گیره و توی درخواست‌های بعدی با `Authorization: Bearer` اون رو می‌فرسته. اگه اثبات JWT خودمتکی باشه، API می‌تونه با کلید عمومی امضا رو از نظر رمزنگاری بررسی کنه. بدون مراجعه به دیتابیس توی مسیر داغ.

ولی همه‌ی توکن‌ها JWT نیستن. Opaque Token فقط یه هندل تصادفیه. سرور باید Introspection یا جستجو انجام بده. در عوض کنترل مرکزی و ابطال آسون‌تره.

پس مبادله روشنه. توکن خودمتکی جستجوی مرکزی رو کم می‌کنه، ولی مدیریت کلید و پیچیدگی Revocation رو زیاد می‌کنه. انتخاب بین مرجع مات و JWT امضاشده، انتخاب محل حقیقتِ.

</div>
-->

---
layout: default
class: sc
section: JWT Anatomy
---

<div class="sc-kicker">JWT · Structure &amp; Claims</div>

# Anatomy of a JWT: Structure &amp; Essential Claims

<div class="sc-lead">Three Base64Url parts. Encoded — not encrypted.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.55rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.7rem 0.75rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Header</div>
<div class="sc-card-title mt-2" style="font-size: 0.95rem; color: #99f6e4">alg · kid</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem">Algorithm &amp; key id</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.7rem 0.75rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Payload</div>
<div class="sc-card-title mt-2" style="font-size: 0.95rem; color: #fde68a">Claims</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem">sub · iss · aud · exp…</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.7rem 0.75rem; border-color: rgba(165,180,252,0.4)">
<div class="sc-chip" style="font-size: 0.65rem; padding: 0.05rem 0.4rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">Signature</div>
<div class="sc-card-title mt-2" style="font-size: 0.95rem; color: #c7d2fe">Integrity</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem">Verify — never skip</div>
</div>
</div>

<table class="sc-table flat mt-2" style="font-size: 0.78rem">
<thead>
<tr>
<th style="width:12%">Claim</th>
<th>Meaning</th>
</tr>
</thead>
<tbody>
<tr><td style="color:#99f6e4">sub</td><td>Subject — who the token is about</td></tr>
<tr><td style="color:#99f6e4">iss</td><td>Issuer — who minted it</td></tr>
<tr><td style="color:#fde68a">aud</td><td>Audience — who may accept it</td></tr>
<tr><td style="color:#fde68a">exp / nbf</td><td>Expiry · not-before window</td></tr>
<tr><td style="color:#c7d2fe">iat / jti</td><td>Issued-at · unique token id</td></tr>
</tbody>
</table>

<div class="sc-card bad sc-in mt-2" style="--d:.32s; padding: 0.55rem 0.85rem; text-align: center">
<div style="font-size: 0.92rem; color: #fecaca; font-weight: 700">Encoded, not encrypted! Anyone holding the JWT can read the payload</div>
</div>

<!--
<div dir="rtl">

JWT سه بخش Base64Url داره. Header با الگوریتم و Key ID، Payload با Claimها، و Signature برای یکپارچگی. هشدار حیاتی: این ساختار Encoded هست، نه Encrypted. هرکس توکن رو داشته باشه می‌تونه Payload رو بخونه. داده‌ی حساس رو داخلش نذارید.

API فقط به امضا اکتفا نکنه. باید sub، iss، aud، exp، nbf، iat و در صورت نیاز jti رو اعتبارسنجی کنه. امضای معتبر روی توکنی با Audience غلط یا تاریخ انقضای گذشته، هنوز باید رد بشه.

پس چک رمزنگاری لازمه ولی کافی نیست. مجموعه‌ی Claimها مرز اعتماد رو کامل می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Lifecycles
---

<div class="sc-kicker">Tokens · Lifecycles</div>

# Token Lifecycles: Access Tokens vs. Refresh Tokens

<div class="sc-lead">Short-lived access. Long-lived refresh — rotated and revocable.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.75rem">
<div class="sc-card sc-in" style="--d:.1s; padding: 0.85rem 1rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.7rem; padding: 0.06rem 0.45rem">Access token</div>
<div class="sc-card-title mt-2" style="font-size: 1.2rem; color: #fde68a">Minutes</div>
<div class="sc-card-sub mt-2" style="font-size: 0.9rem">Sent to APIs on every call · keep TTL short to limit blast radius</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.85rem 1rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.7rem; padding: 0.06rem 0.45rem">Refresh token</div>
<div class="sc-card-title mt-2" style="font-size: 1.2rem; color: #99f6e4">Days / weeks</div>
<div class="sc-card-sub mt-2" style="font-size: 0.9rem">Secure storage · rotation · server-side revocation list / session</div>
</div>
</div>

<svg viewBox="0 0 920 120" class="sc-svg mt-3">
<g class="sc-in" style="--d:.28s">
<rect x="20" y="35" width="200" height="50" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="120" y="66" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Access · short TTL</text>
<ScArrow :x1="230" :y1="60" :x2="290" :y2="60" color="#93a6bd" :width="2" dashed />
<text x="260" y="48" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">expires</text>
<rect x="300" y="35" width="220" height="50" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.6" />
<text x="410" y="66" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Refresh · rotate</text>
<ScArrow :x1="530" :y1="60" :x2="590" :y2="60" color="#34d399" :width="2" flow />
<rect x="610" y="35" width="290" height="50" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.6" />
<text x="755" y="66" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">New access (+ new refresh)</text>
</g>
</svg>

<!--
<div dir="rtl">

استراتژی دو‌لایه استانداردِ. Access Token کوتاه‌عمر، معمولاً چند دقیقه، که به APIها فرستاده می‌شه. و Refresh Token بلندعمر، روزها یا هفته‌ها، که امن ذخیره می‌شه، می‌چرخه، و سمت سرور قابل ابطاله.

چرا Access باید کوتاه باشه؟ چون اگه دزدیده بشه، شعاع آسیب تا انقضا محدود می‌مونه. Refresh Token Rotation جلوی استفاده‌ی مجدد از توکن سرقت‌شده رو می‌گیره. با هر تازه‌سازی، توکن قبلی بی‌اعتبار می‌شه و استفاده‌ی موازی می‌تونه نشانه‌ی سرقت باشه.

این الگو برای وب، موبایل و سرویس‌ها از نظر مفهومی یکیه. فرق توی محل امن ذخیره‌ی Refresh و مسیر ابطاله. عمر کوتاه Access، پیچیدگی ابطال JWT خودمتکی رو قابل تحمل می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Browser Storage
---

<div class="sc-kicker">Browser · XSS vs CSRF</div>

# The Browser Storage Dilemma: XSS vs. CSRF

<div class="sc-lead">Where you put the token decides which attacker wins.</div>

<table class="sc-table flat mt-2" style="font-size: 0.78rem">
<thead>
<tr>
<th style="width:24%">Location</th>
<th>Trait</th>
<th style="width:28%">Main risk</th>
</tr>
</thead>
<tbody>
<tr><td style="color:#c7d2fe">JS memory</td><td>Lost on refresh</td><td>Active XSS while page live</td></tr>
<tr><td style="color:#fda4af">localStorage / sessionStorage</td><td>Persistent · JS-readable</td><td>Full XSS theft</td></tr>
<tr><td style="color:#fde68a">HttpOnly cookie</td><td>JS cannot read</td><td>CSRF if unprotected</td></tr>
<tr><td style="color:#a7f3d0">BFF session</td><td>Browser never holds API tokens</td><td>Safest web pattern</td></tr>
</tbody>
</table>

<div class="sc-card bad sc-in mt-3" style="--d:.28s; padding: 0.7rem 1rem; text-align: center">
<div style="font-size: 1rem; color: #fecaca; font-weight: 700">Do not store sensitive JWTs in localStorage</div>
</div>

<!--
<div dir="rtl">

دوراهی مرورگر، تقابل XSS و CSRF هست. حافظه‌ی JavaScript با Refresh از بین می‌ره، ولی توی طول عمر صفحه به XSS فعال حساسه. localStorage و sessionStorage پایدارن و کاملاً برای اسکریپت خونان. برای JWT حساس خطرناکن و سرقت با یه XSS کامل می‌شه.

HttpOnly Cookie جلوی خوندن با JS رو می‌گیره، ولی اگه بدون دفاع CSRF بمونه آسیب‌پذیره. امن‌ترین الگوی وب معمولاً BFF Session هست. مرورگر فقط سشن HttpOnly رو می‌بینه و توکن‌های API رو اصلاً نگه نمی‌داره.

پس قانون طلایی برای کلاینت وب: localStorage رو برای توکن حساس کنار بذارید. HttpOnly، Secure، SameSite، یا Backend-for-Frontend رو ترجیح بدید.

</div>
-->

---
layout: default
class: sc
section: Trade-offs
---

<div class="sc-kicker">Architecture · Trade-offs</div>

# The Real Architectural Trade-Offs: State, Revocation &amp; Freshness

<div class="sc-lead">Both scale. Choose by state location, revoke speed, and claim freshness.</div>

<table class="sc-table flat mt-1" style="font-size: 0.72rem">
<thead>
<tr>
<th style="width:28%">Dimension</th>
<th style="width:36%">Sessions</th>
<th>Tokens (JWT)</th>
</tr>
</thead>
<tbody>
<tr><td>Server state</td><td style="color:#99f6e4">Central session record</td><td style="color:#fde68a">Often none on verify path</td></tr>
<tr><td>Revocation speed</td><td style="color:#a7f3d0">Instant delete / flag</td><td style="color:#fda4af">TTL wait · denylist / short life</td></tr>
<tr><td>Browser protection</td><td style="color:#a7f3d0">HttpOnly cookies</td><td style="color:#fda4af">Easy to mishandle in JS storage</td></tr>
<tr><td>CSRF / XSS vectors</td><td>CSRF if cookie; XSS hardened</td><td>XSS if JS-held; CSRF if cookie</td></tr>
<tr><td>API compatibility</td><td>First-party web natural fit</td><td style="color:#a7f3d0">Public APIs · mobile · S2S</td></tr>
<tr><td>AuthZ freshness</td><td style="color:#a7f3d0">Fresh each lookup</td><td style="color:#fda4af">Stale claims until exp</td></tr>
<tr><td>Request overhead</td><td>Store round-trip</td><td>CPU signature verify</td></tr>
</tbody>
</table>

<!--
<div dir="rtl">

مبادله‌ی واقعی اینجاست. نه توی شعار «توکن مقیاس می‌شه، سشن نه». Session، State مرکزی داره و ابطال فوریِ. JWT توی مسیر اعتبارسنجی اغلب به دیتابیس وابسته نیست، ولی ابطال تا انقضا یا Denylist طول می‌کشه.

محافظت مرورگر با HttpOnly Cookie برای سشن طبیعی‌تره. توکن اگه توی JS Storage بمونه طعمه‌ی XSS می‌شه. از نظر تازگی مجوز، سشن توی هر جستجو تازه‌ست. توی JWT ممکنه Authorization Drift رخ بده. نقش یا دسترسی باطل شده، تا وقتی توکن منقضی نشده هنوز داخل Claim زنده بمونه.

سربار شبکه توی سشن یه رفت‌وبرگشت Store هست. توی توکن هزینه‌ی CPU برای بررسی امضاست. وقتی تازگی مجوز حیاتیه، اخراج فوری، تغییر نقش حساس، تأخیر JWT دیگه قابل قبول نیست، مگر با عمر خیلی کوتاه یا وارسی مکمل.

</div>
-->

---
layout: default
class: sc
section: Heuristics
---

<div class="sc-kicker">Decision · Heuristics</div>

# Heuristic: When to Choose Sessions vs. Tokens

<div class="sc-lead">Pick the boring fit for the client — not the fashionable acronym.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.75rem">
<div class="sc-card good sc-in" style="--d:.1s; padding: 0.85rem 1rem">
<div class="sc-chip good" style="font-size: 0.7rem; padding: 0.06rem 0.45rem">Choose sessions when</div>
<div class="sc-list pros mt-3" style="gap: 0.3rem">
<div class="item" style="font-size: 0.88rem; padding: 0.4rem 0.65rem 0.4rem 1.9rem !important">Browser-first web apps</div>
<div class="item" style="font-size: 0.88rem; padding: 0.4rem 0.65rem 0.4rem 1.9rem !important">Instant revocation required</div>
<div class="item" style="font-size: 0.88rem; padding: 0.4rem 0.65rem 0.4rem 1.9rem !important">Multi-device active session mgmt</div>
<div class="item" style="font-size: 0.88rem; padding: 0.4rem 0.65rem 0.4rem 1.9rem !important">Strict XSS defense via HttpOnly</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.85rem 1rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.7rem; padding: 0.06rem 0.45rem">Choose tokens when</div>
<div class="sc-list mt-3" style="gap: 0.3rem">
<div class="item" style="font-size: 0.88rem; padding: 0.4rem 0.65rem 0.4rem 1.9rem !important">Public / third-party APIs</div>
<div class="item" style="font-size: 0.88rem; padding: 0.4rem 0.65rem 0.4rem 1.9rem !important">Native mobile / CLI apps</div>
<div class="item" style="font-size: 0.88rem; padding: 0.4rem 0.65rem 0.4rem 1.9rem !important">OAuth / OIDC delegation</div>
<div class="item" style="font-size: 0.88rem; padding: 0.4rem 0.65rem 0.4rem 1.9rem !important">Service-to-service callers</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

راهنمای عملی انتخاب ساده‌ست. وقتی اپلیکیشن اولاً مرورگرِ، ابطال فوری لازم دارید، مدیریت سشن چنددستگاهی می‌خواید، یا دفاع سخت XSS با HttpOnly اولویت داره، Session رو انتخاب کنید.

وقتی API عمومی یا شخص ثالث دارید، کلاینت موبایل بومی یا CLI هست، تفویض OAuth یا OIDC توی کاره، یا فراخوانی سرویس‌به‌سرویس دارید، توکن معمولاً مناسب‌تره.

سادگی عملیاتی رو به شعار ترجیح بدید. خیلی از سیستم‌های وبِ اول‌حزبی با سشن سمت سرور و Cookie سخت‌شده، امن‌تر و قابل‌فهم‌تر از پاشیدن JWT توی localStorage تموم می‌شن.

</div>
-->

---
layout: default
class: sc
section: Hybrid / BFF
---

<div class="sc-kicker">Enterprise · Hybrid Patterns</div>

# Enterprise Hybrid Patterns &amp; The BFF Architecture

<div class="sc-lead">Browser speaks sessions. Services speak short-lived tokens.</div>

<svg viewBox="0 0 920 165" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="45" width="160" height="75" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="100" y="78" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Browser</text>
<text x="100" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">HttpOnly session</text>
</g>
<g class="sc-in" style="--d:.16s">
<ScArrow :x1="190" :y1="82" :x2="245" :y2="82" color="#5eead4" :width="2.2" flow />
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="265" y="45" width="200" height="75" rx="14" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="1.8" />
<text x="365" y="75" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">BFF</text>
<text x="365" y="96" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">holds / refreshes tokens</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="475" :y1="82" :x2="530" :y2="82" color="#f4c14a" :width="2.2" flow />
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="550" y="35" width="340" height="95" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="720" y="75" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">API Services</text>
<text x="720" y="98" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">mTLS · scoped short-lived JWTs</text>
</g>
</svg>

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div class="sc-card sc-in" style="--d:.28s; padding: 0.7rem 0.85rem">
<div class="sc-card-title" style="font-size: 0.98rem">Opaque introspection</div>
<div class="sc-card-sub mt-1" style="font-size: 0.8rem">Reference token at edge · authorize centrally · revoke instantly</div>
</div>
<div class="sc-card sc-in" style="--d:.34s; padding: 0.7rem 0.85rem; border-color: rgba(165,180,252,0.4)">
<div class="sc-card-title" style="font-size: 0.98rem; color: #c7d2fe">Short-lived JWT + refresh session</div>
<div class="sc-card-sub mt-1" style="font-size: 0.8rem">APIs verify locally · refresh path stays server-controlled</div>
</div>
</div>

<!--
<div dir="rtl">

توی مقیاس سازمانی، الگوهای ترکیبی رایجن. قوی‌ترین الگوی وب، Backend-for-Frontend هست. مرورگر فقط HttpOnly Session Cookie رو می‌بینه. BFF توکن‌ها رو نگه می‌داره، تازه می‌کنه، و به سرویس‌های داخلی با JWT کوتاه‌عمر یا mTLS حرف می‌زنه. مرورگر از لمس مستقیم توکن API معاف می‌شه.

دو تا مکمل دیگه. Opaque Token Introspection توی لبه: ارجاع مات، کنترل مرکزی، ابطال فوری. و ترکیب JWT کوتاه‌عمر با سشن Refresh سمت سرور، تا مسیر تازه‌سازی تحت کنترل بمونه.

این‌طور هم کلاینت وب امن می‌مونه، هم می‌کروسرویس‌ها از اثبات‌های کوتاه‌عمر و محدوده‌دار بهره می‌برن. مرز امنیتی رو بین مرورگر و سرویس‌ها با BFF جدا کنید.

</div>
-->

---
layout: default
class: sc
section: Checklist
---

<div class="sc-kicker">Closing · Production Checklist</div>

# Production Security Checklist &amp; Summary

<div class="sc-lead">State location drives the choice. Harden whichever proof you issue.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.7rem">
<div class="sc-card good sc-in" style="--d:.08s; padding: 0.75rem 0.9rem">
<div class="sc-chip good" style="font-size: 0.68rem; padding: 0.06rem 0.45rem">Session checklist</div>
<div class="sc-list pros mt-3" style="gap: 0.25rem">
<div class="item" style="font-size: 0.85rem; padding: 0.35rem 0.6rem 0.35rem 1.85rem !important">Hash Session IDs in storage</div>
<div class="item" style="font-size: 0.85rem; padding: 0.35rem 0.6rem 0.35rem 1.85rem !important">Secure · HttpOnly · SameSite · __Host-</div>
<div class="item" style="font-size: 0.85rem; padding: 0.35rem 0.6rem 0.35rem 1.85rem !important">Rotate on login / step-up</div>
<div class="item" style="font-size: 0.85rem; padding: 0.35rem 0.6rem 0.35rem 1.85rem !important">Invalidate on logout / breach</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 0.75rem 0.9rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.68rem; padding: 0.06rem 0.45rem">Token checklist</div>
<div class="sc-list mt-3" style="gap: 0.25rem">
<div class="item" style="font-size: 0.85rem; padding: 0.35rem 0.6rem 0.35rem 1.85rem !important">Short access TTL · rotate refresh</div>
<div class="item" style="font-size: 0.85rem; padding: 0.35rem 0.6rem 0.35rem 1.85rem !important">Strict signature + claim checks</div>
<div class="item" style="font-size: 0.85rem; padding: 0.35rem 0.6rem 0.35rem 1.85rem !important">Safe key rotation</div>
<div class="item" style="font-size: 0.85rem; padding: 0.35rem 0.6rem 0.35rem 1.85rem !important">No sensitive payload data</div>
</div>
</div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.32s; padding: 0.85rem 1.05rem; border-color: rgba(244,193,74,0.5); text-align: center">
<div style="font-size: 1.02rem; color: #fde68a; font-weight: 700; line-height: 1.45">
Where does auth state live in your system — and how fast can you revoke a compromised proof?
</div>
</div>

<!--
<div dir="rtl">

چک‌لیست سشن: Session ID رو هش‌شده ذخیره کنید. پرچم‌های Secure، HttpOnly، SameSite و در صورت امکان `__Host-` رو اعمال کنید. توی لاگین و ارتقای دسترسی بچرخونید. توی خروج و رخداد امنیتی باطل کنید.

چک‌لیست توکن: Access رو کوتاه‌عمر و Refresh رو چرخشی نگه دارید. امضا و همه‌ی Claimهای ضروری رو سخت بررسی کنید. چرخش کلید امن داشته باشید. داده‌ی حساس توی Payload نذارید. برای مرورگر، HttpOnly Cookie یا BFF رو به localStorage ترجیح بدید.

جمع‌بندی جلسه: هر دو الگو مقیاس می‌پذیرن. انتخاب رو محل State، سرعت Revocation و نیاز به تازگی مجوز تعیین می‌کنه. سؤال پایانی برای سیستم خودتون: وضعیت احراز هویت کجا زندگی می‌کنه، و اگه اثباتی لو بره چقدر سریع می‌تونید اون رو از مدار خارج کنید؟ ممنون که تا پایان همراه بودید.

</div>
-->
