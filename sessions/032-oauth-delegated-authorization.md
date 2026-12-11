---
theme: default
title: OAuth 2.0 & Delegated Authorization
info: |
  OAuth 2.0 & Delegated Authorization: Modern Architecture, Flows, and Security Controls —
  System Design Fundamentals, Session 32.
  A Persian-narrated educational video covering credential-sharing anti-patterns,
  OAuth 2.0 vs OpenID Connect, OAuth 2.1 alignments, the four OAuth roles,
  Authorization Code Flow with PKCE, token taxonomy, grant types (modern vs deprecated),
  scopes vs application AuthZ, browser storage and the Backend-for-Frontend pattern,
  redirect URI / state / nonce defenses, and a production hardening checklist.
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
  ogTitle: OAuth 2.0 & Delegated Authorization
  ogDescription: Delegated Access Without Shared Credentials · OAuth 2.1 Standards · Secure Implementations
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 52%">
<div class="sc-kicker">System Design Foundations · Session 32</div>
<h1 style="font-size: 2.2rem; line-height: 1.05">OAuth 2.0 &amp;<br>Delegated Authorization</h1>
<div class="mt-3 text-base muted leading-snug">Delegated Access Without Shared Credentials · OAuth 2.1 Standards · Secure Implementations</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip teal" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">OAuth 2.1</span>
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">PKCE</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">OIDC</span>
<span class="sc-chip good" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">BFF</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 420 280" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="16" y="28" width="180" height="150" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
<path d="M106 52 L126 61 L126 84 Q126 104 106 118 Q86 104 86 84 L86 61 Z" fill="none" stroke="#99f6e4" stroke-width="2.4"/>
<rect x="98" y="78" width="16" height="14" rx="2" fill="none" stroke="#99f6e4" stroke-width="2"/>
<ScArrow :points="[[106,78],[106,72],[106,66],[112,66],[118,66],[118,72]]" color="#99f6e4" :width="2" flow />
<text x="106" y="142" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">User Password</text>
<text x="106" y="162" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">stays with the owner</text>
</g>
<g class="sc-in" style="--d:.22s">
<text x="210" y="108" text-anchor="middle" fill="#93a6bd" style="font-size: 22px" font-weight="700">vs</text>
</g>
<g class="sc-in" style="--d:.32s">
<rect x="224" y="28" width="180" height="150" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<circle cx="314" cy="78" r="22" fill="none" stroke="#fde68a" stroke-width="2.4"/>
<ScArrow :points="[[314,68],[314,88],[304,78],[324,78]]" color="#fde68a" :width="2.4" />
<rect x="332" y="74" width="28" height="8" rx="2" fill="#fde68a"/>
<text x="314" y="142" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Scoped Key</text>
<text x="314" y="162" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">delegated to Client</text>
</g>
<g class="sc-in" style="--d:.48s">
<rect x="40" y="208" width="340" height="48" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="210" y="238" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="600">Delegation ≠ sharing credentials · Access ≠ identity</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام، خوش اومدید. این جلسه‌ی سی‌ودوم ⁨System Design Foundations⁩ه. امروز می‌ریم سراغ ⁨OAuth 2.0⁩ و ⁨Delegated Authorization⁩. یعنی معماری مدرن، جریان‌ها، و کنترل‌های امنیتی.

خب ببینید، کل ایده‌ی ⁨OAuth 2.0⁩ اینه که یه اپ ثالث بتونه به ⁨API⁩ شما دسترسی محدود بگیره، بدون این‌که رمز کاربر رو ببینه یا نگه داره. رمز پیش خود کاربر می‌مونه. به کلاینت فقط یه کلید محدود می‌دیم که هر وقت خواستید باطلش کنید. این تفویض دسترسیه، نه این‌که اعتبارنامه رو با هم شریک بشیم.

یه مرز رو از همین اول یادتون باشه. ⁨OAuth 2.0⁩ درباره‌ی دسترسی به ⁨API⁩ه. ⁨OpenID Connect⁩ لایه‌ی هویت و لاگینه که روی همون چارچوب می‌شینه. تو این دوازده تا پونزده دقیقه با هم می‌ریم سراغ نقش‌ها، جریان ⁨Authorization Code⁩ با ⁨PKCE⁩، توکن‌ها، ⁨Grant⁩های مدرن و منسوخ، ⁨Scope⁩ در برابر مجوز داخلی، الگوی ⁨Backend-for-Frontend⁩، و چک‌لیست سخت‌کاری پروداکشن.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Problem · Credential Sharing</div>

# The Credential Anti-Pattern: Why OAuth Was Invented

<div class="sc-lead">Passwords were never meant to be shared with third-party apps.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.7rem">
<div class="sc-card bad sc-in" style="--d:.08s; padding: 0.75rem 0.9rem">
<div class="sc-chip bad" style="font-size: 0.68rem; padding: 0.06rem 0.45rem">Unsafe · Password Sharing</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem; color: #fecaca">Old model</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.4">User hands master username/password to a third-party app.</div>
<div class="mt-2 flex flex-wrap gap-1.5">
<span class="sc-chip bad" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Unbounded access</span>
<span class="sc-chip bad" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Password stored</span>
<span class="sc-chip bad" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Revocation breaks all</span>
<span class="sc-chip bad" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">MFA impossible</span>
</div>
</div>
<div class="sc-card good sc-in" style="--d:.18s; padding: 0.75rem 0.9rem">
<div class="sc-chip good" style="font-size: 0.68rem; padding: 0.06rem 0.45rem">Safe · Delegated Token Access</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem; color: #a7f3d0">OAuth solution</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.4">Tri-party separation keeps credentials off the client path.</div>
<div class="mt-2 flex flex-wrap gap-1.5">
<span class="sc-chip good" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">User consent</span>
<span class="sc-chip good" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">AS issues tokens</span>
<span class="sc-chip good" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">API enforces</span>
</div>
</div>
</div>

