---
theme: default
title: SAML Explained
info: |
  SAML Explained: Enterprise Single Sign-On — System Design Fundamentals,
  Session 159. A Persian-narrated educational video covering the multi-app
  credential problem, SAML 2.0 parties and metadata trust, SP-initiated and
  IdP-initiated flows, RelayState, Redirect/POST/Artifact bindings, assertion
  anatomy and NameID formats, response validation, signature wrapping,
  integrity vs confidentiality, post-login sessions and JIT, SCIM
  deprovisioning, certificate lifecycle, clock skew, break-glass access,
  Single Logout fragility, and SAML vs OAuth 2.0 vs OIDC. All slide text is
  English; speaker notes are Persian.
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
  ogTitle: SAML Explained — Enterprise Single Sign-On
  ogDescription: Browser-mediated trust, assertion mechanics, validation, and SCIM pairing
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 159</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Enterprise SSO</div>
<h1 style="font-size: 1.65rem; line-height: 1.12">SAML Explained<br><span style="color:#f4c14a">Enterprise Single Sign-On</span></h1>
<div class="mt-4 text-base muted leading-snug" style="max-width:26rem">
Browser-mediated trust · signed assertions · security validation
</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip gold" style="font-size: 0.7rem; padding: 0.1rem 0.5rem">IdP ↔ SP</span>
<span class="sc-chip" style="font-size: 0.7rem; padding: 0.1rem 0.5rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">Assertions</span>
<span class="sc-chip good" style="font-size: 0.7rem; padding: 0.1rem 0.5rem">Validation</span>
<span class="sc-chip bad" style="font-size: 0.7rem; padding: 0.1rem 0.5rem">XSW · SLO</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 300" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="20" y="40" width="100" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2"/>
    <text x="70" y="72" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Principal</text>
    <text x="70" y="94" text-anchor="middle" fill="#93a6bd" style="font-size:11px">browser</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="130" :y1="75" :x2="175" :y2="75" color="#f4c14a" :width="2" flow/>
    <rect x="180" y="40" width="100" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2"/>
    <text x="230" y="72" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">IdP</text>
    <text x="230" y="94" text-anchor="middle" fill="#93a6bd" style="font-size:11px">signs claims</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="290" :y1="75" :x2="335" :y2="75" color="#f4c14a" :width="2" flow/>
    <rect x="340" y="40" width="100" height="70" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2"/>
    <text x="390" y="72" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">SP</text>
    <text x="390" y="94" text-anchor="middle" fill="#93a6bd" style="font-size:11px">validates</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <rect x="60" y="160" width="340" height="100" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc"/>
    <text x="230" y="200" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Roadmap</text>
    <text x="230" y="228" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Trust · flows · assertions · ops · vs OIDC</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی صد و پنجاه و نهم از ⁨System Design Fundamentals⁩. موضوع امروز ⁨SAML Explained⁩ است: ورود یکپارچه‌ی سازمانی با ⁨SAML 2.0⁩.

روی اسلاید مسیر جلسه را می‌بینید: اعتماد از پیش‌اشتراک‌شده‌ی ⁨Metadata⁩، جریان مرورگر‌محور بین ⁨Principal⁩ و ⁨IdP⁩ و ⁨SP⁩، مکانیک ⁨Assertion⁩ و قوانین اعتبارسنجی، و در پایان عملیات واقعی به‌علاوه‌ی مقایسه‌ی ⁨OIDC⁩. در حدود دوازده تا پانزده دقیقه‌ی آینده، ⁨SAML⁩ را از مشکل رمزهای پراکنده تا چک‌لیست امنیتی می‌سازیم—بدون آن‌که سرویس‌دهنده هرگز رمز کاربر را ببیند.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">The Credential Sprawl</div>

# The Multi-App Credential Problem

<div class="sc-lead">Twenty apps, twenty passwords — reuse and missed offboarding create holes.</div>

<div class="sc-grid-3 mt-2" style="gap:0.55rem">
  <div class="sc-card bad sc-in" style="--d:.06s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">Password fatigue</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Employees juggle 20+ credentials across CRM, dashboards, and tools</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.12s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">Credential reuse</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">One weak or leaked password unlocks many corporate apps</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.18s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">IT lifecycle gaps</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Onboarding is slow; offboarding misses accounts that stay live</div>
  </div>
</div>

<div class="sc-chip gold mt-3 sc-in" style="--d:.28s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.82rem">
  Central authentication reduces sprawl — if every app trusts one identity source
</div>

<!--
<div dir="rtl" lang="fa">

مشکل کلاسیک سازمانی این است: کارمند برای بیش از بیست اپلیکیشن، رمز جدا نگه می‌دارد—⁨CRM⁩، داشبوردها، ابزارهای داخلی. نتیجه‌اش خستگی رمز و استفاده‌ی مجدد از همان پسورد ضعیف است؛ یک نشت، چند سیستم را باز می‌کند.

بدتر از آن، چرخه‌ی عمر ⁨IT⁩ است: آنبوردینگ کند می‌شود چون باید حساب‌های زیاد ساخته شوند، و در آفبوردینگ اگر حتی یک حساب جا بماند، دسترسی کارمند سابق زنده می‌ماند. راه‌حل مفهومی این است که احراز هویت مرکزی شود و اپ‌ها به یک منبع هویت اعتماد کنند. سؤال بعدی: ⁨SAML⁩ دقیقاً چیست؟

</div>
-->

---
layout: default
class: sc
section: Define
---

<div class="sc-kicker">Definition</div>

# What is SAML? (SAML 2.0)

<div class="sc-lead">Security Assertion Markup Language — a 2005 XML standard for federation.</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#bae6fd">The contract</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">IdP signs an XML statement about the user</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">SP verifies the statement and starts a local session</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem; color:#a7f3d0">The SP never sees the user password</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Central authentication</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">One login system authenticates for many apps</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Trust is cryptographic, not shared secrets per app</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Still the dominant enterprise browser SSO protocol</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨SAML⁩ مخفف ⁨Security Assertion Markup Language⁩ است—استانداردی مبتنی بر ⁨XML⁩ که نسخه‌ی رایج‌اش ⁨SAML 2.0⁩ در سال ۲۰۰۵ تثبیت شد. ایده‌ی مرکزی ساده است: مرجع هویت یک بیانیه‌ی امضاشده درباره‌ی کاربر می‌سازد، و اپلیکیشن آن بیانیه را بررسی می‌کند و سشن محلی خودش را می‌سازد.

