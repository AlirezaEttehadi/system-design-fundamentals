---
theme: default
title: Single Sign-On (SSO)
info: |
  Single Sign-On (SSO): Architectural Patterns, Federation Protocols, and Production Operations —
  System Design Fundamentals, Session 33.
  A Persian-narrated educational video covering password sprawl, the SSO trust model,
  IdP/SP/RP roles, two-tier session lifecycle, SAML 2.0 vs OpenID Connect, Single Logout fragility,
  front-channel vs back-channel logout, defensive session design, deployment topologies,
  tenant routing, SCIM/JIT provisioning, and operational hardening.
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
  ogTitle: Single Sign-On (SSO)
  ogDescription: Federated Identity · Enterprise Trust Patterns · SAML vs. OIDC Architecture
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 50%">
<div class="sc-kicker">System Design Foundations · Session 33</div>
<h1 style="font-size: 2.55rem; line-height: 1.05">Single Sign-On<br><span style="color:#99f6e4">(SSO)</span></h1>
<div class="mt-3 text-base muted leading-snug">Federated Identity · Enterprise Trust Patterns · SAML vs. OIDC Architecture</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip teal" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">IdP Trust</span>
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">SAML 2.0</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">OIDC</span>
<span class="sc-chip good" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Local Sessions</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 420 280" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<circle cx="210" cy="130" r="48" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2" />
<text x="210" y="124" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">IdP</text>
<text x="210" y="144" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">signed claims</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="18" y="28" width="100" height="52" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.5" />
<text x="68" y="50" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">SaaS A</text>
<text x="68" y="68" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">local session</text>
<rect x="302" y="28" width="100" height="52" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.5" />
<text x="352" y="50" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">SaaS B</text>
<text x="352" y="68" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">local session</text>
<rect x="18" y="200" width="100" height="52" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="68" y="222" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">Internal</text>
<text x="68" y="240" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">local session</text>
<rect x="302" y="200" width="100" height="52" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="352" y="222" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">Mobile</text>
<text x="352" y="240" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">local session</text>
</g>
<g class="sc-in" style="--d:.34s">
<ScArrow :x1="118" :y1="54" :x2="162" :y2="110" color="#5eead4" :width="1.6" dashed />
<ScArrow :x1="302" :y1="54" :x2="258" :y2="110" color="#5eead4" :width="1.6" dashed />
<ScArrow :x1="118" :y1="226" :x2="162" :y2="150" color="#5eead4" :width="1.6" dashed />
<ScArrow :x1="302" :y1="226" :x2="258" :y2="150" color="#5eead4" :width="1.6" dashed />
</g>
<g class="sc-in" style="--d:.48s">
<rect x="70" y="255" width="280" height="22" rx="8" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.2" />
<text x="210" y="270" text-anchor="middle" fill="#d5e0ee" style="font-size: 11px" font-weight="600">Trust hub · not one shared global session</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام و خوش اومدید به جلسه‌ی سی‌وسوم از مجموعه‌ی ⁨System Design Foundations⁩. موضوع این ویدیو ⁨Single Sign-On⁩ یا ⁨SSO⁩ است: الگوهای معماری هویت فدرال، پروتکل‌های فدراسیون، و عملیات پروداکشن.

مشکل سازمانی آشناست—هر اپلیکیشن رمز جدا، ⁨MFA⁩ جدا، و لاگ حسابرسی جدا نگه می‌دارد. ⁨SSO⁩ این پراکندگی را با یک الگوی اعتماد حل می‌کند، نه با یک سشن مشترک سراسری. ⁨IdP⁩ هویت را اثبات می‌کند و یک ادعای رمزنگاری‌شده می‌فرستد؛ هر اپلیکیشن بعد از تأیید ادعا، سشن محلی خودش را می‌سازد و قواعد مجوز خودش را اعمال می‌کند.

در حدود ۱۲ تا ۱۵ دقیقه‌ی آینده نقش‌ها، چرخه‌ی دو‌لایه‌ی سشن، مقایسه‌ی ⁨SAML 2.0⁩ و ⁨OpenID Connect⁩، شکنندگی ⁨Single Logout⁩، توپولوژی‌های استقرار، مسیریابی ⁨Tenant⁩، ⁨SCIM⁩ و ⁨JIT⁩، و سخت‌کاری عملیاتی را مرور می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Problem · Credential Sprawl</div>

# The Enterprise Problem: Password Sprawl &amp; Credential Silos

<div class="sc-lead">Every siloed app reinvents passwords, MFA, lockouts, and audit — until offboarding breaks.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.65rem">
<div class="sc-card bad sc-in" style="--d:.08s; padding: 0.7rem 0.85rem">
<div class="sc-chip bad" style="font-size: 0.68rem; padding: 0.06rem 0.45rem">Siloed Auth · Chaos</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem; color: #fecaca">Every app owns credentials</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Separate passwords, reset flows, MFA, lockout rules, and audit logs per application.</div>
<svg viewBox="0 0 340 88" class="sc-svg mt-2">
<rect x="8" y="18" width="70" height="52" rx="8" fill="rgba(251,113,133,0.15)" stroke="#fb7185" stroke-width="1.3" />
<text x="43" y="42" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">App A</text>
<text x="43" y="58" text-anchor="middle" fill="#93a6bd" style="font-size: 9px">pwd+MFA</text>
<rect x="90" y="18" width="70" height="52" rx="8" fill="rgba(251,113,133,0.15)" stroke="#fb7185" stroke-width="1.3" />
<text x="125" y="42" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">App B</text>
<text x="125" y="58" text-anchor="middle" fill="#93a6bd" style="font-size: 9px">pwd+MFA</text>
<rect x="172" y="18" width="70" height="52" rx="8" fill="rgba(251,113,133,0.15)" stroke="#fb7185" stroke-width="1.3" />
<text x="207" y="42" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">App C</text>
<text x="207" y="58" text-anchor="middle" fill="#93a6bd" style="font-size: 9px">pwd+MFA</text>
<rect x="254" y="18" width="70" height="52" rx="8" fill="rgba(251,113,133,0.15)" stroke="#fb7185" stroke-width="1.3" />
<text x="289" y="42" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700">App D</text>
<text x="289" y="58" text-anchor="middle" fill="#93a6bd" style="font-size: 9px">pwd+MFA</text>
</svg>
</div>
<div class="sc-card good sc-in" style="--d:.2s; padding: 0.7rem 0.85rem">
<div class="sc-chip good" style="font-size: 0.68rem; padding: 0.06rem 0.45rem">Unified SSO · Hub</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem; color: #a7f3d0">Central IdP authenticates</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Credentials and MFA live at the IdP. Apps trust signed assertions, then create local sessions.</div>
<svg viewBox="0 0 340 88" class="sc-svg mt-2">
<circle cx="170" cy="44" r="28" fill="rgba(52,211,153,0.16)" stroke="#34d399" stroke-width="1.6" />
<text x="170" y="48" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="800">IdP</text>
<rect x="8" y="28" width="58" height="32" rx="7" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.2" />
<text x="37" y="48" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">A</text>
<rect x="274" y="28" width="58" height="32" rx="7" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.2" />
<text x="303" y="48" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">B</text>
<ScArrow :x1="66" :y1="44" :x2="140" :y2="44" color="#5eead4" :width="1.3" />
<ScArrow :x1="200" :y1="44" :x2="274" :y2="44" color="#5eead4" :width="1.3" />
</svg>
</div>
</div>