<svg viewBox="0 0 920 88" class="sc-svg mt-2">
<g class="sc-in" style="--d:.3s">
<rect x="20" y="12" width="270" height="64" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.5" />
<text x="155" y="40" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">✗ Password → App</text>
<text x="155" y="60" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">master keys leave the user</text>
</g>
<g class="sc-in" style="--d:.38s">
<ScArrow :x1="310" :y1="44" :x2="360" :y2="44" color="#93a6bd" :width="2" />
</g>
<g class="sc-in" style="--d:.46s">
<rect x="380" y="12" width="520" height="64" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.5" />
<text x="640" y="40" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">✓ Consent → Token → API</text>
<text x="640" y="60" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">scoped · revocable · MFA-friendly</text>
</g>
</svg>

<!--
<div dir="rtl">

قبل از ⁨OAuth⁩ یه الگوی خطرناک خیلی رایج بود. اپ ثالث از کاربر می‌خواست نام کاربری و رمز اصلی سرویس رو بده تا به تقویم، ایمیل یا مخزن دسترسی پیدا کنه. نتیجه‌ش بد بود. دسترسی نامحدود. رمز ناامن ذخیره می‌شد. ابطال تقریباً شدنی نبود، مگر این‌که رمز رو عوض کنید، که اون‌وقت همه‌ی یکپارچگی‌ها می‌شکست. و ⁨MFA⁩ عملاً بی‌اثر می‌شد، چون رمز رو به اپ داده بودید.

⁨OAuth⁩ این رو با جدا کردن سه طرف حل می‌کنه. کاربر رضایت می‌ده. ⁨Authorization Server⁩ توکن صادر می‌کنه. ⁨Resource Server⁩، همون ⁨API⁩، دسترسی رو اعمال می‌کنه. رمز هیچ‌وقت سمت کلاینت ثالث نمی‌ره. حالا ببینیم ⁨OAuth⁩ دقیقاً چی کار می‌کنه و چی کار نمی‌کنه، مخصوصاً در برابر ⁨OpenID Connect⁩.

</div>
-->

---
layout: default
class: sc
section: OAuth vs OIDC
---

<div class="sc-kicker">Boundaries · Delegation vs Identity</div>

# OAuth 2.0 vs. OpenID Connect (OIDC): Access vs. Identity

<div class="sc-lead">OAuth delegates API access. OIDC proves who the user is.</div>

<table class="sc-table mt-1" style="font-size: 0.92rem">
<thead>
<tr>
<th style="width: 22%"></th>
<th class="up" style="width: 39%">OAuth 2.0</th>
<th class="out" style="width: 39%">OpenID Connect</th>
</tr>
</thead>
<tbody>
<tr>
<td>Purpose</td>
<td class="up">Delegation</td>
<td class="out">Authentication</td>
</tr>
<tr>
<td>Focus</td>
<td>API Access</td>
<td>User Identity</td>
</tr>
<tr>
<td>Primary token</td>
<td>Access Token</td>
<td>ID Token</td>
</tr>
<tr>
<td>Core question</td>
<td>“What can the app do?”</td>
<td>“Who is the user?”</td>
</tr>
</tbody>
</table>

<div class="sc-card sc-in mt-2" style="--d:.2s; padding: 0.7rem 1rem; border-color: rgba(165,180,252,0.45)">
<div class="flex items-center justify-center gap-3" style="flex-wrap: wrap">
<span class="sc-chip" style="font-size: 0.75rem; padding: 0.1rem 0.55rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">OIDC Identity Layer</span>
<span style="color:#93a6bd; font-size: 1.1rem">↓ sits on</span>
<span class="sc-chip teal" style="font-size: 0.75rem; padding: 0.1rem 0.55rem">OAuth 2.0 Framework</span>
</div>
<div class="mt-2 text-center" style="font-size: 0.82rem; color: #93a6bd">“Sign in with Google” is typically OIDC. Calendar/API access is OAuth delegation.</div>
</div>

<!--
<div dir="rtl">

یه چیزی که خیلی‌ها قاطی می‌کنن اینه که «ورود با گوگل» رو همون ⁨OAuth⁩ صرف بدونن. در عمل، ⁨Sign in with Google⁩ معمولاً ⁨OpenID Connect⁩ه. یعنی لایه‌ی هویت که روی چارچوب ⁨OAuth 2.0⁩ می‌شینه. خود ⁨OAuth 2.0⁩ درباره‌ی تفویض دسترسی به ⁨API⁩ه. ⁨OIDC⁩ هویت کاربر رو اثبات می‌کنه.

جدول رو یادتون باشه. ⁨OAuth⁩ می‌پرسه اپ چه کار‌هایی می‌تونه بکنه و ⁨Access Token⁩ می‌ده. ⁨OIDC⁩ می‌پرسه کاربر کیه و ⁨ID Token⁩ می‌ده. ⁨Access Token⁩ برای ⁨API⁩ه. ⁨ID Token⁩ برای خود کلاینته تا پروفایل هویت رو بفهمه. این رو به‌عنوان اعتبار دسترسی برای صدا زدن ⁨API⁩ نفرستید. لایه‌بندی رو فراموش نکنید. هویت روی تفویض ساخته می‌شه، جاش رو نمی‌گیره.

</div>
-->

---
layout: default
class: sc
section: Roles
---

<div class="sc-kicker">Architecture · Four Actors</div>

# The Four Core OAuth Roles

<div class="sc-lead">Every OAuth flow is a conversation among these four trust boundaries.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.65rem 0.8rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">1 · Resource Owner</div>
<div class="sc-card-title mt-1" style="font-size: 1.05rem; color: #99f6e4">User</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem">Owns the data and grants consent.</div>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.65rem 0.8rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">2 · Client</div>
<div class="sc-card-title mt-1" style="font-size: 1.05rem; color: #fde68a">App</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem">Web · SPA · Mobile · CLI — any consumer of the API.</div>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 0.65rem 0.8rem; border-color: rgba(165,180,252,0.45)">
<div class="sc-chip" style="font-size: 0.65rem; padding: 0.05rem 0.4rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">3 · Authorization Server</div>
<div class="sc-card-title mt-1" style="font-size: 1.05rem; color: #c7d2fe">Identity Provider</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem">Authenticates the user and issues tokens.</div>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding: 0.65rem 0.8rem; border-color: rgba(251,113,133,0.35)">
<div class="sc-chip bad" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">4 · Resource Server</div>
<div class="sc-card-title mt-1" style="font-size: 1.05rem; color: #fda4af">API</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem">Hosts protected data and enforces token scopes.</div>
</div>
</div>