مهم‌ترین پیامد امنیتی: سرویس‌دهنده هرگز رمز کاربر را نمی‌بیند. احراز هویت در یک نقطه‌ی مرکزی انجام می‌شود و اپ‌ها با اعتماد رمزنگاری‌شده—نه با نگه‌داشتن رمز جدا—هویت را می‌پذیرند. حالا سه نقش اصلی این مدل را جدا کنیم.

</div>
-->

---
layout: default
class: sc
section: Parties
---

<div class="sc-kicker">Actors</div>

# The Three Core Parties

<div class="sc-lead">Principal · Identity Provider · Service Provider — each has one job.</div>

<div class="sc-grid-3 mt-2" style="gap:0.5rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.85rem">
    <div class="sc-chip teal" style="font-size:0.65rem; padding:0.05rem 0.4rem">Principal</div>
    <div class="sc-card-title mt-2" style="font-size:0.95rem; color:#bae6fd">User / browser</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Carries redirects and form posts between IdP and SP</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.85rem">
    <div class="sc-chip gold" style="font-size:0.65rem; padding:0.05rem 0.4rem">IdP</div>
    <div class="sc-card-title mt-2" style="font-size:0.95rem; color:#fde68a">Identity Provider</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Okta · Entra ID · Google Workspace · Ping · OneLogin · AD FS · Keycloak</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.85rem">
    <div class="sc-chip good" style="font-size:0.65rem; padding:0.05rem 0.4rem">SP</div>
    <div class="sc-card-title mt-2" style="font-size:0.95rem; color:#a7f3d0">Service Provider</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">CRM · dashboards · internal apps that consume the assertion</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

سه نقش را قفل کنید. ⁨Principal⁩ همان کاربر است که از طریق مرورگر پیام‌ها را جابه‌جا می‌کند—ریدایرکت و ⁨POST⁩ فرم. ⁨Identity Provider⁩ یا ⁨IdP⁩ سیستم ورود شرکت است: ⁨Okta⁩، ⁨Entra ID⁩، ⁨Google Workspace⁩، ⁨Ping⁩، ⁨OneLogin⁩، ⁨AD FS⁩، ⁨Keycloak⁩ و مشابه آن‌ها.

⁨Service Provider⁩ یا ⁨SP⁩ اپلیکیشنی است که ادعای امضاشده را مصرف می‌کند—⁨CRM⁩، داشبورد، یا اپ داخلی. بدون این تفکیک نقش، جریان‌های بعدی گیج‌کننده می‌شوند. قدم بعدی: قبل از هر لاگین، اعتماد چگونه برقرار می‌شود؟

</div>
-->

---
layout: default
class: sc
section: Trust
---

<div class="sc-kicker">Federation Setup</div>

# Setting Up Trust with Metadata

<div class="sc-lead">Pre-shared XML metadata — entity IDs, endpoints, and signing certificates.</div>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.9rem">
    <div class="sc-chip gold" style="font-size:0.65rem; padding:0.05rem 0.4rem">IdP metadata</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Entity ID — unique IdP name</div>
    <div class="sc-card-sub mt-1" style="font-size:0.82rem">SSO login URL</div>
    <div class="sc-card-sub mt-1" style="font-size:0.82rem; color:#fde68a">Public signing certificate</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.9rem">
    <div class="sc-chip teal" style="font-size:0.65rem; padding:0.05rem 0.4rem">SP metadata</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Entity ID — unique SP name</div>
    <div class="sc-card-sub mt-1" style="font-size:0.82rem; color:#bae6fd">Assertion Consumer Service (ACS) URL</div>
    <div class="sc-card-sub mt-1" style="font-size:0.82rem">Where signed responses must land</div>
  </div>
</div>

<div class="sc-chip gold mt-3 sc-in" style="--d:.24s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.8rem">
  Trust is configured before login — not discovered during the browser round-trip
</div>

<!--
<div dir="rtl" lang="fa">

اعتماد ⁨SAML⁩ از قبل ساخته می‌شود، نه در لحظه‌ی لاگین. دو طرف فایل‌های ⁨Metadata⁩ از جنس ⁨XML⁩ را رد و بدل می‌کنند. سمت ⁨IdP⁩: شناسه‌ی یکتای ⁨Entity ID⁩، آدرس ورود ⁨SSO⁩، و گواهی عمومی امضا. سمت ⁨SP⁩: ⁨Entity ID⁩ خودش و آدرس ⁨Assertion Consumer Service⁩ یا ⁨ACS URL⁩—جایی که پاسخ امضاشده باید برسد.

بدون این پیکربندی ازپیش‌اشتراک‌شده، ⁨SP⁩ نمی‌داند کدام کلید را برای تأیید امضا استفاده کند و ⁨IdP⁩ نمی‌داند پاسخ را به کجا بفرستد. حالا جریان رایج لاگین شروع‌شده از ⁨SP⁩ را قدم‌به‌قدم می‌رویم.

</div>
-->

---
layout: default
class: sc
section: SPFlow
---

<div class="sc-kicker">SP-Initiated SSO</div>

# SP-Initiated Login: Step-by-Step Flow

<div class="sc-lead">User starts at the app — browser carries AuthnRequest out and Response back.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="10" y="20" width="130" height="55" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="75" y="42" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">1 · Visit SP</text>
    <text x="75" y="60" text-anchor="middle" fill="#93a6bd" style="font-size:10px">no session</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="150" :y1="47" :x2="185" :y2="47" color="#f4c14a" :width="2"/>
    <rect x="190" y="20" width="150" height="55" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="265" y="42" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">2 · AuthnRequest</text>
    <text x="265" y="60" text-anchor="middle" fill="#93a6bd" style="font-size:10px">redirect to IdP</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="350" :y1="47" :x2="385" :y2="47" color="#f4c14a" :width="2"/>
    <rect x="390" y="20" width="150" height="55" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc"/>
    <text x="465" y="42" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">3 · Authenticate</text>
    <text x="465" y="60" text-anchor="middle" fill="#93a6bd" style="font-size:10px">password · MFA</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="550" :y1="47" :x2="585" :y2="47" color="#f4c14a" :width="2"/>
    <rect x="590" y="20" width="150" height="55" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
    <text x="665" y="42" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">4 · SAML Response</text>
    <text x="665" y="60" text-anchor="middle" fill="#93a6bd" style="font-size:10px">POST to ACS</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <ScArrow :x1="750" :y1="47" :x2="785" :y2="47" color="#34d399" :width="2"/>
    <rect x="790" y="20" width="120" height="55" rx="10" fill="rgba(52,211,153,0.16)" stroke="#34d399"/>
    <text x="850" y="42" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">5 · Session</text>
    <text x="850" y="60" text-anchor="middle" fill="#93a6bd" style="font-size:10px">SP cookie</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="120" y="120" width="680" height="100" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c"/>
    <text x="460" y="155" text-anchor="middle" fill="#d5e0ee" style="font-size:13px" font-weight="700">Browser is the courier — SP and IdP need not talk directly during login</text>
    <text x="460" y="185" text-anchor="middle" fill="#93a6bd" style="font-size:12px">AuthnRequest out · signed Response back · ACS validates · local session starts</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جریان ⁨SP-Initiated⁩ این‌طور است: کاربر به ⁨SP⁩ می‌رود و سشن ندارد. ⁨SP⁩ یک ⁨AuthnRequest⁩ می‌سازد و مرورگر را به ⁨IdP⁩ ریدایرکت می‌کند. ⁨IdP⁩ کاربر را احراز هویت می‌کند—رمز، ⁨MFA⁩، یا سشن موجود ⁨IdP⁩. سپس پاسخ ⁨SAML⁩ امضاشده را با ⁨POST⁩ به ⁨ACS URL⁩ برمی‌گرداند.