<div class="sc-card bad sc-in mt-2" style="--d:.34s; padding: 0.55rem 0.85rem; text-align: center">
<div style="font-size: 0.86rem; color: #fecaca; font-weight: 600">Offboarding trap: disabling the IdP account does <span style="color:#fde68a">not</span> instantly kill pre-existing local app sessions</div>
</div>

<!--
<div dir="rtl">

پراکندگی رمز عبور در سازمان یک بدهی امنیتی و عملیاتی است. هر اپلیکیشن سیلو خودش را دارد: هش رمز، جریان بازیابی، ⁨MFA⁩، قوانین قفل حساب، و لاگ حسابرسی جدا. سطح حمله بزرگ می‌شود، کاربر ده‌ها رمز نگه می‌دارد، و تیم هویت نمی‌تواند یک نقطه‌ی کنترل واحد داشته باشد.

⁨SSO⁩ اعتبارنامه‌ها را در ⁨IdP⁩ متمرکز می‌کند و اپ‌ها به ادعای امضاشده اعتماد می‌کنند. اما یک دام حیاتی باقی می‌ماند: وقتی کارمند را در ⁨IdP⁩ غیرفعال می‌کنید، سشن‌های محلی از قبل ساخته‌شده روی اپلیکیشن‌ها لزوماً همان لحظه نمی‌میرند. بدون تایم‌اوت، سقف عمر مطلق، و سیگنال ابطال، دسترسی یتیم می‌ماند. این همان جایی است که معماری سشن محلی اهمیت پیدا می‌کند.

</div>
-->

---
layout: default
class: sc
section: Terminology
---

<div class="sc-kicker">Fundamentals · Three Roles</div>

# Core SSO Terminology: The Three-Body Model

<div class="sc-lead">Same actors, different protocol names — keep the responsibility boundary sharp.</div>

<table class="sc-table mt-1" style="font-size: 0.82rem">
<thead>
<tr>
<th style="width: 28%">Generic Concept</th>
<th class="up" style="width: 36%">SAML 2.0</th>
<th class="out" style="width: 36%">OpenID Connect</th>
</tr>
</thead>
<tbody>
<tr>
<td>Human actor</td>
<td class="up">Principal / Subject</td>
<td class="out">End-User</td>
</tr>
<tr>
<td>Auth authority</td>
<td class="up">Identity Provider (IdP)</td>
<td class="out">OpenID Provider (OP)</td>
</tr>
<tr>
<td>Consuming app</td>
<td class="up">Service Provider (SP)</td>
<td class="out">Relying Party (RP)</td>
</tr>
</tbody>
</table>

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div class="sc-card sc-in" style="--d:.2s; padding: 0.7rem 0.85rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">IdP / OP</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem; color: #99f6e4">Who is this user?</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem">Authenticate · MFA · issue signed identity claims</div>
</div>
<div class="sc-card sc-in" style="--d:.28s; padding: 0.7rem 0.85rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">SP / RP</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem; color: #fde68a">What can this user do here?</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem">Local AuthZ · RBAC/ABAC · resource ownership checks</div>
</div>
</div>

<!--
<div dir="rtl">

مدل سه‌نقشی را قفل کنید. کاربر یا ⁨Principal⁩ همان انسان است. مرجع احراز هویت در ⁨SAML 2.0⁩ می‌شود ⁨Identity Provider⁩ یا ⁨IdP⁩، و در ⁨OpenID Connect⁩ همان نقش ⁨OpenID Provider⁩ یا ⁨OP⁩ نام دارد. اپلیکیشن مصرف‌کننده در ⁨SAML⁩ می‌شود ⁨Service Provider⁩ یا ⁨SP⁩، و در ⁨OIDC⁩ می‌شود ⁨Relying Party⁩ یا ⁨RP⁩.

مرز مسئولیت حیاتی است: ⁨IdP⁩ فقط پاسخ می‌دهد «این کاربر کیست؟»—با ⁨MFA⁩ و ادعای امضاشده. ⁨SP⁩ یا ⁨RP⁩ پاسخ می‌دهد «اینجا چه کاری می‌تواند بکند؟». ادعاهایی مثل ایمیل، گروه، یا ⁨Tenant⁩ به مجوزدهی کمک می‌کنند، اما جایگزین بررسی سطح ⁨Resource⁩ داخل اپلیکیشن نمی‌شوند. ⁨AuthN⁩ متمرکز است؛ ⁨AuthZ⁩ محلی می‌ماند.

</div>
-->

---
layout: default
class: sc
section: Session Lifecycle
---

<div class="sc-kicker">Flow · Two-Tier Sessions</div>