<svg viewBox="0 0 920 100" class="sc-svg mt-2">
<g class="sc-in" style="--d:.32s">
<rect x="20" y="18" width="160" height="56" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.5" />
<text x="100" y="52" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Owner</text>
<ScArrow :x1="190" :y1="46" :x2="230" :y2="46" color="#93a6bd" :width="1.8" />
<rect x="250" y="18" width="160" height="56" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.5" />
<text x="330" y="52" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Client</text>
<ScArrow :x1="420" :y1="46" :x2="460" :y2="46" color="#93a6bd" :width="1.8" />
<rect x="480" y="18" width="190" height="56" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="575" y="52" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">Auth Server</text>
<ScArrow :x1="680" :y1="46" :x2="720" :y2="46" color="#93a6bd" :width="1.8" />
<rect x="740" y="18" width="160" height="56" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.5" />
<text x="820" y="52" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="800">API</text>
</g>
</svg>

<!--
<div dir="rtl">

چهار تا نقش رو مثل مرز اعتماد ببینید. ⁨Resource Owner⁩ همون کاربره. داده مال اونه و رضایت می‌ده. ⁨Client⁩ توی اصطلاح ⁨OAuth⁩ یعنی هر نرم‌افزاری که ⁨API⁩ رو مصرف می‌کنه. وب سمت سرور، ⁨SPA⁩، موبایل، ⁨CLI⁩، یا حتی یه دیمون بک‌اند. این‌جا کلاینت لزوماً مرورگر نیست.

⁨Authorization Server⁩، همون ⁨Identity Provider⁩، کاربر رو احراز هویت می‌کنه و توکن صادر می‌کنه. ⁨Resource Server⁩ اون ⁨API⁩ایه که داده‌ی محافظت‌شده رو نگه می‌داره و ⁨Scope⁩ توکن رو اعمال می‌کنه. همه‌ی جریان‌های ⁨OAuth⁩ یه مکالمه بین همین چهار تا مرزن. حالا استاندارد مدرن برای این مکالمه چیه؟

</div>
-->

---
layout: default
class: sc
section: Auth Code + PKCE
---

<div class="sc-kicker">Flow · Modern Default</div>

# Authorization Code Flow with PKCE: The Modern Standard

<div class="sc-lead">OAuth 2.1 default for confidential and public user-facing clients.</div>

<svg viewBox="0 0 920 248" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="30" y="8" width="130" height="36" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="1.4" />
<text x="95" y="31" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">Browser</text>
<rect x="200" y="8" width="130" height="36" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="1.4" />
<text x="265" y="31" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">Client</text>
<rect x="400" y="8" width="190" height="36" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.4" />
<text x="495" y="31" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="800">Authorization Server</text>
<rect x="660" y="8" width="170" height="36" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="1.4" />
<text x="745" y="31" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="800">Resource Server</text>
</g>

<!-- phase labels -->
<g class="sc-in" style="--d:.12s">
<text x="20" y="78" fill="#93a6bd" style="font-size: 11px" font-weight="700">1 Auth Req</text>
<ScArrow :x1="95" :y1="58" :x2="95" :y2="68" color="#5eead4" :width="1.5" flow />
<ScArrow :x1="95" :y1="68" :x2="265" :y2="68" color="#5eead4" :width="1.8" flow />
<ScArrow :x1="265" :y1="68" :x2="495" :y2="68" color="#5eead4" :width="1.8" flow />
</g>
<g class="sc-in" style="--d:.18s">
<text x="20" y="112" fill="#93a6bd" style="font-size: 11px" font-weight="700">2 Consent</text>
<rect x="420" y="96" width="150" height="26" rx="8" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" stroke-width="1.2" />
<text x="495" y="114" text-anchor="middle" fill="#c7d2fe" style="font-size: 11px" font-weight="700">User approves</text>
</g>
<g class="sc-in" style="--d:.24s">
<text x="20" y="152" fill="#93a6bd" style="font-size: 11px" font-weight="700">3 Code</text>
<ScArrow :x1="495" :y1="128" :x2="265" :y2="128" color="#f4c14a" :width="1.8" flow />
<ScArrow :x1="265" :y1="128" :x2="95" :y2="128" color="#f4c14a" :width="1.8" flow />
<text x="300" y="146" fill="#fde68a" style="font-size: 11px" font-weight="700">auth code + state</text>
</g>
<g class="sc-in" style="--d:.3s">
<text x="20" y="188" fill="#93a6bd" style="font-size: 11px" font-weight="700">4 Token</text>
<ScArrow :x1="265" :y1="158" :x2="495" :y2="158" color="#34d399" :width="2" flow />
<text x="360" y="182" fill="#a7f3d0" style="font-size: 11px" font-weight="700">code + code_verifier</text>
</g>
<g class="sc-in" style="--d:.36s">
<text x="20" y="228" fill="#93a6bd" style="font-size: 11px" font-weight="700">5 API</text>
<ScArrow :x1="265" :y1="198" :x2="745" :y2="198" color="#fb7185" :width="2" />
<text x="520" y="222" fill="#fda4af" style="font-size: 11px" font-weight="700">Bearer Access Token</text>
</g>
</svg>

<!--
<div dir="rtl">

توی ⁨OAuth 2.1⁩، جریان پیش‌فرض برای کلاینت‌های کاربرمحور، چه محرمانه چه عمومی، ⁨Authorization Code⁩ با ⁨PKCE⁩ه. پنج فاز رو دنبال کنید. اول درخواست احراز هویت با ⁨code_challenge⁩. بعد رضایت کاربر توی سرور مجوز. بعد برگشت ⁨Authorization Code⁩ همراه با ⁨state⁩. بعد مبادله‌ی کد با ⁨code_verifier⁩ برای گرفتن توکن. و آخرش صدا زدن ⁨API⁩ با ⁨Access Token⁩.