⁨SP⁩ پاسخ را اعتبارسنجی می‌کند، سشن محلی می‌سازد، و کاربر وارد اپ می‌شود. نکته‌ی معماری مهم: در این مسیر لاگین، ⁨SP⁩ و ⁨IdP⁩ لزوماً اتصال مستقیم سرور‌به‌سرور ندارند—مرورگر پیک پیام‌هاست. حالا نقش ⁨RelayState⁩ را ببینیم.

</div>
-->

---
layout: default
class: sc
section: Relay
---

<div class="sc-kicker">Return Path</div>

# RelayState and Security Considerations

<div class="sc-lead">Remember where the user wanted to go — without creating an open redirect.</div>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card good sc-in" style="--d:.06s; padding:0.95rem">
    <div class="sc-card-title" style="font-size:1rem; color:#a7f3d0">Useful role</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Carry destination context such as <span class="sc-mono">/reports</span></div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">After ACS validation, land the user on the intended page</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.14s; padding:0.95rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fecaca">Open-redirect risk</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Blind trust of RelayState becomes an attacker redirect</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem; color:#fecaca">Store destinations server-side, or allow only relative paths</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨RelayState⁩ به ⁨SP⁩ کمک می‌کند مقصد بعد از لاگین را به یاد بسپارد—مثلاً مسیر ⁨/reports⁩. کاربر بعد از اعتبارسنجی ⁨ACS⁩، همان‌جا فرود می‌آید نه لزوماً صفحه‌ی اصلی.

اما اگر ⁨RelayState⁩ را کورکورانه به‌عنوان آدرس ریدایرکت بخوانید، تبدیل به ⁨open redirect⁩ می‌شود. دفاع عملی: مقصد را سمت سرور نگه دارید، یا فقط مسیرهای نسبی و معتبر را بپذیرید. بعد از مقصد، باید بفهمیم پیام‌ها اصلاً چطور روی سیم جابه‌جا می‌شوند.

</div>
-->

---
layout: default
class: sc
section: Bindings
---

<div class="sc-kicker">Transport</div>

# Why Everything Travels Through the Browser

<div class="sc-lead">Redirect for the request · POST for the response — no direct SP↔IdP hop required.</div>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.95rem">
    <div class="sc-chip gold" style="font-size:0.65rem; padding:0.05rem 0.4rem">HTTP Redirect</div>
    <div class="sc-card-title mt-2" style="font-size:1rem; color:#fde68a">AuthnRequest</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Compressed into a query parameter</div>
    <div class="sc-card-sub mt-1" style="font-size:0.82rem">Browser 302 to the IdP SSO URL</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.95rem">
    <div class="sc-chip teal" style="font-size:0.65rem; padding:0.05rem 0.4rem">HTTP POST</div>
    <div class="sc-card-title mt-2" style="font-size:1rem; color:#bae6fd">SAML Response</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Larger XML — auto-submitting HTML form</div>
    <div class="sc-card-sub mt-1" style="font-size:0.82rem">Posted to the SP ACS URL</div>
  </div>
</div>

<div class="sc-chip gold mt-3 sc-in" style="--d:.24s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.8rem">
  Direct SP-to-IdP connectivity is not required during the browser login path
</div>

<!--
<div dir="rtl" lang="fa">

دو ⁨binding⁩ رایج را جدا کنید. برای ⁨AuthnRequest⁩ معمولاً ⁨HTTP Redirect⁩ استفاده می‌شود: پیام فشرده می‌شود و در پارامتر کوئری می‌نشیند، بعد مرورگر به آدرس ⁨SSO⁩ی ⁨IdP⁩ می‌رود. برای پاسخ، چون ⁨XML⁩ بزرگ‌تر است، ⁨HTTP POST⁩ با یک فرم ⁨HTML⁩ خودارسال‌شونده رایج است و به ⁨ACS⁩ می‌رسد.

نتیجه‌ی معماری: در مسیر لاگین مرورگر‌محور، لازم نیست ⁨SP⁩ و ⁨IdP⁩ مستقیماً به هم وصل باشند. مرورگر پیام را حمل می‌کند و اعتماد روی امضا می‌ماند. یک جایگزین کمتر رایج هم هست: ⁨Artifact Binding⁩.

</div>
-->

---
layout: default
class: sc
section: Artifact
---

<div class="sc-kicker">Alternative Binding</div>

# HTTP Artifact Binding

<div class="sc-lead">Browser carries a short-lived ticket — servers resolve the real payload directly.</div>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.95rem">
    <div class="sc-card-title" style="font-size:1rem; color:#bae6fd">How it works</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Browser transports a short artifact / ticket</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">SP and IdP resolve the full message server-to-server</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.95rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fde68a">Trade-off</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">More complexity and direct connectivity</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem; color:#fde68a">Most SaaS setups stay on Redirect + POST</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

در ⁨HTTP Artifact Binding⁩ مرورگر فقط یک بلیت کوتاه‌عمر حمل می‌کند، و خود پیام کامل با تبادل سرور‌به‌سرور بین ⁨SP⁩ و ⁨IdP⁩ بازیابی می‌شود. این می‌تواند اندازه‌ی پیام سمت مرورگر را کم کند، ولی پیچیدگی و نیاز به اتصال مستقیم را بالا می‌برد.

در عمل، بیشتر استقرارهای ⁨SaaS⁩ روی همان ترکیب ⁨Redirect⁩ برای درخواست و ⁨POST⁩ برای پاسخ می‌مانند. حالا داخل خود ⁨Assertion⁩ را بشکافیم.