# How SSO Works: The Two-Tier Session Lifecycle

<div class="sc-lead">One IdP session enables N independent application sessions — not one shared cookie.</div>

<svg viewBox="0 0 920 210" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="16" width="200" height="78" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.5" />
<text x="120" y="42" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">1 · App 1 login</text>
<text x="120" y="62" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">redirect → IdP</text>
<text x="120" y="80" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">credentials + MFA</text>
</g>
<g class="sc-in" style="--d:.16s">
<ScArrow :x1="230" :y1="55" :x2="270" :y2="55" color="#93a6bd" :width="2" />
</g>
<g class="sc-in" style="--d:.22s">
<rect x="290" y="16" width="200" height="78" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.5" />
<text x="390" y="42" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">2 · IdP session</text>
<text x="390" y="62" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">IdP cookie set</text>
<text x="390" y="80" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">signed assertion</text>
</g>
<g class="sc-in" style="--d:.3s">
<ScArrow :x1="500" :y1="55" :x2="540" :y2="55" color="#93a6bd" :width="2" />
</g>
<g class="sc-in" style="--d:.36s">
<rect x="560" y="16" width="200" height="78" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.5" />
<text x="660" y="42" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">3 · App 1 local</text>
<text x="660" y="62" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">verify assertion</text>
<text x="660" y="80" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">create local session</text>
</g>
<g class="sc-in" style="--d:.44s">
<rect x="110" y="120" width="700" height="78" rx="12" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="460" y="148" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">4 · App 2 access → redirect → existing IdP cookie → auto-issue assertion</text>
<text x="460" y="172" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">no password re-prompt · App 2 creates its own independent local session</text>
</g>
</svg>

<div class="sc-card sc-in mt-2" style="--d:.52s; padding: 0.55rem 0.9rem; text-align: center; border-color: rgba(94,234,212,0.4)">
<div style="font-size: 0.9rem; color: #99f6e4; font-weight: 700">1 IdP Session → N Application Sessions</div>
</div>

<!--
<div dir="rtl">

چرخه‌ی سشن دو لایه است. کاربر به اپ یک می‌رود؛ اپ او را به ⁨IdP⁩ هدایت می‌کند. آنجا رمز و ⁨MFA⁩ را می‌دهد. ⁨IdP⁩ کوکی سشن خودش را می‌گذارد و یک ادعای امضاشده برمی‌گرداند. اپ یک ادعا را تأیید می‌کند و سشن محلی خودش را می‌سازد.

حالا کاربر به اپ دو می‌رود. دوباره ⁨Redirect⁩ به ⁨IdP⁩ رخ می‌دهد، اما کوکی ⁨IdP⁩ هنوز زنده است؛ پس بدون پرسیدن دوباره‌ی رمز، ادعای جدید صادر می‌شود و اپ دو سشن محلی مستقل خودش را می‌سازد. کاربر تجربه‌ی «یک‌بار لاگین» دارد، اما معماریاً هیچ سشن سراسری مشترکی بین اپ‌ها وجود ندارد—فقط اعتماد به ⁨IdP⁩ به‌علاوه‌ی سشن‌های محلی جدا.

</div>
-->

---
layout: default
class: sc
section: Protocols
---

<div class="sc-kicker">Protocols · Face-Off</div>

# Protocol Face-Off: SAML 2.0 vs. OpenID Connect (OIDC)

<div class="sc-lead">XML enterprise federation versus JSON/JWT identity on top of OAuth 2.0.</div>

<table class="sc-table mt-1" style="font-size: 0.78rem">
<thead>
<tr>
<th style="width: 22%"></th>
<th class="up" style="width: 39%">SAML 2.0</th>
<th class="out" style="width: 39%">OpenID Connect</th>
</tr>
</thead>
<tbody>
<tr>
<td>Message format</td>
<td class="up">XML Assertion</td>
<td class="out">JSON / JWT ID Token</td>
</tr>
<tr>
<td>Foundation</td>
<td>SAML standard</td>
<td>OAuth 2.0 + OIDC layer</td>
</tr>
<tr>
<td>Primary domain</td>
<td>Legacy / Enterprise SaaS</td>
<td>Modern Web · Mobile · APIs</td>
</tr>
<tr>
<td>API access</td>
<td>Decoupled from SAML</td>
<td>Native OAuth Access Tokens</td>
</tr>
<tr>
<td>Setup</td>
<td>Metadata XML · ACS URL · X.509</td>
<td>Discovery · Client ID/Secret · Redirect URI</td>
</tr>
</tbody>
</table>

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div class="sc-card sc-in" style="--d:.2s; padding: 0.55rem 0.75rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Choose SAML when</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem">Corporate IdP already speaks SAML · mature SaaS federation · compliance expects ACS + X.509 metadata</div>
</div>
<div class="sc-card sc-in" style="--d:.28s; padding: 0.55rem 0.75rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Choose OIDC when</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem">SPA/mobile/API stacks · need Access Tokens with login · developer-friendly discovery and JWT tooling</div>
</div>
</div>

<!--
<div dir="rtl">

مقابله‌ی پروتکل‌ها را شفاف کنید. ⁨SAML 2.0⁩ روی ⁨Assertion⁩های ⁨XML⁩، فایل ⁨Metadata⁩، آدرس ⁨ACS URL⁩، و گواهی ⁨X.509⁩ می‌چرخد—هنوز استاندارد غالب فدراسیون سازمانی و بسیاری از ⁨SaaS⁩های سازمانی است. ⁨OpenID Connect⁩ یا ⁨OIDC⁩ هویت را با ⁨JSON⁩ و ⁨JWT ID Token⁩ روی بستر ⁨OAuth 2.0⁩ می‌آورد؛ برای وب مدرن، موبایل، و ⁨API⁩ طبیعی‌تر است چون دسترسی به ⁨API⁩ با ⁨Access Token⁩ بومی است.