چرا این جریان استاندارد جهانی شد؟ چون کد کوتاه‌عمر رو از کانال فرانت جدا می‌کنه. و با ⁨PKCE⁩، حتی اگه کد توی ⁨Redirect⁩ دزدیده بشه، بدون ⁨Verifier⁩ بی‌ارزشه. همین الگو برای وب محرمانه، ⁨SPA⁩ و موبایل یکسانه. فقط مرز نگهداری سکرت فرق می‌کنه. حالا بریم داخل ⁨PKCE⁩ رو باز کنیم.

</div>
-->

---
layout: default
class: sc
section: PKCE
---

<div class="sc-kicker">Cryptography · Proof Key for Code Exchange</div>

# Inside PKCE: How Cryptographic Binding Blocks Code Theft

<div class="sc-lead">An intercepted authorization code is useless without the verifier.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.55rem 0.75rem">
<div class="sc-chip teal" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Client generates</div>
<div class="mt-2" style="font-family: var(--slidev-font-mono); font-size: 0.78rem; color: #99f6e4; line-height: 1.45">
<div>code_verifier = random</div>
<div v-click>code_challenge = BASE64URL(SHA256(verifier))</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.55rem 0.75rem">
<div class="sc-chip gold" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Step 1 · Auth request</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.35">Send <code>code_challenge</code> (+ method S256) to the Authorization Server.</div>
</div>
</div>

<div class="sc-grid-3 mt-2" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.2s; padding: 0.55rem 0.65rem" v-click>
<div class="sc-chip" style="font-size: 0.62rem; padding: 0.04rem 0.35rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">Step 3 · Code return</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">AS returns auth code. Attacker may intercept — still incomplete.</div>
</div>
<div class="sc-card sc-in" style="--d:.08s; padding: 0.55rem 0.65rem" v-click>
<div class="sc-chip good" style="font-size: 0.62rem; padding: 0.04rem 0.35rem">Step 4 · Exchange</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Client presents <code>code</code> + original <code>code_verifier</code>.</div>
</div>
<div class="sc-card good sc-in" style="--d:.08s; padding: 0.55rem 0.65rem" v-click>
<div class="sc-chip good" style="font-size: 0.62rem; padding: 0.04rem 0.35rem">AS verifies</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem">Hash(verifier) must match stored challenge — else reject.</div>
</div>
</div>

<div class="sc-card bad sc-in mt-2" style="--d:.1s; padding: 0.55rem 0.85rem; text-align: center" v-click>
<div style="font-size: 0.9rem; color: #fecaca; font-weight: 700">Stolen code alone cannot mint tokens</div>
</div>

<!--
<div dir="rtl">

⁨PKCE⁩، یعنی ⁨Proof Key for Code Exchange⁩، حمله‌ی رهگیری ⁨Authorization Code⁩ رو خنثی می‌کنه. مخصوصاً روی موبایل، ⁨SPA⁩ و ⁨Callback⁩های ⁨Redirect⁩. کلاینت یه ⁨code_verifier⁩ تصادفی می‌سازه. ⁨code_challenge⁩ رو با ⁨BASE64URL(SHA256(verifier))⁩ حساب می‌کنه. توی گام اول فقط ⁨Challenge⁩ رو می‌فرسته.

سرور مجوز کد رو برمی‌گردونه. حتی اگه مهاجم کد رو از ⁨Redirect URI⁩ بدزده، بدون ⁨Verifier⁩ نمی‌تونه توکن بگیره. توی گام چهارم کلاینت قانونی کد به‌علاوه‌ی ⁨Verifier⁩ رو می‌ده. سرور هش رو با ⁨Challenge⁩ ذخیره‌شده مقایسه می‌کنه. توی ⁨OAuth 2.1⁩، ⁨PKCE⁩ برای همه‌ی جریان‌های ⁨Authorization Code⁩ کاربرمحور اجباریه، حتی کلاینت‌های محرمانه‌ی وب. روش پیشنهادی ⁨S256⁩ه.

</div>
-->

---
layout: default
class: sc
section: Clients
---

<div class="sc-kicker">Topology · Client Classification</div>

# Client Topography: Confidential vs. Public Clients

<div class="sc-lead">If the environment can be inspected, it cannot hold a static secret.</div>

<table class="sc-table mt-1" style="font-size: 0.88rem">
<thead>
<tr>
<th style="width: 24%"></th>
<th class="up" style="width: 38%">Confidential Client</th>
<th class="out" style="width: 38%">Public Client</th>
</tr>
</thead>
<tbody>
<tr>
<td>Where it runs</td>
<td class="up">Server-side app with secure backend</td>
<td class="out">SPA · Mobile · CLI</td>
</tr>
<tr>
<td>Can hold secrets?</td>
<td>Yes — protected server boundary</td>
<td>No — binary/source is exposed</td>
</tr>
<tr>
<td>Auth to AS</td>
<td><code>client_secret</code> + PKCE</td>
<td>PKCE + strict redirect URI validation</td>
</tr>
<tr>
<td>Threat model</td>
<td>Protect server credentials &amp; tokens</td>
<td>Assume reverse-engineering &amp; XSS</td>
</tr>
</tbody>
</table>

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div class="sc-card good sc-in" style="--d:.2s; padding: 0.6rem 0.8rem">
<div class="sc-chip good" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Safe server boundary</div>
<div class="sc-card-sub mt-1" style="font-size: 0.8rem">Secrets stay off devices and browsers. Still use PKCE.</div>
</div>
<div class="sc-card bad sc-in" style="--d:.28s; padding: 0.6rem 0.8rem">
<div class="sc-chip bad" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Exposed client environment</div>
<div class="sc-card-sub mt-1" style="font-size: 0.8rem">Never embed a static <code>client_secret</code> in SPA or mobile apps.</div>
</div>
</div>

<!--
<div dir="rtl">