</div>
-->

---
layout: default
class: sc
section: Assertion
---

<div class="sc-kicker">Message Anatomy</div>

# Anatomy of a SAML Assertion

<div class="sc-lead">Issuer · Subject · Conditions · AuthnStatement · Attributes</div>

<div class="sc-grid-2 mt-1" style="gap:0.5rem">
  <div class="sc-card sc-in" style="--d:.05s; padding:0.7rem 0.85rem">
    <div class="sc-mono" style="font-size:0.78rem; color:#fde68a">Issuer</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Who signed this — the IdP Entity ID</div>
  </div>
  <div class="sc-card sc-in" style="--d:.09s; padding:0.7rem 0.85rem">
    <div class="sc-mono" style="font-size:0.78rem; color:#bae6fd">Subject / NameID</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Which user this assertion is about</div>
  </div>
  <div class="sc-card sc-in" style="--d:.13s; padding:0.7rem 0.85rem">
    <div class="sc-mono" style="font-size:0.78rem; color:#a7f3d0">Conditions</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem"><span class="sc-mono">NotBefore</span> · <span class="sc-mono">NotOnOrAfter</span> · Audience</div>
  </div>
  <div class="sc-card sc-in" style="--d:.17s; padding:0.7rem 0.85rem">
    <div class="sc-mono" style="font-size:0.78rem; color:#c7d2fe">AuthnStatement</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">How and when authentication happened</div>
  </div>
  <div class="sc-card sc-in" style="--d:.21s; padding:0.7rem 0.85rem; grid-column: span 2">
    <div class="sc-mono" style="font-size:0.78rem; color:#99f6e4">Attributes</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Optional claims — email, groups, display name — mapped by the SP</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

یک ⁨Assertion⁩ چند بخش کلیدی دارد. ⁨Issuer⁩ می‌گوید کدام ⁨IdP⁩ صادر کرده. ⁨Subject⁩ با ⁨NameID⁩ می‌گوید درباره‌ی کدام کاربر است. ⁨Conditions⁩ پنجره‌ی زمانی ⁨NotBefore⁩ و ⁨NotOnOrAfter⁩ و محدودیت ⁨Audience⁩ را می‌گذارد تا ادعا فقط برای همین ⁨SP⁩ و همین بازه‌ی زمانی معتبر باشد.

⁨AuthnStatement⁩ زمان و شیوه‌ی احراز هویت را ثبت می‌کند، و ⁨Attributes⁩ ادعاهای اختیاری مثل ایمیل یا گروه را حمل می‌کنند. انتخاب فرمت ⁨NameID⁩ روی پایداری پیوند کاربر اثر مستقیم دارد—اسلاید بعد همین را مقایسه می‌کند.

</div>
-->

---
layout: default
class: sc
section: NameID
---

<div class="sc-kicker">Identity Linking</div>

# Choosing the Right NameID Format

<div class="sc-lead">Convenience versus long-term stability of the user link.</div>

<table class="sc-table mt-2" style="font-size:0.72rem">
  <thead>
    <tr>
      <th style="width:24%">Format</th>
      <th style="width:38%">Behavior</th>
      <th style="width:38%">Caveat / Fit</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.04s">
      <td class="sc-mono" style="color:#fde68a">emailAddress</td>
      <td>Human-readable email as the identifier</td>
      <td style="color:#fecaca">Breaks on rename or domain change</td>
    </tr>
    <tr class="sc-in" style="--d:.08s">
      <td class="sc-mono" style="color:#a7f3d0">persistent</td>
      <td>Stable opaque ID for long-term linking</td>
      <td style="color:#a7f3d0">Best default for durable accounts</td>
    </tr>
    <tr class="sc-in" style="--d:.12s">
      <td class="sc-mono" style="color:#bae6fd">transient</td>
      <td>Identifier valid for a single session</td>
      <td>Not for durable user mapping</td>
    </tr>
    <tr class="sc-in" style="--d:.16s">
      <td class="sc-mono" style="color:#c7d2fe">unspecified</td>
      <td>Format left to local agreement</td>
      <td>Only when both sides agree clearly</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

فرمت ⁨NameID⁩ را آگاهانه انتخاب کنید. ⁨emailAddress⁩ راحت است ولی با تغییر ایمیل یا دامنه‌ی شرکت می‌شکند. ⁨persistent⁩ یک شناسه‌ی پایدار و معمولاً مات برای پیوند بلندمدت می‌دهد—برای حساب‌های ماندگار معمولاً بهترین انتخاب است.

⁨transient⁩ فقط برای یک سشن معنا دارد و برای نگاشت پایدار کاربر مناسب نیست. ⁨unspecified⁩ وقتی کار می‌کند که دو طرف صریحاً روی معنا توافق کرده باشند. بعد از ساختار ادعا، حیاتی‌ترین بخش: اعتبارسنجی پاسخ.

</div>
-->

---
layout: default
class: sc
section: Validate
---

<div class="sc-kicker">Security Checklist</div>

# The Seven Golden Rules of Response Validation

<div class="sc-lead">Skip one check and you risk an authentication bypass.</div>

<div class="sc-list cons mt-1" style="gap:0.28rem">
  <div class="item sc-in" style="--d:.03s; font-size:0.82rem; padding:0.32rem 0.55rem 0.32rem 1.7rem !important">Signature vs metadata cert — never trust KeyInfo from the message</div>
  <div class="item sc-in" style="--d:.06s; font-size:0.82rem; padding:0.32rem 0.55rem 0.32rem 1.7rem !important">Issuer equals the expected IdP Entity ID</div>
  <div class="item sc-in" style="--d:.09s; font-size:0.82rem; padding:0.32rem 0.55rem 0.32rem 1.7rem !important">Audience matches this SP Entity ID</div>
  <div class="item sc-in" style="--d:.12s; font-size:0.82rem; padding:0.32rem 0.55rem 0.32rem 1.7rem !important">Time window: NotBefore / NotOnOrAfter with clock-skew tolerance</div>
  <div class="item sc-in" style="--d:.15s; font-size:0.82rem; padding:0.32rem 0.55rem 0.32rem 1.7rem !important">InResponseTo matches an AuthnRequest issued to this browser</div>
  <div class="item sc-in" style="--d:.18s; font-size:0.82rem; padding:0.32rem 0.55rem 0.32rem 1.7rem !important">Replay defense: reject seen assertion IDs until expiry</div>
  <div class="item sc-in" style="--d:.21s; font-size:0.82rem; padding:0.32rem 0.55rem 0.32rem 1.7rem !important">Destination / Recipient equals this ACS URL</div>