راهنمای انتخاب: اگر اکوسیستم سازمانی و ⁨IdP⁩ مشتری از قبل ⁨SAML⁩ حرف می‌زند، ⁨SAML⁩ را جدی بگیرید. اگر استک شما ⁨SPA⁩، موبایل، و ⁨API⁩ است و می‌خواهید لاگین و توکن دسترسی یکپارچه باشد، ⁨OIDC⁩ مسیر مدرن است. خیلی از محصولات هر دو را پشتیبانی می‌کنند—انتخاب را با کلاینت و انطباق سازمانی بسنجید، نه با مد.

</div>
-->

---
layout: default
class: sc
section: SLO
---

<div class="sc-kicker">Logout · Coordination Problem</div>

# Single Logout (SLO): The Fragile Coordination

<div class="sc-lead">Terminating one login across many heterogeneous apps is one of identity’s hardest problems.</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="70" width="140" height="60" rx="12" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="1.6" />
<text x="100" y="96" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">App 1</text>
<text x="100" y="116" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">triggers logout</text>
</g>
<g class="sc-in" style="--d:.16s">
<ScArrow :x1="180" :y1="100" :x2="250" :y2="100" color="#fb7185" :width="2" />
</g>
<g class="sc-in" style="--d:.22s">
<circle cx="340" cy="100" r="46" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
<text x="340" y="96" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">IdP</text>
<text x="340" y="116" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">kill IdP session</text>
</g>
<g class="sc-in" style="--d:.32s">
<ScArrow :x1="386" :y1="78" :x2="470" :y2="40" color="#f4c14a" :width="1.6" flow />
<ScArrow :x1="386" :y1="100" :x2="470" :y2="100" color="#f4c14a" :width="1.6" />
<ScArrow :x1="386" :y1="122" :x2="470" :y2="160" color="#f4c14a" :width="1.6" flow />
</g>
<g class="sc-in" style="--d:.4s">
<rect x="480" y="14" width="130" height="48" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.4" />
<text x="545" y="36" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">App 2</text>
<text x="545" y="52" text-anchor="middle" fill="#fda4af" style="font-size: 10px">⚠ may fail</text>
<rect x="480" y="76" width="130" height="48" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.4" />
<text x="545" y="98" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">App 3</text>
<text x="545" y="114" text-anchor="middle" fill="#fda4af" style="font-size: 10px">⚠ network</text>
<rect x="480" y="138" width="130" height="48" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.4" />
<text x="545" y="160" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">App 4</text>
<text x="545" y="176" text-anchor="middle" fill="#fda4af" style="font-size: 10px">⚠ mapping</text>
</g>
<g class="sc-in" style="--d:.5s">
<rect x="640" y="70" width="250" height="60" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.4" />
<text x="765" y="96" text-anchor="middle" fill="#fecaca" style="font-size: 12px" font-weight="700">Orphan local sessions</text>
<text x="765" y="114" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">SLO messages are best-effort</text>
</g>
</svg>

<!--
<div dir="rtl">

⁨Single Logout⁩ یا ⁨SLO⁩ وعده می‌دهد با یک خروج، همه‌ی اپ‌ها هم خارج شوند. مکانیک ساده به نظر می‌رسد: اپ یک خروج را شروع می‌کند، ⁨IdP⁩ سشن خودش را باطل می‌کند، سپس ختم را به اپ دو، سه، و چهار پخش می‌کند.

در عمل این یکی از سخت‌ترین مسائل هویت است. اپلیکیشن‌ها ناهمگون‌اند، نگاشت سشن محلی به شناسه‌ی فدرال ناقص است، شبکه‌ی ⁨Back-Channel⁩ قطع می‌شود، و مرورگر در میانه‌ی زنجیره‌ی ⁨Redirect⁩ بسته می‌شود. پیام ⁨SLO⁩ در بهترین حالت یک تلاش است، نه تضمین اتمیک. به همین دلیل تکیه صرف به پیام‌های ⁨SLO⁩ ناامن است—باید لایه‌های دفاعی سشن را جداگانه طراحی کنید.

</div>
-->

---
layout: default
class: sc
section: Logout Channels
---

<div class="sc-kicker">Mechanics · Channel Trade-offs</div>

# Logout Mechanisms: Front-Channel vs. Back-Channel

<div class="sc-lead">Browser daisy-chains versus server-to-server posts — both fail differently.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.7rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.75rem 0.85rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.68rem; padding: 0.06rem 0.45rem">Front-Channel</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem; color: #fde68a">Browser-driven</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">HTTP 302 / iframe daisy chain through each SP. Relies on the user’s browser staying open and unblocked.</div>
<svg viewBox="0 0 340 70" class="sc-svg mt-2">
<rect x="8" y="18" width="70" height="34" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.2" />
<text x="43" y="40" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">IdP</text>
<ScArrow :x1="84" :y1="35" :x2="108" :y2="35" color="#93a6bd" :width="1.4" />
<rect x="112" y="18" width="60" height="34" rx="8" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.2" />
<text x="142" y="40" text-anchor="middle" fill="#c7d2fe" style="font-size: 11px" font-weight="700">SP1</text>
<ScArrow :x1="178" :y1="35" :x2="202" :y2="35" color="#93a6bd" :width="1.4" />
<rect x="206" y="18" width="60" height="34" rx="8" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.2" />
<text x="236" y="40" text-anchor="middle" fill="#c7d2fe" style="font-size: 11px" font-weight="700">SP2</text>
<ScArrow :x1="272" :y1="35" :x2="296" :y2="35" color="#93a6bd" :width="1.4" />
<rect x="300" y="22" width="28" height="26" rx="6" fill="rgba(251,113,133,0.15)" stroke="#fb7185" stroke-width="1.2" />
<text x="314" y="40" text-anchor="middle" fill="#fecaca" style="font-size: 14px" font-weight="800">✗</text>
</svg>
<div class="mt-2 flex flex-wrap gap-1.5">
<span class="sc-chip bad" style="font-size: 0.62rem; padding: 0.04rem 0.35rem">tab closed</span>
<span class="sc-chip bad" style="font-size: 0.62rem; padding: 0.04rem 0.35rem">popup blockers</span>
<span class="sc-chip bad" style="font-size: 0.62rem; padding: 0.04rem 0.35rem">partial chain</span>
</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.75rem 0.85rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.68rem; padding: 0.06rem 0.45rem">Back-Channel</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem; color: #99f6e4">Server-to-server</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4">Direct POST/RPC from IdP to each RP. Needs network reachability and a reliable local session map.</div>
<svg viewBox="0 0 340 70" class="sc-svg mt-2">
<circle cx="50" cy="35" r="22" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="1.4" />
<text x="50" y="39" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="800">IdP</text>
<ScArrow :x1="78" :y1="28" :x2="118" :y2="18" color="#5eead4" :width="1.4" flow />
<ScArrow :x1="78" :y1="35" :x2="118" :y2="35" color="#5eead4" :width="1.4" />
<ScArrow :x1="78" :y1="42" :x2="118" :y2="52" color="#5eead4" :width="1.4" flow />
<rect x="122" y="6" width="70" height="24" rx="6" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.1" />
<text x="157" y="22" text-anchor="middle" fill="#a7f3d0" style="font-size: 10px" font-weight="700">RP POST</text>
<rect x="122" y="34" width="70" height="24" rx="6" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.1" />
<text x="157" y="50" text-anchor="middle" fill="#a7f3d0" style="font-size: 10px" font-weight="700">RP POST</text>
<rect x="210" y="20" width="110" height="30" rx="8" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.2" />
<text x="265" y="40" text-anchor="middle" fill="#fecaca" style="font-size: 10px" font-weight="700">firewall / map miss</text>
</svg>
<div class="mt-2 flex flex-wrap gap-1.5">
<span class="sc-chip bad" style="font-size: 0.62rem; padding: 0.04rem 0.35rem">reachability</span>
<span class="sc-chip bad" style="font-size: 0.62rem; padding: 0.04rem 0.35rem">session map</span>
<span class="sc-chip bad" style="font-size: 0.62rem; padding: 0.04rem 0.35rem">retries</span>
</div>
</div>
</div>