فرق ⁨Confidential⁩ و ⁨Public Client⁩ پایه‌ی طراحی امنه. کلاینت محرمانه روی بک‌اند امن اجرا می‌شه و می‌تونه ⁨client_secret⁩ نگه داره. ولی توی هم‌ترازی مدرن ⁨OAuth 2.1⁩ بازم ⁨PKCE⁩ رو اعمال می‌کنه. کلاینت عمومی، یعنی ⁨SPA⁩، موبایل، ⁨CLI⁩، نمی‌تونه سکرت استاتیک رو قایم کنه. باینری و سورس قابل استخراجن.

پس برای عمومی‌ها: ⁨PKCE⁩ به‌علاوه‌ی اعتبارسنجی سخت ⁨Redirect URI⁩. هیچ‌وقت ⁨client_secret⁩ رو داخل اپ موبایل یا جاوااسکریپت مرورگر جاسازی نکنید. اون سکرت دیگه سکرت نیست. مدل تهدید فرق می‌کنه. توی سرور از نشت لاگ و دسترسی زیرساخت می‌ترسید. توی کلاینت عمومی از مهندسی معکوس و ⁨XSS⁩. حالا بریم سراغ خود توکن‌ها.

</div>
-->

---
layout: default
class: sc
section: Tokens
---

<div class="sc-kicker">Taxonomy · Three Token Types</div>

# Token Taxonomy: Access, Refresh, and ID Tokens

<div class="sc-lead">Different destinations. Different lifetimes. Different handling rules.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.65rem 0.75rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Access Token</div>
<div class="sc-card-title mt-2" style="font-size: 1rem; color: #99f6e4">API bearer</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.35">Short-lived · 5–60m · scoped · presented to Resource Servers.</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.65rem 0.75rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Refresh Token</div>
<div class="sc-card-title mt-2" style="font-size: 1rem; color: #fde68a">Renewal</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.35">Days/weeks · Auth Server only · rotate on use · never send to APIs.</div>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding: 0.65rem 0.75rem; border-color: rgba(165,180,252,0.45)">
<div class="sc-chip" style="font-size: 0.65rem; padding: 0.05rem 0.4rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">ID Token · OIDC</div>
<div class="sc-card-title mt-2" style="font-size: 1rem; color: #c7d2fe">Identity profile</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.35">Short-lived signed JWT for the client · never an API credential.</div>
</div>
</div>

<svg viewBox="0 0 920 95" class="sc-svg mt-2">
<g class="sc-in" style="--d:.32s">
<rect x="20" y="14" width="280" height="66" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.4" />
<text x="160" y="42" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">→ Resource Server</text>
<text x="160" y="64" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">call APIs with Access Token</text>
</g>
<g class="sc-in" style="--d:.4s">
<rect x="320" y="14" width="280" height="66" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.4" />
<text x="460" y="42" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">→ Authorization Server</text>
<text x="460" y="64" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">refresh &amp; rotate only at AS</text>
</g>
<g class="sc-in" style="--d:.48s">
<rect x="620" y="14" width="280" height="66" rx="12" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.4" />
<text x="760" y="42" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">→ Client app only</text>
<text x="760" y="64" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">read identity · do not call APIs</text>
</g>
</svg>

<!--
<div dir="rtl">

سه تا توکن، سه تا مقصد. ⁨Access Token⁩ اعتبار کوتاه‌عمره، محدود به ⁨Scope⁩، برای ⁨API⁩. معمولاً پنج تا شصت دقیقه. ⁨Refresh Token⁩ فقط پیش ⁨Authorization Server⁩ برای تمدید استفاده می‌شه. عمرش طولانی‌تره و باید هر بار که استفاده می‌شه بچرخه، تا سرقت تک‌بار مصرف محدود بشه. ⁨ID Token⁩ توی ⁨OIDC⁩ پروفایل هویت امضا‌شده برای خود کلاینته.

یه خط رو رد نکنید. ⁨ID Token⁩ رو هیچ‌وقت به‌عنوان اعتبار دسترسی ⁨API⁩ نفرستید. ⁨Refresh Token⁩ رو به ⁨Resource Server⁩ ندید. نقش‌ها رو قاطی نکنید. بیشتر نشت‌ها از جابه‌جا شدن همین مرز‌ها شروع می‌شه. بعد از توکن‌ها، طیف ⁨Grant Type⁩ها رو ببینیم. چی رو بپذیریم و چی رو ول کنیم.

</div>
-->

---
layout: default
class: sc
section: Grants
---

<div class="sc-kicker">Grants · Adopt vs Avoid</div>

# The Grant Type Spectrum: Modern vs. Deprecated

<div class="sc-lead">OAuth 2.1 keeps a short allowlist. Implicit and ROPC are out.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.65rem">
<div>
<div class="sc-chip good" style="font-size: 0.68rem; padding: 0.06rem 0.45rem; margin-bottom: 0.45rem">Adopt · Modern</div>
<div class="sc-grid-2" style="gap: 0.45rem">
<div class="sc-card good sc-in" style="--d:.08s; padding: 0.55rem 0.65rem">
<div style="font-size: 0.82rem; color: #a7f3d0; font-weight: 700">Auth Code + PKCE</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Universal user-facing default</div>
</div>
<div class="sc-card good sc-in" style="--d:.12s; padding: 0.55rem 0.65rem">
<div style="font-size: 0.82rem; color: #a7f3d0; font-weight: 700">Client Credentials</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Machine-to-machine · no user</div>
</div>
<div class="sc-card good sc-in" style="--d:.16s; padding: 0.55rem 0.65rem">
<div style="font-size: 0.82rem; color: #a7f3d0; font-weight: 700">Device Authorization</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">TV · console · constrained CLI</div>
</div>
<div class="sc-card good sc-in" style="--d:.2s; padding: 0.55rem 0.65rem">
<div style="font-size: 0.82rem; color: #a7f3d0; font-weight: 700">Refresh Token</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Renewal with rotation</div>
</div>
</div>
</div>
<div>
<div class="sc-chip bad" style="font-size: 0.68rem; padding: 0.06rem 0.45rem; margin-bottom: 0.45rem">Avoid · Deprecated</div>
<div class="sc-grid-2" style="gap: 0.45rem">
<div class="sc-card bad sc-in" style="--d:.24s; padding: 0.55rem 0.65rem">
<div style="font-size: 0.82rem; color: #fecaca; font-weight: 700">Implicit Grant</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Tokens leak via URL fragments</div>
</div>
<div class="sc-card bad sc-in" style="--d:.28s; padding: 0.55rem 0.65rem">
<div style="font-size: 0.82rem; color: #fecaca; font-weight: 700">ROPC</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Password Credentials · credential exposure</div>
</div>
</div>
<div class="sc-card bad sc-in mt-2" style="--d:.34s; padding: 0.55rem 0.75rem">
<div class="sc-card-sub" style="font-size: 0.78rem; line-height: 1.4">Implicit puts tokens in the browser URL. ROPC teaches apps to collect passwords — both break the delegation model OAuth exists to protect.</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