</div>

<!--
<div dir="rtl" lang="fa">

هفت قانون طلایی اعتبارسنجی را هر بار اجرا کنید. امضا را با گواهی ذخیره‌شده در ⁨Metadata⁩ بسنجید—نه با ⁨KeyInfo⁩ داخل خود پیام. ⁨Issuer⁩ باید ⁨Entity ID⁩ی ⁨IdP⁩ مورد انتظار باشد. ⁨Audience⁩ باید ⁨Entity ID⁩ی همین ⁨SP⁩ را نام ببرد.

پنجره‌ی زمانی ⁨NotBefore⁩ و ⁨NotOnOrAfter⁩ را با تحمل انحراف ساعت چک کنید. ⁨InResponseTo⁩ باید با ⁨AuthnRequest⁩ای که به همین مرورگر صادر کرده‌اید جور باشد. شناسه‌ی ⁨Assertion⁩های دیده‌شده را تا انقضا نگه دارید تا ⁨replay⁩ رد شود. و مقصد یا ⁨Recipient⁩ باید دقیقاً همین ⁨ACS URL⁩ باشد. حالا ببینیم امضا چه چیزی را محافظت می‌کند و چه چیزی را نه.

</div>
-->

---
layout: default
class: sc
section: Integrity
---

<div class="sc-kicker">Crypto Goals</div>

# Integrity vs Confidentiality in Assertions

<div class="sc-lead">Signatures prove the message was not altered — they do not hide its contents.</div>

<div class="sc-grid-3 mt-2" style="gap:0.5rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fde68a">Integrity</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">XML signatures protect against tampering in transit</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#bae6fd">Confidentiality</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Use encrypted assertions when attributes are sensitive</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#a7f3d0">Minimize &amp; protect</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Send stable ID + email; never log raw assertions</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

امضای ⁨XML⁩ یکپارچگی را تضمین می‌کند: اگر پیام دستکاری شود، تأیید شکست می‌خورد. اما امضا به‌تنهایی محرمانگی نمی‌دهد؛ محتوای ادعا در مسیر مرورگر قابل مشاهده است مگر این‌که از ⁨encrypted assertion⁩ استفاده کنید—به‌خصوص وقتی ویژگی‌های حساس می‌فرستید.

بهترین عادت عملی: فقط شناسه‌ی پایدار و ایمیل را بفرستید، و هرگز ⁨Assertion⁩ خام را در لاگ ننویسید. یک حمله‌ی کلاسیک دقیقاً روی شکاف بین «امضا معتبر است» و «کدام گره را می‌خوانیم» سوار می‌شود: ⁨XML Signature Wrapping⁩.

</div>
-->

---
layout: default
class: sc
section: XSW
---

<div class="sc-kicker">Classic Attack</div>

# The XML Signature Wrapping (XSW) Vulnerability

<div class="sc-lead">A valid signature on one node · business logic reads a different unsigned node.</div>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card bad sc-in" style="--d:.06s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">Attack pattern</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Attacker inserts an unsigned element into a signed XML document</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Verifier accepts the signed part; app logic reads the forged part</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.14s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#a7f3d0">Hard rule</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Never build a custom SAML parser</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Use a mature library and read only the signed referenced element</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

حمله‌ی ⁨XML Signature Wrapping⁩ یا ⁨XSW⁩ این‌گونه کار می‌کند: مهاجم یک عنصر بدون امضا را داخل سندی می‌گذارد که بخشی از آن واقعاً امضای معتبر دارد. بررسی‌کننده‌ی امضا همان بخش امضاشده را می‌پذیرد، ولی منطق کسب‌وکار ممکن است عنصر جعلی را به‌عنوان هویت کاربر بخواند.

قانون سخت: پارسر ⁨SAML⁩ سفارشی ننویسید. از کتابخانه‌ی بالغ استفاده کنید و هویت را فقط از همان گره‌ای بخوانید که امضا به آن ارجاع می‌دهد. حالا جریان جایگزین لاگین را ببینیم: شروع از سمت ⁨IdP⁩.

</div>
-->

---
layout: default
class: sc
section: IdPInit
---

<div class="sc-kicker">IdP-Initiated SSO</div>

# IdP-Initiated Login: Workflow and Usability

<div class="sc-lead">User starts at the IdP portal tile — an unsolicited response hits the ACS.</div>

<svg viewBox="0 0 900 210" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="40" width="180" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="120" y="70" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">IdP portal</text>
    <text x="120" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">user clicks app tile</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="230" :y1="75" :x2="300" :y2="75" color="#f4c14a" :width="2" flow/>
    <rect x="310" y="40" width="240" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc"/>
    <text x="430" y="70" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Unsolicited Response</text>
    <text x="430" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">no prior AuthnRequest</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="570" :y1="75" :x2="640" :y2="75" color="#34d399" :width="2" flow/>
    <rect x="650" y="40" width="200" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
    <text x="750" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">SP ACS → session</text>
    <text x="750" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">local cookie issued</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <text x="450" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Great UX for dashboards — weaker request-response correlation</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در لاگین ⁨IdP-Initiated⁩ کاربر از پرتال ⁨IdP⁩ شروع می‌کند، روی کاشی اپ کلیک می‌کند، و یک پاسخ ⁨SAML⁩ بدون درخواست قبلی به ⁨ACS⁩ی ⁨SP⁩ می‌رسد. ⁨SP⁩ بعد از اعتبارسنجی، سشن محلی می‌سازد—بدون ⁨AuthnRequest⁩ پیشین.

از نظر تجربه‌ی کاربری برای داشبورد سازمانی عالی است، ولی همبستگی درخواست-پاسخ را از دست می‌دهید. اسلاید بعد دقیقاً روی ریسک‌های امنیتی همین الگو تمرکز می‌کند.

</div>
-->

---
layout: default
class: sc
section: IdPRisk
---

<div class="sc-kicker">IdP-Initiated Risks</div>

# The Inherent Risks of IdP-Initiated Login

<div class="sc-lead">No InResponseTo means weaker binding between browser intent and assertion.</div>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card bad sc-in" style="--d:.06s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">What goes missing</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">No InResponseTo correlation to a prior AuthnRequest</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Susceptible to login-CSRF / session-fixation style attacks</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.14s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#a7f3d0">Safer pattern</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Convert tile clicks into an SP-initiated flow when possible</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Keep short validity and strict replay checks if you must accept it</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