<!--
<div dir="rtl">

دو کانال خروج را از هم جدا کنید. ⁨Front-Channel⁩ با هدایت مرورگر یا زنجیره‌ی ⁨iframe⁩ پیش می‌رود: ⁨HTTP 302⁩ از ⁨IdP⁩ به هر ⁨SP⁩. شکننده است چون بستن تب، مسدودکننده‌ی پاپ‌آپ، یا قطع زنجیره در میانه‌ی راه، بعضی اپ‌ها را با سشن زنده رها می‌کند.

⁨Back-Channel⁩ تماس مستقیم سرور به سرور است—معمولاً ⁨POST⁩ از ⁨IdP⁩ به هر ⁨RP⁩. مرورگر را دور می‌زند، اما نیاز به دسترس‌پذیری شبکه‌ی مستقیم و نگاشت قابل‌اعتماد سشن محلی دارد. فایروال، ⁨DNS⁩ اشتباه، یا نبود ایندکس ⁨session ↔ subject⁩ باعث شکست می‌شود. هیچ‌کدام تضمین اتمیک نمی‌دهند؛ هر دو را با دفاع سشن محلی تکمیل کنید.

</div>
-->

---
layout: default
class: sc
section: Defense
---

<div class="sc-kicker">Defense · Beyond SLO</div>

# Defensive Session Design: Beyond Logout Propagation

<div class="sc-lead">Never rely on SLO alone. Assume orphan sessions exist after every offboard.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.6rem 0.7rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.62rem; padding: 0.04rem 0.35rem">1 · Idle timeout</div>
<div class="sc-card-title mt-2" style="font-size: 0.95rem; color: #99f6e4">Strict idle caps</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem; line-height: 1.35">Expire unused local sessions even if SLO never arrives.</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.6rem 0.7rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.62rem; padding: 0.04rem 0.35rem">2 · Absolute lifetime</div>
<div class="sc-card-title mt-2" style="font-size: 0.95rem; color: #fde68a">Hard session max</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem; line-height: 1.35">Force re-auth after a fixed window regardless of activity.</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.6rem 0.7rem; border-color: rgba(165,180,252,0.45)">
<div class="sc-chip" style="font-size: 0.62rem; padding: 0.04rem 0.35rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">3 · Short tokens</div>
<div class="sc-card-title mt-2" style="font-size: 0.95rem; color: #c7d2fe">Brief access TTL</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem; line-height: 1.35">Short-lived access tokens shrink the blast radius of theft.</div>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 0.6rem 0.7rem; border-color: rgba(52,211,153,0.4)">
<div class="sc-chip good" style="font-size: 0.62rem; padding: 0.04rem 0.35rem">4 · IdP events</div>
<div class="sc-card-title mt-2" style="font-size: 0.95rem; color: #a7f3d0">Webhook invalidation</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem; line-height: 1.35">Consume IdP logout/offboard events to kill local sessions.</div>
</div>
<div class="sc-card sc-in" style="--d:.22s; padding: 0.6rem 0.7rem; border-color: rgba(251,113,133,0.4)">
<div class="sc-chip bad" style="font-size: 0.62rem; padding: 0.04rem 0.35rem">5 · Step-up MFA</div>
<div class="sc-card-title mt-2" style="font-size: 0.95rem; color: #fecaca">High-risk ops</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem; line-height: 1.35">Re-verify identity for admin, payout, and data export paths.</div>
</div>
<div class="sc-card sc-in" style="--d:.28s; padding: 0.6rem 0.7rem; text-align: center; display: flex; align-items: center; justify-content: center; border-color: rgba(244,193,74,0.5)">
<div style="font-size: 0.88rem; color: #fde68a; font-weight: 700; line-height: 1.35">Layered defense<br>beats perfect SLO</div>
</div>
</div>

<!--
<div dir="rtl">

سیستم پروداکشن نباید فقط به پیام ⁨SLO⁩ تکیه کند. پنج گاردریل را جدی بگیرید: یک، تایم‌اوت بیکاری سخت برای سشن محلی. دو، سقف عمر مطلق سشن تا حتی کاربر فعال هم بعد از پنجره‌ی ثابت دوباره احراز هویت شود. سه، ⁨Access Token⁩ کوتاه‌عمر تا شعاع آسیب سرقت کوچک بماند.