طیف ⁨Grant⁩ رو ساده نگه دارید. اینا رو بپذیرید. ⁨Authorization Code + PKCE⁩ برای کاربر. ⁨Client Credentials⁩ برای ماشین‌به‌ماشین، وقتی کاربری در کار نیست. ⁨Device Authorization⁩ برای تلویزیون و کنسول و ⁨CLI⁩های محدود. و ⁨Refresh Token⁩ با چرخش برای تمدید.

اینا رو ول کنید. ⁨Implicit Grant⁩ توکن رو توی ⁨URL Fragment⁩ می‌ریزه و نشت می‌ده. ⁨Resource Owner Password Credentials⁩، یا همون ⁨ROPC⁩، دوباره اپ رو به جمع کردن رمز عادت می‌ده. دقیقاً همون ضدالگویی که ⁨OAuth⁩ برای از بین بردنش ساخته شد. ⁨OAuth 2.1⁩ هر دو رو از طراحی مدرن حذف می‌کنه. اگه ⁨Grant⁩ اشتباه انتخاب کنید، بقیه‌ی سخت‌کاری بی‌اثر می‌شه. حالا مرز ⁨Scope⁩ با مجوز داخلی اپلیکیشن.

</div>
-->

---
layout: default
class: sc
section: Scopes vs AuthZ
---

<div class="sc-kicker">Authorization · Two Layers</div>

# Scopes vs. Application Authorization

<div class="sc-lead">Scopes bound what the client may ask for — not whether the user owns the data.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.65rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.7rem 0.85rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Scope boundary</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem; color: #fde68a">Delegated capability</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.4"><code>read:calendar</code> · <code>repo:write</code> — what the <b>app</b> is allowed to attempt.</div>
<div class="mt-3" style="font-family: var(--slidev-font-mono); font-size: 0.72rem; color: #99f6e4; line-height: 1.45; background: rgba(7,16,24,0.55); padding: 0.55rem 0.65rem; border-radius: 10px">
token.hasScope("repo:write")
</div>
<div class="sc-card-sub mt-2" style="font-size: 0.72rem">Gateway / token gate</div>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 0.7rem 0.85rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Application AuthZ</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem; color: #99f6e4">Resource ownership</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.4">Does <b>this user</b> own or may write <b>this</b> repo?</div>
<div class="mt-3" style="font-family: var(--slidev-font-mono); font-size: 0.72rem; color: #fde68a; line-height: 1.45; background: rgba(7,16,24,0.55); padding: 0.55rem 0.65rem; border-radius: 10px">
user.canWriteToRepo(repoId)
</div>
<div class="sc-card-sub mt-2" style="font-size: 0.72rem">Domain service check</div>
</div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.3s; padding: 0.6rem 0.9rem; text-align: center; border-color: rgba(251,113,133,0.35)">
<div style="font-size: 0.9rem; color: #fda4af; font-weight: 700">Scope ≠ ownership. Both checks are required.</div>
</div>

<!--
<div dir="rtl">

⁨Scope⁩ مرز قابلیت تفویض‌شده‌ست، نه جایگزین ⁨Authorization⁩ داخلی اپلیکیشن. وقتی توکن ⁨repo:write⁩ داره، یعنی کلاینت اجازه داره عملیات نوشتن مخزن رو درخواست کنه. معنیش این نیست که کاربر مالک هر مخزنی توی سیستم باشه.

توی درگاه، ⁨token.hasScope("repo:write")⁩ کافیه تا بفهمید کلاینت از محدوده‌ی رضایت خارج نشده. ولی سرویس دامنه باید جداگانه ⁨user.canWriteToRepo(repoId)⁩ رو چک کنه. یکی بدون اون یکی، یا به نشت بین‌کاربری می‌رسه، یا به قفل بیش از حد. ⁨OAuth scopes⁩ حد درخواست کلاینتن. مالکیت و سیاست کسب‌وکار همچنان کار خودتونه. حالا ذخیره‌ی توکن توی مرورگر و الگوی ⁨BFF⁩.

</div>
-->

---
layout: default
class: sc
section: BFF
---

<div class="sc-kicker">Browser · Storage Architecture</div>

# Browser Token Storage &amp; The BFF Pattern

<div class="sc-lead">Keep refresh and access tokens off the JavaScript attack surface.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.5rem">
<div class="sc-card bad sc-in" style="--d:.08s; padding: 0.6rem 0.7rem">
<div class="sc-chip bad" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">localStorage</div>
<div class="sc-card-title mt-2" style="font-size: 0.95rem; color: #fecaca">XSS theft</div>
<div class="sc-card-sub mt-1" style="font-size: 0.75rem; line-height: 1.35">Any script can read tokens. High refresh-token risk in SPAs.</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.6rem 0.7rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">HttpOnly Cookie</div>
<div class="sc-card-title mt-2" style="font-size: 0.95rem; color: #fde68a">CSRF trade-off</div>
<div class="sc-card-sub mt-1" style="font-size: 0.75rem; line-height: 1.35">Not readable by JS, but sent automatically — needs CSRF defenses.</div>
</div>
<div class="sc-card good sc-in" style="--d:.2s; padding: 0.6rem 0.7rem">
<div class="sc-chip good" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Backend-for-Frontend</div>
<div class="sc-card-title mt-2" style="font-size: 0.95rem; color: #a7f3d0">Best for web</div>
<div class="sc-card-sub mt-1" style="font-size: 0.75rem; line-height: 1.35">Tokens stay server-side; browser holds only a session cookie.</div>
</div>
</div>