ریسک ذاتی این است که بدون ⁨InResponseTo⁩، همبستگی بین نیت مرورگر و ادعای ورودی ضعیف می‌شود. همین شکاف، مسیرهایی شبیه ⁨login-CSRF⁩ یا تثبیت سشن را بازتر می‌کند—مثلاً کاشتن یک ⁨Assertion⁩ معتبر در مرورگر قربانی.

الگوی امن‌تر این است که کلیک کاشی را تا حد ممکن به جریان ⁨SP-Initiated⁩ تبدیل کنید. اگر مجبورید ⁨IdP-Initiated⁩ را بپذیرید، اعتبار کوتاه و دفاع سخت ⁨replay⁩ را اجباری کنید. حالا ببینیم بعد از لاگین موفق، ⁨SAML⁩ چه نقشی دارد و چه نقشی ندارد.

</div>
-->

---
layout: default
class: sc
section: After
---

<div class="sc-kicker">After Authentication</div>

# Post-Login Reality: SAML Steps Aside

<div class="sc-lead">SAML authenticates at a point in time — the SP then owns its own session.</div>

<div class="sc-grid-3 mt-2" style="gap:0.5rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:0.92rem; color:#bae6fd">Local session</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">SP issues its own cookies after validation</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:0.92rem; color:#fde68a">Role mapping</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Map IdP group attributes into local roles</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:0.92rem; color:#a7f3d0">JIT provisioning</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Create the user on first successful login</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

واقعیت بعد از لاگین این است که ⁨SAML⁩ کنار می‌رود. احراز هویت در یک نقطه‌ی زمانی انجام شده؛ از این‌جا به بعد ⁨SP⁩ سشن محلی خودش را با کوکی مدیریت می‌کند. نقش‌ها معمولاً از ویژگی‌های گروهی ⁨IdP⁩ به نقش‌های محلی نگاشت می‌شوند.

⁨Just-In-Time provisioning⁩ یا ⁨JIT⁩ کاربر را در اولین ورود موفق می‌سازد—برای پیوستن افراد خوب است. اما ⁨SAML⁩ به‌تنهایی خروج و قطع دسترسی را پوشش نمی‌دهد. همین شکاف ما را به ⁨SCIM⁩ می‌رساند.

</div>
-->

---
layout: default
class: sc
section: Offboard
---

<div class="sc-kicker">Lifecycle Gap</div>

# The Offboarding Gap: SAML vs SCIM

<div class="sc-lead">Disabling a user at the IdP does not kill active SP sessions by itself.</div>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card bad sc-in" style="--d:.06s; padding:0.95rem">
    <div class="sc-chip bad" style="font-size:0.65rem; padding:0.05rem 0.4rem">SAML alone</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Speaks at login time only</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem; color:#fecaca">Open sessions keep working after IdP disable</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.14s; padding:0.95rem">
    <div class="sc-chip good" style="font-size:0.65rem; padding:0.05rem 0.4rem">SCIM</div>
    <div class="sc-card-title mt-2" style="font-size:0.95rem; color:#a7f3d0">System for Cross-domain Identity Management</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Server-to-server create / update / deactivate sync</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

شکاف آفبوردینگ حیاتی است: اگر کارمند در ⁨IdP⁩ غیرفعال شود ولی دیگر لاگین نکند، ⁨SAML⁩ چیزی به ⁨SP⁩ نمی‌گوید و سشن‌های باز می‌توانند به کار ادامه دهند. ⁨SAML⁩ فقط در زمان ورود حرف می‌زند.

⁨SCIM⁩ یا ⁨System for Cross-domain Identity Management⁩ این شکاف را با همگام‌سازی سرور‌به‌سرور پر می‌کند: ساخت، به‌روزرسانی، و غیرفعال‌سازی کاربر. اسلاید بعد این دو را در یک ماتریس کنار هم می‌گذارد.

</div>
-->

---
layout: default
class: sc
section: Matrix
---

<div class="sc-kicker">Complementary Protocols</div>

# SAML vs SCIM Feature Matrix

<div class="sc-lead">Authentication at login versus continuous lifecycle provisioning.</div>

<table class="sc-table mt-2" style="font-size:0.74rem">
  <thead>
    <tr>
      <th style="width:28%">Dimension</th>
      <th style="width:36%">SAML</th>
      <th style="width:36%">SCIM</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.05s">
      <td>Execution timing</td>
      <td style="color:#fde68a">At login time</td>
      <td style="color:#a7f3d0">On real-time identity changes</td>
    </tr>
    <tr class="sc-in" style="--d:.1s">
      <td>Network route</td>
      <td style="color:#fde68a">Browser relay</td>
      <td style="color:#a7f3d0">Server-to-server</td>
    </tr>
    <tr class="sc-in" style="--d:.15s">
      <td>Responsibility</td>
      <td style="color:#fde68a">Authentication</td>
      <td style="color:#a7f3d0">Provisioning / deprovisioning</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

ماتریس را ساده نگه دارید. از نظر زمان اجرا، ⁨SAML⁩ در لحظه‌ی لاگین کار می‌کند و ⁨SCIM⁩ هنگام تغییر واقعی هویت—استخدام، جابه‌جایی، خروج. از نظر مسیر شبکه، یکی با رله‌ی مرورگر است و دیگری سرور‌به‌سرور.

مسئولیت‌ها هم متفاوت‌اند: ⁨SAML⁩ احراز هویت می‌کند؛ ⁨SCIM⁩ تأمین و قطع دسترسی کاربر را مدیریت می‌کند. در پروداکشن سازمانی معمولاً هر دو لازم‌اند. حالا به عملیات گواهی برگردیم—چون اعتماد ⁨SAML⁩ روی گواهی امضا می‌چرخد.

</div>
-->

---
layout: default
class: sc
section: Certs
---

<div class="sc-kicker">Operations</div>

# Certificate Lifecycle and Dual-Trust Migration

<div class="sc-lead">IdP signing certificates expire — rotate with a zero-downtime overlap window.</div>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.95rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fde68a">Dual-cert window</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Accept old and new certs during rollover</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Encode both in metadata for a clean cutover</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.95rem">
    <div class="sc-card-title" style="font-size:1rem; color:#bae6fd">Refresh reality</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Automated metadata refresh where available</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Otherwise careful manual XML uploads</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

گواهی امضای ⁨IdP⁩ منقضی می‌شود—این یک رویداد عملیاتی است، نه استثنا. برای قطعی صفر، پنجره‌ی اعتماد دوگانه بسازید: در دوره‌ی تعویض، هم گواهی قدیم و هم جدید را بپذیرید و هر دو را در ⁨Metadata⁩ نگه دارید تا جابه‌جایی نرم باشد.