چهار، رویداد یا ⁨Webhook⁩ از ⁨IdP⁩ برای ابطال فوری سشن محلی هنگام خروج یا آفبورد. پنج، ⁨Step-Up MFA⁩ برای عملیات پرریسک مثل ادمین، پرداخت، و خروجی داده. فرض معماری این است که بعد از قطع همکاری، سشن یتیم ممکن است زنده بماند—پس دفاع لایه‌ای باید آن را بی‌اثر کند، نه این‌که به پیام خروج کامل اعتماد کنید.

</div>
-->

---
layout: default
class: sc
section: Topologies
---

<div class="sc-kicker">Topology · Deployment Models</div>

# Deployment Topologies: Centralized vs. Federated vs. Broker

<div class="sc-lead">Complexity moves: one IdP for all apps, many IdPs per SaaS tenant, or a translating broker.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.65rem 0.75rem">
<div class="sc-chip teal" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">1 · Centralized IdP</div>
<div class="sc-card-title mt-2" style="font-size: 0.98rem; color: #99f6e4">Company hub</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem; line-height: 1.35">One enterprise IdP for all internal and SaaS apps.</div>
<svg viewBox="0 0 260 78" class="sc-svg mt-2">
<circle cx="130" cy="28" r="16" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="1.3" />
<text x="130" y="32" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="800">IdP</text>
<rect x="20" y="52" width="50" height="20" rx="5" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1" />
<rect x="105" y="52" width="50" height="20" rx="5" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1" />
<rect x="190" y="52" width="50" height="20" rx="5" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1" />
<ScArrow :x1="130" :y1="44" :x2="130" :y2="52" color="#5eead4" :width="1.1" flow />
<ScArrow :points="[[45,52],[45,44],[215,44],[215,52]]" color="#5eead4" :width="1.1" flow />
</svg>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.65rem 0.75rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">2 · Federated B2B</div>
<div class="sc-card-title mt-2" style="font-size: 0.98rem; color: #fde68a">Many customer IdPs</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem; line-height: 1.35">One multitenant app trusts Okta, Azure AD, Google Workspace per tenant.</div>
<svg viewBox="0 0 260 78" class="sc-svg mt-2">
<rect x="95" y="8" width="70" height="22" rx="6" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="1.2" />
<text x="130" y="23" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="800">SaaS App</text>
<rect x="10" y="48" width="60" height="22" rx="5" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1" />
<text x="40" y="63" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">Okta</text>
<rect x="100" y="48" width="60" height="22" rx="5" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1" />
<text x="130" y="63" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">Azure</text>
<rect x="190" y="48" width="60" height="22" rx="5" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1" />
<text x="220" y="63" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">Google</text>
</svg>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding: 0.65rem 0.75rem">
<div class="sc-chip" style="font-size: 0.65rem; padding: 0.05rem 0.4rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">3 · Identity Broker</div>
<div class="sc-card-title mt-2" style="font-size: 0.98rem; color: #c7d2fe">Protocol bridge</div>
<div class="sc-card-sub mt-2" style="font-size: 0.74rem; line-height: 1.35">Intermediary translates many upstream IdPs into one app interface.</div>
<svg viewBox="0 0 260 78" class="sc-svg mt-2">
<rect x="20" y="28" width="50" height="22" rx="5" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1" />
<rect x="20" y="54" width="50" height="18" rx="5" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1" />
<rect x="95" y="34" width="70" height="28" rx="8" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.3" />
<text x="130" y="52" text-anchor="middle" fill="#c7d2fe" style="font-size: 10px" font-weight="800">Broker</text>
<rect x="190" y="34" width="50" height="28" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.2" />
<text x="215" y="52" text-anchor="middle" fill="#fde68a" style="font-size: 10px" font-weight="800">App</text>
<ScArrow :x1="70" :y1="39" :x2="95" :y2="39" color="#93a6bd" :width="1.1" />
<ScArrow :x1="165" :y1="48" :x2="190" :y2="48" color="#93a6bd" :width="1.1" />
</svg>
</div>
</div>

<!--
<div dir="rtl">

سه توپولوژی استقرار را ببینید. اول، ⁨Centralized IdP⁩: یک هویت سازمانی برای همه‌ی اپ‌های داخلی و ⁨SaaS⁩—ساده‌ترین مدل برای یک شرکت. دوم، فدراسیون ⁨B2B SaaS⁩: یک محصول چندمستأجری که باید به صدها ⁨IdP⁩ مشتری اعتماد کند—⁨Okta⁩، ⁨Azure AD⁩، ⁨Google Workspace⁩ و بقیه. پیچیدگی اینجا به سمت اپ می‌آید: باید برای هر ⁨Tenant⁩ اعتماد جدا بسازد.

سوم، ⁨Identity Broker⁩: یک میانجی که پروتکل‌ها و ⁨IdP⁩های بالادستی را به یک رابط واحد برای اپ ترجمه می‌کند. اپ فقط با بروکر حرف می‌زند؛ تنوع پروتکل پشت بروکر پنهان می‌شود. واقعیت ⁨B2B⁩ اغلب مدل دوم یا سوم است—و دقیقاً همان‌جا ⁨Tenant Routing⁩ حیاتی می‌شود.

</div>
-->

---
layout: default
class: sc
section: Tenant Routing
---

<div class="sc-kicker">Multi-Tenant · Discovery</div>

# Tenant Routing in Multi-Tenant B2B SaaS