<svg viewBox="0 0 920 105" class="sc-svg mt-2">
<g class="sc-in" style="--d:.3s">
<rect x="40" y="18" width="200" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.5" />
<text x="140" y="48" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Browser</text>
<text x="140" y="70" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">Session Cookie only</text>
<ScArrow :x1="250" :y1="53" :x2="300" :y2="53" color="#5eead4" :width="2" flow />
<rect x="320" y="18" width="240" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.5" />
<text x="440" y="48" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">BFF</text>
<text x="440" y="70" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">holds Access + Refresh</text>
<ScArrow :x1="570" :y1="53" :x2="620" :y2="53" color="#f4c14a" :width="2" flow />
<rect x="640" y="18" width="240" height="70" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.5" />
<text x="760" y="48" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="800">APIs</text>
<text x="760" y="70" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">Bearer from BFF</text>
</g>
</svg>

<!--
<div dir="rtl">

ذخیره‌ی ⁨Refresh Token⁩ توی ⁨SPA⁩ خطرناکه. ⁨localStorage⁩ در برابر ⁨XSS⁩ بی‌دفاعه. هر اسکریپت تزریقی توکن رو می‌خونه. ⁨HttpOnly Cookie⁩ جلوی خوندن جاوااسکریپت رو می‌گیره، ولی خودکار ارسال می‌شه و ریسک ⁨CSRF⁩ می‌اره. اون رو باید جداگانه مهار کنید.

امن‌ترین معماری وب معمولاً ⁨Backend-for-Frontend⁩ه. مرورگر فقط ⁨Session Cookie⁩ داره. ⁨BFF⁩ توکن‌های ⁨Access⁩ و ⁨Refresh⁩ رو سمت سرور نگه می‌داره و ⁨API⁩ها رو صدا می‌زنه. سطح حمله‌ی مرورگر از توکن‌های بلندعمر خالی می‌شه. برای اپ‌های وب جدی، ⁨BFF⁩ رو پیش‌فرض طراحی بدونید، نه یه گزینه‌ی لوکس. حالا سه‌گانه‌ی امنیتی ⁨Redirect⁩، ⁨state⁩ و ⁨nonce⁩.

</div>
-->

---
layout: default
class: sc
section: Security Trio
---

<div class="sc-kicker">Defenses · Redirect · State · Nonce</div>

# Redirect URIs, State, and Nonce: The Core Security Trio

<div class="sc-lead">Three different attacks. Three precise countermeasures. Do not conflate them.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.65rem 0.75rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">1 · Redirect URI</div>
<div class="sc-card-title mt-2" style="font-size: 0.98rem; color: #99f6e4">Exact match</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.35">No wildcards. Prevents authorization code leaks to attacker-controlled callbacks.</div>
<div class="mt-3 sc-chip bad" style="font-size: 0.62rem; padding: 0.04rem 0.35rem">Attack: open redirect / code theft</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.65rem 0.75rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">2 · state</div>
<div class="sc-card-title mt-2" style="font-size: 0.98rem; color: #fde68a">CSRF / session fix</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.35">Binds the redirect response to the browser session that started the flow.</div>
<div class="mt-3 sc-chip bad" style="font-size: 0.62rem; padding: 0.04rem 0.35rem">Attack: login CSRF / injection</div>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding: 0.65rem 0.75rem; border-color: rgba(165,180,252,0.45)">
<div class="sc-chip" style="font-size: 0.65rem; padding: 0.05rem 0.4rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">3 · nonce</div>
<div class="sc-card-title mt-2" style="font-size: 0.98rem; color: #c7d2fe">OIDC replay</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.35">Embedded in the ID Token so a captured identity assertion cannot be replayed.</div>
<div class="mt-3 sc-chip bad" style="font-size: 0.62rem; padding: 0.04rem 0.35rem">Attack: ID Token replay</div>
</div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.34s; padding: 0.55rem 0.9rem; text-align: center">
<div style="font-size: 0.88rem; color: #d5e0ee; font-weight: 600"><code>state</code> protects the redirect session · <code>nonce</code> protects the ID Token</div>
</div>

<!--
<div dir="rtl">

این سه تا دفاع رو قاطی نکنید. اول، تطبیق دقیق ⁨Redirect URI⁩، بدون ⁨Wildcard⁩. اگه سرور مجوز به آدرس‌های مبهم اجازه‌ی ⁨Callback⁩ بده، کد می‌تونه دست مهاجم بیفته. دوم، پارامتر ⁨state⁩. جلوی ⁨CSRF⁩ و تزریق سشن توی جریان ⁨Redirect⁩ رو می‌گیره. پاسخ باید به همون مرورگری بچسبه که جریان رو شروع کرده.

سوم، ⁨nonce⁩ توی ⁨OIDC⁩. این برای جلوگیری از ⁨Replay⁩ روی ⁨ID Token⁩ه، نه جایگزین ⁨state⁩. ⁨state⁩ از سشن ⁨Redirect⁩ دفاع می‌کنه. ⁨nonce⁩ از ادعای هویت امضا‌شده. هر کدوم یه حمله‌ی متفاوت رو می‌بنده. توی پروداکشن هر سه رو با هم بخواهید. حالا چک‌لیست ن‌هایی سخت‌کاری.

</div>
-->

---
layout: default
class: sc
section: Hardening
---

<div class="sc-kicker">Production · Hardening Checklist</div>

# Production Security Checklist: Hardening OAuth