بعضی اکوسیستم‌ها تازه‌سازی خودکار ⁨Metadata⁩ دارند؛ در بقیه باید آپلود دستی ⁨XML⁩ را با دقت و هماهنگی انجام دهید. اسلاید بعد روی یک دام عملیاتی دیگر می‌رود: انحراف ساعت و ناهماهنگی‌های پیکربندی.

</div>
-->

---
layout: default
class: sc
section: Ops
---

<div class="sc-kicker">Debugging Reality</div>

# Clock Skew and Operational Pitfalls

<div class="sc-lead">Tiny drifts and tiny string mismatches break otherwise-valid logins.</div>

<div class="sc-grid-2 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fde68a">Clock skew</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">NotBefore / NotOnOrAfter windows are tight</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Typical tolerance: 30–120 seconds</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">Config mismatches</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Trailing slashes in Entity IDs</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Staging vs prod ACS / metadata mix-ups</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Renamed attributes that break role mapping</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

انحراف ساعت پنجره‌ی ⁨NotBefore⁩ و ⁨NotOnOrAfter⁩ را می‌شکند؛ تحمل معمول سی تا صد و بیست ثانیه است و ⁨NTP⁩ روی همه‌ی گره‌ها ضروری است. دام‌های پیکربندی هم به همان اندازه شایع‌اند: اسلش انتهایی در ⁨Entity ID⁩، قاطی شدن ⁨staging⁩ و ⁨prod⁩ در ⁨ACS⁩ یا ⁨Metadata⁩، و تغییر نام ویژگی‌ها که نگاشت نقش را خراب می‌کند.

بیشتر «شکست‌های ⁨SAML⁩» در پروداکشن، باگ پروتکل نیستند—بهداشت پیکربندی‌اند. حالا سؤال اضطراری: اگر خود ⁨IdP⁩ از کار بیفتد چه می‌کنید؟

</div>
-->

---
layout: default
class: sc
section: BreakGlass
---

<div class="sc-kicker">Outage Resilience</div>

# Emergency Break-Glass Access

<div class="sc-lead">When the IdP is down, SSO-only apps become unreachable without a bypass.</div>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.95rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fde68a">Requirement</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Local emergency administrator accounts that bypass SSO</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Kept rare, strong, and tightly controlled</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.95rem">
    <div class="sc-card-title" style="font-size:1rem; color:#bae6fd">Governance</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Monitor and audit every break-glass login</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Treat use as an incident-worthy event</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

اگر ⁨IdP⁩ قطع شود و اپ فقط از ⁨SSO⁩ قبول کند، حتی ادمین‌ها هم بیرون می‌مانند. به همین دلیل به حساب‌های اضطراری محلی یا ⁨break-glass⁩ نیاز دارید که ⁨SSO⁩ را دور بزنند—کم‌تعداد، قوی، و شدیداً کنترل‌شده.

هر ورود ⁨break-glass⁩ باید مانیتور و ممیزی شود و مثل یک رویداد قابل‌پیگیری دیده شود، نه میان‌بر روزمره. از ورود اضطراری به خروج هماهنگ می‌رویم: ⁨Single Logout⁩.

</div>
-->

---
layout: default
class: sc
section: SLO
---

<div class="sc-kicker">Logout Reality</div>

# Single Logout (SLO): Mechanics and Fragility

<div class="sc-lead">Coordinated logout across IdP and all SPs sounds clean — practice is brittle.</div>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#bae6fd">Theory</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">One logout signal reaches the IdP and participating SPs</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.14s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">Fragility</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Network drops · down apps · closed tabs leave orphaned sessions</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem; color:#fde68a">Rely on short SP session lifetimes as defense in depth</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨Single Logout⁩ یا ⁨SLO⁩ در تئوری خروج هماهنگ از ⁨IdP⁩ و همه‌ی ⁨SP⁩هاست. در عمل شکننده است: قطع شبکه، اپ خاموش، یا تب بسته‌شده می‌تواند سشن یتیم به‌جا بگذارد.

به همین دلیل نباید فقط روی پیام کامل ⁨SLO⁩ حساب کنید؛ عمر کوتاه سشن محلی ⁨SP⁩ لایه‌ی دفاعی ضروری است. حالا ⁨SAML⁩ را کنار ⁨OAuth 2.0⁩ و ⁨OpenID Connect⁩ بگذاریم تا مرز مسئولیت‌ها روشن شود.

</div>
-->

---
layout: default
class: sc
section: Compare
---

<div class="sc-kicker">Protocol Landscape</div>

# SAML vs OAuth 2.0 vs OpenID Connect

<div class="sc-lead">Three different jobs — do not treat them as interchangeable labels.</div>

<div class="sc-grid-3 mt-2" style="gap:0.5rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.85rem">
    <div class="sc-chip gold" style="font-size:0.65rem; padding:0.05rem 0.4rem">SAML</div>
    <div class="sc-card-title mt-2" style="font-size:0.95rem; color:#fde68a">Enterprise browser SSO</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">XML assertions between IdP and SP</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.85rem">
    <div class="sc-chip" style="font-size:0.65rem; padding:0.05rem 0.4rem; border-color: rgba(165,180,252,0.5); color:#c7d2fe">OAuth 2.0</div>
    <div class="sc-card-title mt-2" style="font-size:0.95rem; color:#c7d2fe">API authorization</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Delegation framework — not an identity protocol by itself</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.85rem">
    <div class="sc-chip teal" style="font-size:0.65rem; padding:0.05rem 0.4rem">OIDC</div>
    <div class="sc-card-title mt-2" style="font-size:0.95rem; color:#99f6e4">Modern authentication</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">JSON / JWT identity layer on top of OAuth 2.0</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

این سه را قاطی نکنید. ⁨SAML⁩ برای ⁨SSO⁩ مرورگر‌محور سازمانی با ⁨Assertion⁩های ⁨XML⁩ است. ⁨OAuth 2.0⁩ یک چارچوب مجوزدهی ⁨API⁩ و تفویض دسترسی است—به‌تنهایی پروتکل هویت نیست. ⁨OpenID Connect⁩ یا ⁨OIDC⁩ لایه‌ی احراز هویت مدرن با ⁨JSON⁩ و ⁨JWT⁩ روی همان بستر ⁨OAuth⁩ است.

هرکدام مسئله‌ی متفاوتی را حل می‌کنند. اسلاید بعد ⁨SAML⁩ و ⁨OIDC⁩ را روی ابعاد عملی کنار هم می‌گذارد.

</div>
-->

---
layout: default
class: sc
section: OIDC
---

<div class="sc-kicker">Side-by-Side</div>