<div class="sc-lead">Pick the correct IdP <b>before</b> authentication — misrouting is a cross-tenant security incident.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.55rem">
<div class="sc-card sc-in" v-click style="--d:.08s; padding: 0.7rem 0.8rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">1 · Email domain</div>
<div class="sc-card-title mt-2" style="font-size: 1rem; color: #99f6e4">Domain match</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.35"><code>user@acme.com</code> → Acme IdP. Needs verified domain ownership.</div>
</div>
<div class="sc-card sc-in" v-click style="--d:.16s; padding: 0.7rem 0.8rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">2 · Tenant URL</div>
<div class="sc-card-title mt-2" style="font-size: 1rem; color: #fde68a">Slug / subdomain</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.35"><code>app.com/acme/login</code> or <code>acme.app.com</code> pins the IdP path.</div>
</div>
<div class="sc-card sc-in" v-click style="--d:.24s; padding: 0.7rem 0.8rem; border-color: rgba(165,180,252,0.45)">
<div class="sc-chip" style="font-size: 0.65rem; padding: 0.05rem 0.4rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">3 · IdP-initiated</div>
<div class="sc-card-title mt-2" style="font-size: 1rem; color: #c7d2fe">Issuer match</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.35">Route via SAML issuer / entityID embedded in the inbound assertion.</div>
</div>
</div>

<svg viewBox="0 0 920 88" class="sc-svg mt-2">
<g class="sc-in" style="--d:.36s">
<rect x="20" y="14" width="180" height="60" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="110" y="40" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px" font-weight="700">Login request</text>
<text x="110" y="58" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">who is the tenant?</text>
</g>
<g class="sc-in" style="--d:.42s">
<ScArrow :x1="210" :y1="44" :x2="250" :y2="44" color="#93a6bd" :width="2" />
</g>
<g class="sc-in" style="--d:.48s">
<rect x="270" y="14" width="220" height="60" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.5" />
<text x="380" y="40" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">Tenant Routing</text>
<text x="380" y="58" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">domain · slug · issuer</text>
</g>
<g class="sc-in" style="--d:.54s">
<ScArrow :x1="500" :y1="44" :x2="540" :y2="44" color="#93a6bd" :width="2" />
</g>
<g class="sc-in" style="--d:.6s">
<rect x="560" y="14" width="340" height="60" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.5" />
<text x="730" y="40" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">Correct customer IdP</text>
<text x="730" y="58" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">then authenticate · never guess across tenants</text>
</g>
</svg>

<!--
<div dir="rtl">

در ⁨B2B SaaS⁩ چندمستأجری، قبل از احراز هویت باید ⁨IdP⁩ درست را انتخاب کنید. سه سازوکار رایج: یک، تطبیق دامنه‌ی ایمیل—مثلاً ⁨user@acme.com⁩ به ⁨IdP⁩ آکمی می‌رود؛ دامنه‌ها باید مالکیت تأییدشده داشته باشند. دو، ⁨URL⁩ اختصاصی ⁨Tenant⁩ با ⁨Slug⁩ مسیر یا زیردامنه مثل ⁨app.com/acme/login⁩ یا ⁨acme.app.com⁩. سه، شروع از سمت ⁨IdP⁩ و مسیریابی با ⁨issuer⁩ یا ⁨entityID⁩ در ادعای ⁨SAML⁩.

اشتباه پیکربندی دامنه می‌تواند به مسیریابی نادرست بین‌مستأجری منجر شود—یک حادثه‌ی امنیتی جدی. مسیرهای ⁨Fallback⁩ را صریح طراحی کنید: اگر کشف مبهم بود، کاربر را به انتخاب ⁨Tenant⁩ هدایت کنید، نه به حدس. هرگز روی دامنه‌ی تأییدنشده اعتماد نکنید.

</div>
-->

---
layout: default
class: sc
section: Provisioning
---

<div class="sc-kicker">Lifecycle · AuthN ≠ Provisioning</div>

# Decoupling AuthN from Provisioning: SCIM &amp; JIT

<div class="sc-lead">SSO proves identity at runtime. Provisioning synchronizes who should exist — and when they must leave.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.65rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.75rem 0.85rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.68rem; padding: 0.06rem 0.45rem">Authentication · SSO</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem; color: #99f6e4">Runtime identity proof</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.4">IdP verifies the human and issues a signed assertion or ID Token. Local AuthZ still belongs to the app.</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.75rem 0.85rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Provisioning · Lifecycle</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem; color: #fde68a">Who exists here?</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.4">Create, update roles, and deprovision users so accounts stay aligned with HR and directory state.</div>
</div>
</div>

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div class="sc-card sc-in" style="--d:.24s; padding: 0.6rem 0.8rem">
<div class="sc-chip" style="font-size: 0.65rem; padding: 0.05rem 0.4rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">JIT</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4"><b style="color:#c7d2fe">Just-In-Time</b> — create or update the local user on first successful SSO login from assertion claims.</div>
</div>
<div class="sc-card sc-in" style="--d:.3s; padding: 0.6rem 0.8rem">
<div class="sc-chip good" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">SCIM 2.0</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.4"><b style="color:#a7f3d0">SCIM</b> — background sync of create, role change, and immediate offboarding from HRIS/IdP to the SaaS app.</div>
</div>
</div>

<!--
<div dir="rtl">

⁨SSO⁩ به‌تنهایی چرخه‌ی عمر کاربر را مدیریت نمی‌کند. احراز هویت در زمان اجرا هویت را ثابت می‌کند؛ ⁨Provisioning⁩ تعیین می‌کند چه حسابی باید وجود داشته باشد، نقشش چیست، و چه زمانی باید حذف شود. مجوز محلی ⁨RBAC⁩ یا ⁨ABAC⁩ همچنان مسئولیت اپ است.

⁨Just-In-Time⁩ یا ⁨JIT⁩ در اولین لاگین موفق، کاربر محلی را از روی ادعا می‌سازد یا به‌روز می‌کند—ساده، اما آفبورد فوری ندارد مگر کاربر دوباره بیاید یا سشن بمیرد. ⁨SCIM 2.0⁩ همگام‌سازی پس‌زمینه‌ای است: ساخت کاربر، تغییر نقش، و قطع دسترسی فوری از ⁨HRIS⁩ یا ⁨IdP⁩ به ⁨SaaS⁩. برای سازمان‌های جدی، ⁨SSO⁩ به‌علاوه‌ی ⁨SCIM⁩ جفت کامل احراز هویت و چرخه‌ی عمر است.

</div>
-->