<div class="sc-lead">Ship the boring controls first. Then add sender-constrained tokens.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.55rem 0.7rem">
<div style="font-size: 0.8rem; color: #99f6e4; font-weight: 700; line-height: 1.3">1 · Exact redirects</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Strict match · no wildcards · registered URIs only</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.55rem 0.7rem">
<div style="font-size: 0.8rem; color: #fde68a; font-weight: 700; line-height: 1.3">2 · Mandatory PKCE</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">S256 for all user-facing Auth Code flows</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.55rem 0.7rem">
<div style="font-size: 0.8rem; color: #c7d2fe; font-weight: 700; line-height: 1.3">3 · state &amp; nonce</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Validate both · distinct purposes · never skip</div>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 0.55rem 0.7rem">
<div style="font-size: 0.8rem; color: #a7f3d0; font-weight: 700; line-height: 1.3">4 · Short TTL + rotate</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Brief access life · refresh rotation on every use</div>
</div>
<div class="sc-card sc-in" style="--d:.22s; padding: 0.55rem 0.7rem">
<div style="font-size: 0.8rem; color: #fda4af; font-weight: 700; line-height: 1.3">5 · Redact tokens</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Never log tokens · never put them in URLs</div>
</div>
<div class="sc-card sc-in" style="--d:.26s; padding: 0.55rem 0.7rem; border-color: rgba(244,193,74,0.45)">
<div style="font-size: 0.8rem; color: #fde68a; font-weight: 700; line-height: 1.3">6 · Sender-constrained</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">DPoP or mTLS so stolen bearers fail at the API</div>
</div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.34s; padding: 0.65rem 0.9rem; border-color: rgba(165,180,252,0.4)">
<div class="flex items-center justify-center gap-3" style="flex-wrap: wrap">
<span class="sc-chip" style="font-size: 0.7rem; padding: 0.08rem 0.5rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">DPoP</span>
<span class="sc-chip gold" style="font-size: 0.7rem; padding: 0.08rem 0.5rem">mTLS</span>
<span style="font-size: 0.82rem; color: #93a6bd">bind the token to the legitimate sender</span>
</div>
</div>

<!--
<div dir="rtl">

چک‌لیست پروداکشن رو خط‌به‌خط جدی بگیرید. یک: تطبیق دقیق ⁨Redirect⁩. دو: ⁨PKCE⁩ اجباری با ⁨S256⁩ برای همه‌ی جریان‌های ⁨Auth Code⁩ کاربرمحور. سه: اعتبارسنجی ⁨state⁩، و توی ⁨OIDC⁩، ⁨nonce⁩. چهار: ⁨Access Token⁩ کوتاه‌عمر، به‌علاوه‌ی چرخش ⁨Refresh⁩. پنج: توکن رو از لاگ و ⁨URL⁩ حذف کنید. شش: توی سیستم‌های حساس، توکن‌های مقید به فرستنده با ⁨DPoP⁩ یا ⁨mTLS⁩، تا حتی ⁨Bearer⁩ دزدیده‌شده توی ⁨API⁩ رد بشه.

کنترل‌های ساده و خسته‌کننده رو اول بفرستید. بعد لایه‌ی پیشرفته‌ی مقید کردن فرستنده رو اضافه کنید. بیشتر نفوذ‌های ⁨OAuth⁩ از نادیده گرفتن همین شش مورد ساده می‌ان، نه از نبود یه رمزنگاری عجیب. وقت جمع‌بندی اصول معماریه.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Closing · Takeaways</div>

# Summary &amp; Architectural Takeaways

<div class="sc-lead">Delegate access. Prefer Auth Code + PKCE. Guard every boundary.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.65rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.7rem 0.85rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-list pros" style="gap: 0.28rem">
<div class="item" style="font-size: 0.86rem; padding: 0.35rem 0.55rem 0.35rem 1.85rem !important">OAuth is delegation — not login by itself</div>
<div class="item" style="font-size: 0.86rem; padding: 0.35rem 0.55rem 0.35rem 1.85rem !important">Auth Code + PKCE is the universal default</div>
<div class="item" style="font-size: 0.86rem; padding: 0.35rem 0.55rem 0.35rem 1.85rem !important">Access · Refresh · ID tokens have strict roles</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.7rem 0.85rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-list" style="gap: 0.28rem">
<div class="item" style="font-size: 0.86rem; padding: 0.35rem 0.55rem 0.35rem 1.85rem !important">Scopes ≠ application ownership checks</div>
<div class="item" style="font-size: 0.86rem; padding: 0.35rem 0.55rem 0.35rem 1.85rem !important">Prefer BFF · exact redirect URIs · state/nonce</div>
<div class="item" style="font-size: 0.86rem; padding: 0.35rem 0.55rem 0.35rem 1.85rem !important">Avoid Implicit and Password Credentials</div>
</div>
</div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.3s; padding: 0.85rem 1.05rem; border-color: rgba(244,193,74,0.5); text-align: center">
<div style="font-size: 1.02rem; color: #fde68a; font-weight: 700; line-height: 1.45">
If an attacker steals one authorization code from your redirect today — does PKCE, state validation, and exact URI matching already make that code worthless?
</div>
</div>

<!--
<div dir="rtl">

جمع‌بندی. ⁨OAuth⁩ تفویض دسترسیه، نه لاگین به‌تنهایی. برای هویت، ⁨OIDC⁩ رو روی همون چارچوب ببینید. ⁨Authorization Code + PKCE⁩ استاندارد جهانیه. توکن‌ها نقش سخت دارن. ⁨Scope⁩ جای مجوز دامنه‌ای رو نمی‌گیره. ⁨BFF⁩، ⁨Redirect⁩ دقیق، ⁨state⁩ و ⁨nonce⁩ مرز‌ها رو نگه می‌دارن. و ⁨Implicit⁩ و ⁨ROPC⁩ توی طراحی مدرن جایی ندارن.

یه سؤال پایانی برای یکپارچگی فعلی‌تون. اگه امروز مهاجم یه ⁨Authorization Code⁩ رو از ⁨Redirect⁩ شما بدزده، آیا ⁨PKCE⁩، اعتبارسنجی ⁨state⁩ و تطبیق دقیق ⁨URI⁩ از همین حالا اون کد رو بی‌ارزش کردن؟ اگه جواب روشن نیست، همون‌جا رو اول سخت کنید. مرسی که تا آخر همراه بودید.

</div>
-->