# SAML vs OIDC Feature Comparison

<div class="sc-lead">Same federation goal — different artifact, fit, and configuration style.</div>

<table class="sc-table mt-2" style="font-size:0.7rem">
  <thead>
    <tr>
      <th style="width:24%">Dimension</th>
      <th style="width:38%">SAML 2.0</th>
      <th style="width:38%">OIDC</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.04s">
      <td>Primary use</td>
      <td style="color:#fde68a">Enterprise browser SSO</td>
      <td style="color:#99f6e4">Modern web / mobile auth</td>
    </tr>
    <tr class="sc-in" style="--d:.08s">
      <td>Artifact</td>
      <td style="color:#fde68a">XML assertion</td>
      <td style="color:#99f6e4">JWT (ID Token)</td>
    </tr>
    <tr class="sc-in" style="--d:.12s">
      <td>Browser SSO</td>
      <td style="color:#a7f3d0">Mature and widely mandated</td>
      <td style="color:#a7f3d0">Native and widely supported</td>
    </tr>
    <tr class="sc-in" style="--d:.16s">
      <td>Native / mobile</td>
      <td style="color:#fecaca">Awkward fit</td>
      <td style="color:#a7f3d0">Natural fit</td>
    </tr>
    <tr class="sc-in" style="--d:.2s">
      <td>Trust config</td>
      <td style="color:#fde68a">XML metadata exchange</td>
      <td style="color:#99f6e4">Discovery endpoints &amp; client secrets</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

مقایسه را از کاربرد اصلی شروع کنید: ⁨SAML⁩ هنوز زبان غالب ⁨SSO⁩ مرورگر سازمانی است؛ ⁨OIDC⁩ برای وب و موبایل مدرن طبیعی‌تر است. آرتیفکت یکی ⁨XML Assertion⁩ است و دیگری ⁨JWT ID Token⁩.

هر دو برای ⁨Browser SSO⁩ بالغ‌اند، ولی فیت موبایل و نیتیو برای ⁨SAML⁩ نامناسب است و برای ⁨OIDC⁩ طبیعی. پیکربندی اعتماد در ⁨SAML⁩ با تبادل ⁨Metadata XML⁩ است؛ در ⁨OIDC⁩ با ⁨discovery endpoint⁩ و اسرار کلاینت. بسیاری از محصولات ⁨B2B⁩ هر دو را نگه می‌دارند—اسلاید بعد همین را توضیح می‌دهد.

</div>
-->

---
layout: default
class: sc
section: Both
---

<div class="sc-kicker">Product Reality</div>

# Enterprise Architecture: Supporting Both Protocols

<div class="sc-lead">B2B SaaS often ships SAML and OIDC together — different clients, one product.</div>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.95rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fde68a">Why SAML stays</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Enterprise IT mandates and existing IdP federation</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Procurement and compliance still expect ACS + metadata</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.95rem">
    <div class="sc-card-title" style="font-size:1rem; color:#99f6e4">Why OIDC grows</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Mobile apps, SPAs, and API-centric clients</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">JSON/JWT stacks integrate cleanly with OAuth access</div>
  </div>
</div>

<div class="sc-chip gold mt-3 sc-in" style="--d:.24s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.8rem">
  Support both when your customers demand enterprise SSO and your product has modern clients
</div>

<!--
<div dir="rtl" lang="fa">

واقعیت معماری محصول این است: بسیاری از پلتفرم‌های ⁨B2B SaaS⁩ هم‌زمان ⁨SAML⁩ و ⁨OIDC⁩ را نگه می‌دارند. ⁨SAML⁩ به‌خاطر الزام ⁨IT⁩ سازمانی، ⁨IdP⁩های موجود، و انتظار ⁨ACS⁩ به‌علاوه‌ی ⁨Metadata⁩ در خرید و انطباق می‌ماند.

⁨OIDC⁩ برای موبایل، ⁨SPA⁩، و کلاینت‌های ⁨API‌محور رشد می‌کند چون با ⁨JSON⁩ و ⁨JWT⁩ و دسترسی ⁨OAuth⁩ تمیزتر جور می‌شود. انتخاب، مد نیست—ترکیب کلاینت و الزام مشتری است. اسلاید آخر تصویر ذهنی یکپارچه را جمع می‌کند.

</div>
-->

---
layout: default
class: sc
section: Close
---

<div class="sc-kicker">Summary</div>

# Closing Architectural Summary

<div class="sc-lead">Pre-shared trust · browser-relayed signed XML · strict checks · SCIM · cert discipline.</div>

<div class="sc-grid-2 mt-1" style="gap:0.45rem">
  <div class="sc-card sc-in" style="--d:.05s; padding:0.55rem 0.75rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#bae6fd">Metadata trust before login</div>
  </div>
  <div class="sc-card sc-in" style="--d:.08s; padding:0.55rem 0.75rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#fde68a">Browser relays signed assertions</div>
  </div>
  <div class="sc-card sc-in" style="--d:.11s; padding:0.55rem 0.75rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#fecaca">Validate every response rule</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.55rem 0.75rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#a7f3d0">Pair SAML with SCIM for leavers</div>
  </div>
  <div class="sc-card sc-in" style="--d:.17s; padding:0.55rem 0.75rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#c7d2fe">Dual-cert rotation without downtime</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.55rem 0.75rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#99f6e4">OIDC for modern clients · SAML for mandates</div>
  </div>
</div>

<div class="sc-chip gold mt-3 sc-in" style="--d:.28s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.8rem">
  SAML is enterprise SSO done with signed XML — security lives in the checks you never skip
</div>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی معماری: اعتماد ⁨Metadata⁩ را قبل از لاگین بسازید؛ مرورگر ⁨Assertion⁩ امضاشده را رله می‌کند؛ همه‌ی قواعد اعتبارسنجی پاسخ را اجرا کنید؛ برای خروج افراد ⁨SAML⁩ را با ⁨SCIM⁩ جفت کنید؛ چرخش گواهی را با پنجره‌ی دوگانه بدون قطعی انجام دهید؛ و برای کلاینت مدرن ⁨OIDC⁩ را کنار الزام سازمانی ⁨SAML⁩ نگه دارید.

⁨SAML⁩ ورود یکپارچه‌ی سازمانی با ⁨XML⁩ امضاشده است—امنیت‌اش در چک‌هایی است که هرگز جا نمی‌اندازید. ممنون که همراه بودید؛ اگر تجربه‌ی ⁨XSW⁩، تعویض گواهی، یا شکاف آفبوردینگ داشته‌اید، در نظرات بنویسید.

</div>
-->