---
layout: default
class: sc
section: Operations
---

<div class="sc-kicker">Operations · Hardening</div>

# Operational Hardening &amp; Failure Diagnostics

<div class="sc-lead">Most SSO outages are config drift — expired certs, wrong ACS/redirect URIs, and clock skew.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div>
<div class="sc-card sc-in" style="--d:.06s; padding: 0.5rem 0.7rem; margin-bottom: 0.45rem">
<div style="font-size: 0.82rem; color: #99f6e4; font-weight: 700">IdP HA &amp; DR</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Treat the IdP as Tier-0 · multi-AZ · tested failover</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.5rem 0.7rem; margin-bottom: 0.45rem">
<div style="font-size: 0.82rem; color: #fde68a; font-weight: 700">Cert &amp; key rotation</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">X.509 / signing keys · dual-key overlap windows</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.5rem 0.7rem; margin-bottom: 0.45rem">
<div style="font-size: 0.82rem; color: #c7d2fe; font-weight: 700">Clock skew 30–60s</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">NTP everywhere · tolerate small assertion time drift</div>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 0.5rem 0.7rem">
<div style="font-size: 0.82rem; color: #fda4af; font-weight: 700">Sanitize diagnostics</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Never log raw SAML assertions, ID tokens, or PII</div>
</div>
</div>
<div>
<table class="sc-table" style="font-size: 0.74rem">
<thead>
<tr>
<th>Symptom</th>
<th>Likely cause</th>
<th>Fix</th>
</tr>
</thead>
<tbody>
<tr>
<td>ACS reject</td>
<td>URL mismatch</td>
<td>Align ACS / redirect</td>
</tr>
<tr>
<td>Signature fail</td>
<td>Expired cert</td>
<td>Rotate + dual publish</td>
</tr>
<tr>
<td>Not yet valid</td>
<td>Clock skew</td>
<td>NTP · ±60s window</td>
</tr>
<tr>
<td>Audience error</td>
<td>Wrong entityID</td>
<td>Match SP/RP id</td>
</tr>
</tbody>
</table>
</div>
</div>

<!--
<div dir="rtl">

بیشتر قطعی‌های ⁨SSO⁩ از رمزنگاری عجیب نیست—از ⁨Config Drift⁩ است. ⁨IdP⁩ را مثل سرویس ⁨Tier-0⁩ سخت کنید: در دسترس‌پذیری بالا، بازیابی فاجعه، و ⁨Failover⁩ تست‌شده. چرخش گواهی ⁨X.509⁩ و کلید امضا را با پنجره‌ی هم‌پوشانی دوکلیدی برنامه‌ریزی کنید تا تعویض بی‌توقف بماند.

انحراف ساعت را جدی بگیرید: تحمل ۳۰ تا ۶۰ ثانیه و ⁨NTP⁩ روی همه‌ی گره‌ها. برای مشاهده‌پذیری امن، هرگز ⁨Assertion⁩ خام ⁨SAML⁩، ⁨ID Token⁩، یا ⁨PII⁩ را در لاگ ننویسید—فقط شناسه‌ی همبستگی، کد خطا، و ⁨entityID⁩/⁨Client ID⁩. ماتریس شکست رایج: عدم تطابق ⁨ACS URL⁩، گواهی منقضی، ⁨Clock Skew⁩، و ⁨Audience⁩ غلط—هرکدام اصلاح فوری مشخص دارد.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Closing · Checklist</div>

# Summary &amp; Architectural Checklist

<div class="sc-lead">Decouple credentials. Localize sessions. Plan expiration harder than SLO.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.65rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.7rem 0.85rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-list pros" style="gap: 0.28rem">
<div class="item" style="font-size: 0.82rem; padding: 0.32rem 0.5rem 0.32rem 1.75rem !important">SSO decouples credentials at the IdP</div>
<div class="item" style="font-size: 0.82rem; padding: 0.32rem 0.5rem 0.32rem 1.75rem !important">Each app owns its local session + AuthZ</div>
<div class="item" style="font-size: 0.82rem; padding: 0.32rem 0.5rem 0.32rem 1.75rem !important">SAML for enterprise SaaS · OIDC for modern stacks</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.7rem 0.85rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-list" style="gap: 0.28rem">
<div class="item" style="font-size: 0.82rem; padding: 0.32rem 0.5rem 0.32rem 1.75rem !important">Design for session expiry — not perfect SLO</div>
<div class="item" style="font-size: 0.82rem; padding: 0.32rem 0.5rem 0.32rem 1.75rem !important">Decouple SCIM/JIT provisioning from AuthN</div>
</div>
</div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.3s; padding: 0.85rem 1.05rem; border-color: rgba(244,193,74,0.5); text-align: center">
<div style="font-size: 1rem; color: #fde68a; font-weight: 700; line-height: 1.45">
When an employee leaves today — how fast does every local app session and token actually die in your system?
</div>
</div>

<!--
<div dir="rtl">

جمع‌بندی اصول: ⁨SSO⁩ اعتبارنامه‌ها را در ⁨IdP⁩ جدا می‌کند؛ هر اپ سشن محلی و مجوز محلی خودش را دارد. ⁨SAML 2.0⁩ برای فدراسیون سازمانی و ⁨SaaS⁩ کلاسیک؛ ⁨OIDC⁩ برای استک وب/موبایل/⁨API⁩ مدرن. روی انقضای سشن و دفاع لایه‌ای بیشتر از پیام کامل ⁨SLO⁩ حساب کنید. ⁨SCIM⁩ و ⁨JIT⁩ را از احراز هویت جدا نگه دارید.

سؤال معماری پایانی: وقتی امروز یک کارمند سازمان را ترک می‌کند، سشن محلی و توکن‌های هر اپ در سیستم شما واقعاً با چه سرعتی می‌میرند؟ اگر جواب دقیق ندارید، همان‌جا را اول سخت کنید—تایم‌اوت، سقف مطلق، رویداد ابطال، و ⁨SCIM⁩ آفبورد. ممنون که تا پایان همراه بودید.

</div>
-->
