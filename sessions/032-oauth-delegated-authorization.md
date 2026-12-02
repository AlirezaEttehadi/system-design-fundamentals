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
<path d="M106 78 V72 Q106 66 112 66 Q118 66 118 72" fill="none" stroke="#99f6e4" stroke-width="2"/>
<text x="106" y="142" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">User Password</text>
<text x="106" y="162" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">stays with the owner</text>
</g>
<g class="sc-in" style="--d:.22s">
<text x="210" y="108" text-anchor="middle" fill="#93a6bd" style="font-size: 22px" font-weight="700">vs</text>
</g>
<g class="sc-in" style="--d:.32s">
<rect x="224" y="28" width="180" height="150" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<circle cx="314" cy="78" r="22" fill="none" stroke="#fde68a" stroke-width="2.4"/>
<path d="M314 68 V88 M304 78 H324" stroke="#fde68a" stroke-width="2.4" stroke-linecap="round"/>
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

سلام و خوش اومدید به جلسه‌ی سی‌ودوم از مجموعه‌ی ⁨System Design Foundations⁩. موضوع این ویدیو ⁨OAuth 2.0⁩ و ⁨Delegated Authorization⁩ است: معماری مدرن، جریان‌ها، و کنترل‌های امنیتی.

هدف بنیادین ⁨OAuth 2.0⁩ این است که یک اپلیکیشن ثالث بتواند به ⁨API⁩ شما دسترسی محدود بگیرد—بدون این‌که رمز عبور کاربر را ببیند یا نگه دارد. کاربر رمز را نزد خودش نگه می‌دارد؛ به کلاینت فقط یک کلید محدود و قابل‌ابطال می‌دهیم. این همان تفویض دسترسی است، نه اشتراک اعتبارنامه.

یک خط مرزی را از همین ابتدا بکشید: ⁨OAuth 2.0⁩ درباره‌ی دسترسی به ⁨API⁩ است؛ ⁨OpenID Connect⁩ لایه‌ی هویت و لاگین است که روی همان چارچوب می‌نشیند. در حدود ۱۲ تا ۱۵ دقیقه‌ی آینده، نقش‌ها، جریان ⁨Authorization Code⁩ با ⁨PKCE⁩، توکن‌ها، ⁨Grant⁩های مدرن و منسوخ، ⁨Scope⁩ در برابر مجوز داخلی، الگوی ⁨Backend-for-Frontend⁩، و چک‌لیست سخت‌کاری پروداکشن را مرور می‌کنیم.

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
<path d="M310 44 H360" stroke="#93a6bd" stroke-width="2" />
<polygon points="360,39 372,44 360,49" fill="#93a6bd" />
</g>
<g class="sc-in" style="--d:.46s">
<rect x="380" y="12" width="520" height="64" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.5" />
<text x="640" y="40" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="800">✓ Consent → Token → API</text>
<text x="640" y="60" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">scoped · revocable · MFA-friendly</text>
</g>
</svg>

<!--
<div dir="rtl">

قبل از ⁨OAuth⁩، الگوی خطرناک رایج بود: اپلیکیشن ثالث از کاربر می‌خواست نام کاربری و رمز اصلی سرویس را بدهد تا به تقویم، ایمیل یا مخزن دسترسی پیدا کند. نتیجه فاجعه‌بار بود: دسترسی نامحدود، ذخیره‌ی ناامن رمز، ابطال تقریباً غیرممکن مگر با عوض کردن رمز که همه‌ی یکپارچگی‌ها را می‌شکست، و ⁨MFA⁩ عملاً بی‌اثر می‌شد چون رمز به اپ داده شده بود.

⁨OAuth⁩ این را با جداسازی سه‌جانبه حل می‌کند: کاربر رضایت می‌دهد، ⁨Authorization Server⁩ توکن صادر می‌کند، و ⁨Resource Server⁩ یا همان ⁨API⁩ دسترسی را اعمال می‌کند. رمز هرگز به کلاینت ثالث نمی‌رود. حالا ببینیم ⁨OAuth⁩ دقیقاً چه کاری می‌کند و چه کاری نمی‌کند—به‌خصوص در برابر ⁨OpenID Connect⁩.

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

یکی از رایج‌ترین سردرگمی‌ها این است که «ورود با گوگل» را همان ⁨OAuth⁩ صرف بدانیم. در عمل، «⁨Sign in with Google⁩» معمولاً ⁨OpenID Connect⁩ است: لایه‌ی هویت که روی چارچوب ⁨OAuth 2.0⁩ می‌نشیند. ⁨OAuth 2.0⁩ خودش درباره‌ی تفویض دسترسی به ⁨API⁩ است؛ ⁨OIDC⁩ هویت کاربر را اثبات می‌کند.

جدول را قفل کنید: ⁨OAuth⁩ می‌پرسد اپ چه کارهایی می‌تواند بکند و ⁨Access Token⁩ می‌دهد. ⁨OIDC⁩ می‌پرسد کاربر کیست و ⁨ID Token⁩ می‌دهد. ⁨Access Token⁩ برای ⁨API⁩ است؛ ⁨ID Token⁩ برای خود کلاینت است تا پروفایل هویت را بفهمد—نه برای فراخوانی ⁨API⁩ به‌عنوان اعتبار دسترسی. لایه‌بندی را فراموش نکنید: هویت روی تفویض ساخته می‌شود، جایگزین آن نیست.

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
<path d="M190 46 H230" stroke="#93a6bd" stroke-width="1.8" />
<polygon points="230,41 242,46 230,51" fill="#93a6bd" />
<rect x="250" y="18" width="160" height="56" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.5" />
<text x="330" y="52" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Client</text>
<path d="M420 46 H460" stroke="#93a6bd" stroke-width="1.8" />
<polygon points="460,41 472,46 460,51" fill="#93a6bd" />
<rect x="480" y="18" width="190" height="56" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="575" y="52" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">Auth Server</text>
<path d="M680 46 H720" stroke="#93a6bd" stroke-width="1.8" />
<polygon points="720,41 732,46 720,51" fill="#93a6bd" />
<rect x="740" y="18" width="160" height="56" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.5" />
<text x="820" y="52" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="800">API</text>
</g>
</svg>

<!--
<div dir="rtl">

چهار نقش را مثل مرزهای اعتماد ببینید. ⁨Resource Owner⁩ همان کاربر است که داده را مالک است و رضایت می‌دهد. ⁨Client⁩ در اصطلاح ⁨OAuth⁩ یعنی هر نرم‌افزاری که ⁨API⁩ را مصرف می‌کند—وب سمت‌سرور، ⁨SPA⁩، موبایل، ⁨CLI⁩، یا حتی یک دیمون بک‌اند. این‌جا «کلاینت» لزوماً مرورگر نیست.

⁨Authorization Server⁩ یا همان ⁨Identity Provider⁩ کاربر را احراز هویت می‌کند و توکن صادر می‌کند. ⁨Resource Server⁩ ⁨API⁩ای است که داده‌ی محافظت‌شده را نگه می‌دارد و ⁨Scope⁩ توکن را اعمال می‌کند. همه‌ی جریان‌های ⁨OAuth⁩ مکالمه‌ای بین همین چهار مرزند. حالا استاندارد مدرن برای آن مکالمه چیست؟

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
<path d="M95 58 V68" stroke="#5eead4" stroke-width="1.5" />
<path d="M95 68 H265" stroke="#5eead4" stroke-width="1.8" />
<path d="M265 68 H495" stroke="#5eead4" stroke-width="1.8" />
<polygon points="495,63 507,68 495,73" fill="#5eead4" />
</g>
<g class="sc-in" style="--d:.18s">
<text x="20" y="112" fill="#93a6bd" style="font-size: 11px" font-weight="700">2 Consent</text>
<rect x="420" y="96" width="150" height="26" rx="8" fill="rgba(165,180,252,0.16)" stroke="#a5b4fc" stroke-width="1.2" />
<text x="495" y="114" text-anchor="middle" fill="#c7d2fe" style="font-size: 11px" font-weight="700">User approves</text>
</g>
<g class="sc-in" style="--d:.24s">
<text x="20" y="152" fill="#93a6bd" style="font-size: 11px" font-weight="700">3 Code</text>
<path d="M495 128 H265" stroke="#f4c14a" stroke-width="1.8" />
<path d="M265 128 H95" stroke="#f4c14a" stroke-width="1.8" />
<polygon points="95,123 83,128 95,133" fill="#f4c14a" />
<text x="300" y="146" fill="#fde68a" style="font-size: 11px" font-weight="700">auth code + state</text>
</g>
<g class="sc-in" style="--d:.3s">
<text x="20" y="188" fill="#93a6bd" style="font-size: 11px" font-weight="700">4 Token</text>
<path d="M265 158 H495" stroke="#34d399" stroke-width="2" />
<polygon points="495,153 507,158 495,163" fill="#34d399" />
<text x="360" y="182" fill="#a7f3d0" style="font-size: 11px" font-weight="700">code + code_verifier</text>
</g>
<g class="sc-in" style="--d:.36s">
<text x="20" y="228" fill="#93a6bd" style="font-size: 11px" font-weight="700">5 API</text>
<path d="M265 198 H745" stroke="#fb7185" stroke-width="2" />
<polygon points="745,193 757,198 745,203" fill="#fb7185" />
<text x="520" y="222" fill="#fda4af" style="font-size: 11px" font-weight="700">Bearer Access Token</text>
</g>
</svg>

<!--
<div dir="rtl">

در ⁨OAuth 2.1⁩، جریان پیش‌فرض برای کلاینت‌های کاربرمحور—چه محرمانه و چه عمومی—⁨Authorization Code⁩ با ⁨PKCE⁩ است. پنج فاز را دنبال کنید: درخواست احراز هویت با ⁨code_challenge⁩، رضایت کاربر در سرور مجوز، بازگشت ⁨Authorization Code⁩ به‌همراه ⁨state⁩، مبادله‌ی کد با ⁨code_verifier⁩ برای گرفتن توکن، و در نهایت فراخوانی ⁨API⁩ با ⁨Access Token⁩.

چرا این جریان استاندارد جهانی شد؟ چون کد کوتاه‌عمر را از کانال فرانت جدا می‌کند و با ⁨PKCE⁩ حتی اگر کد در ⁨Redirect⁩ دزدیده شود، بدون ⁨Verifier⁩ بی‌ارزش است. همین الگو برای وب محرمانه، ⁨SPA⁩ و موبایل یکسان است—فقط مرز نگهداری سکرت فرق می‌کند. حالا داخل ⁨PKCE⁩ را باز کنیم.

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

⁨PKCE⁩ یا ⁨Proof Key for Code Exchange⁩ حمله‌ی رهگیری ⁨Authorization Code⁩ را خنثی می‌کند—به‌ویژه روی موبایل، ⁨SPA⁩ و ⁨Callback⁩های ⁨Redirect⁩. کلاینت یک ⁨code_verifier⁩ تصادفی می‌سازد، ⁨code_challenge⁩ را با ⁨BASE64URL(SHA256(verifier))⁩ حساب می‌کند و در گام اول فقط ⁨Challenge⁩ را می‌فرستد.

سرور مجوز کد را برمی‌گرداند. حتی اگر مهاجم کد را از ⁨Redirect URI⁩ بدزدد، بدون ⁨Verifier⁩ نمی‌تواند توکن بگیرد. در گام چهارم کلاینت قانونی کد به‌علاوه‌ی ⁨Verifier⁩ را ارائه می‌دهد؛ سرور هش را با ⁨Challenge⁩ ذخیره‌شده مقایسه می‌کند. در ⁨OAuth 2.1⁩، ⁨PKCE⁩ برای همه‌ی جریان‌های ⁨Authorization Code⁩ کاربرمحور—شامل کلاینت‌های محرمانه وب—اجباری است. روش توصیه‌شده ⁨S256⁩ است.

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

تفکیک ⁨Confidential⁩ و ⁨Public Client⁩ اساس طراحی امن است. کلاینت محرمانه روی بک‌اند امن اجرا می‌شود و می‌تواند ⁨client_secret⁩ نگه دارد—ولی در هم‌ترازی مدرن ⁨OAuth 2.1⁩ همچنان ⁨PKCE⁩ را اعمال می‌کند. کلاینت عمومی—⁨SPA⁩، موبایل، ⁨CLI⁩—نمی‌تواند سکرت استاتیک را مخفی کند؛ باینری و سورس قابل‌استخراج‌اند.

پس برای عمومی‌ها: ⁨PKCE⁩ به‌علاوه‌ی اعتبارسنجی سخت ⁨Redirect URI⁩. هرگز ⁨client_secret⁩ را داخل اپ موبایل یا جاوااسکریپت مرورگر جاسازی نکنید؛ آن سکرت دیگر سکرت نیست. مدل تهدید فرق می‌کند: در سرور از نشت لاگ و دسترسی زیرساخت می‌ترسید؛ در کلاینت عمومی از مهندسی معکوس و ⁨XSS⁩. حالا سراغ خود توکن‌ها برویم.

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

سه توکن، سه مقصد. ⁨Access Token⁩ اعتبار کوتاه‌عمر و محدود به ⁨Scope⁩ برای ⁨API⁩ است—معمولاً پنج تا شصت دقیقه. ⁨Refresh Token⁩ فقط نزد ⁨Authorization Server⁩ برای تمدید استفاده می‌شود؛ عمرش طولانی‌تر است و باید در هر استفاده بچرخد تا سرقت تک‌بار مصرف را محدود کند. ⁨ID Token⁩ در ⁨OIDC⁩ پروفایل هویت امضاشده برای خود کلاینت است.

خط قرمز: ⁨ID Token⁩ را هرگز به‌عنوان اعتبار دسترسی ⁨API⁩ نفرستید. ⁨Refresh Token⁩ را به ⁨Resource Server⁩ ندهید. نقش‌ها را قاطی نکنید—بیشتر نشت‌ها از جابه‌جایی همین مرزها شروع می‌شود. بعد از توکن‌ها، طیف ⁨Grant Type⁩ها را ببینیم: چه چیزی را بپذیریم و چه چیزی را ترک کنیم.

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

طیف ⁨Grant⁩ را ساده نگه دارید. بپذیرید: ⁨Authorization Code + PKCE⁩ برای کاربر، ⁨Client Credentials⁩ برای ماشین‌به‌ماشین بدون کاربر، ⁨Device Authorization⁩ برای تلویزیون و کنسول و ⁨CLI⁩های محدود، و ⁨Refresh Token⁩ با چرخش برای تمدید.

اجتناب کنید: ⁨Implicit Grant⁩ توکن را در ⁨URL Fragment⁩ می‌ریزد و نشت می‌دهد؛ ⁨Resource Owner Password Credentials⁩ یا ⁨ROPC⁩ دوباره اپ را به جمع‌آوری رمز عادت می‌دهد—دقیقاً همان ضدالگویی که ⁨OAuth⁩ برای نابودیش ساخته شد. ⁨OAuth 2.1⁩ هر دو را از طراحی مدرن حذف می‌کند. انتخاب ⁨Grant⁩ اشتباه، بقیه‌ی سخت‌کاری را بی‌اثر می‌کند. حالا مرز ⁨Scope⁩ با مجوز داخلی اپلیکیشن.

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

⁨Scope⁩ مرز قابلیت تفویض‌شده است، نه جایگزین ⁨Authorization⁩ داخلی اپلیکیشن. وقتی توکن ⁨repo:write⁩ دارد، یعنی کلاینت اجازه دارد عملیات نوشتن مخزن را درخواست کند—نه این‌که کاربر مالک هر مخزنی در سیستم است.

در درگاه، ⁨token.hasScope("repo:write")⁩ کافی است تا بفهمید کلاینت از محدوده‌ی رضایت خارج نشده. اما سرویس دامنه باید جداگانه ⁨user.canWriteToRepo(repoId)⁩ را چک کند. یکی بدون دیگری یا به نشت بین‌کاربری می‌انجامد یا به قفل بیش‌ازحد. ⁨OAuth scopes⁩ حد درخواست کلاینت‌اند؛ مالکیت و سیاست کسب‌وکار همچنان کار شماست. حالا ذخیره‌ی توکن در مرورگر و الگوی ⁨BFF⁩.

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
<path d="M250 53 H300" stroke="#5eead4" stroke-width="2" />
<polygon points="300,48 312,53 300,58" fill="#5eead4" />
<rect x="320" y="18" width="240" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.5" />
<text x="440" y="48" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">BFF</text>
<text x="440" y="70" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">holds Access + Refresh</text>
<path d="M570 53 H620" stroke="#f4c14a" stroke-width="2" />
<polygon points="620,48 632,53 620,58" fill="#f4c14a" />
<rect x="640" y="18" width="240" height="70" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.5" />
<text x="760" y="48" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="800">APIs</text>
<text x="760" y="70" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">Bearer from BFF</text>
</g>
</svg>

<!--
<div dir="rtl">

ذخیره‌ی ⁨Refresh Token⁩ در ⁨SPA⁩ خطرناک است. ⁨localStorage⁩ در برابر ⁨XSS⁩ بی‌دفاع است؛ هر اسکریپت تزریقی توکن را می‌خواند. ⁨HttpOnly Cookie⁩ از خواندن جاوااسکریپت جلوگیری می‌کند ولی خودکار ارسال می‌شود و ریسک ⁨CSRF⁩ می‌آورد—باید جداگانه مهار شود.

امن‌ترین معماری وب معمولاً ⁨Backend-for-Frontend⁩ است: مرورگر فقط ⁨Session Cookie⁩ دارد؛ ⁨BFF⁩ توکن‌های ⁨Access⁩ و ⁨Refresh⁩ را سمت سرور نگه می‌دارد و به ⁨API⁩ها فراخوانی می‌زند. سطح حمله‌ی مرورگر از توکن‌های بلندعمر خالی می‌شود. برای اپ‌های وب جدی، ⁨BFF⁩ را پیش‌فرض طراحی بدانید نه گزینه‌ی لوکس. حالا سه‌گانه‌ی امنیتی ⁨Redirect⁩، ⁨state⁩ و ⁨nonce⁩.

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

این سه دفاع را قاطی نکنید. اول، تطبیق دقیق ⁨Redirect URI⁩ بدون ⁨Wildcard⁩: اگر سرور مجوز به آدرس‌های مبهم اجازه‌ی ⁨Callback⁩ بدهد، کد می‌تواند به دست مهاجم بیفتد. دوم، پارامتر ⁨state⁩: جلوی ⁨CSRF⁩ و تزریق سشن در جریان ⁨Redirect⁩ را می‌گیرد—پاسخ باید به همان مرورگری بچسبد که جریان را شروع کرده.

سوم، ⁨nonce⁩ در ⁨OIDC⁩: برای جلوگیری از ⁨Replay⁩ روی ⁨ID Token⁩ است، نه جایگزین ⁨state⁩. ⁨state⁩ از سشن ⁨Redirect⁩ دفاع می‌کند؛ ⁨nonce⁩ از ادعای هویت امضاشده. هر کدام حمله‌ی متفاوتی را می‌بندد. در پروداکشن هر سه را با هم بخواهید. حالا چک‌لیست نهایی سخت‌کاری.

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

چک‌لیست پروداکشن را خط‌به‌خط جدی بگیرید. یک: تطبیق دقیق ⁨Redirect⁩. دو: ⁨PKCE⁩ اجباری با ⁨S256⁩ برای همه‌ی جریان‌های ⁨Auth Code⁩ کاربرمحور. سه: اعتبارسنجی ⁨state⁩ و در ⁨OIDC⁩، ⁨nonce⁩. چهار: ⁨Access Token⁩ کوتاه‌عمر به‌علاوه‌ی چرخش ⁨Refresh⁩. پنج: توکن را از لاگ و ⁨URL⁩ حذف کنید. شش: در سیستم‌های حساس، توکن‌های مقید به فرستنده با ⁨DPoP⁩ یا ⁨mTLS⁩ تا حتی ⁨Bearer⁩ دزدیده‌شده در ⁨API⁩ رد شود.

کنترل‌های خسته‌کننده را اول بفرستید؛ بعد لایه‌ی پیشرفته‌ی مقیدسازی فرستنده را اضافه کنید. بیشتر نفوذهای ⁨OAuth⁩ از نادیده گرفتن همین شش مورد ساده می‌آیند، نه از نبود رمزنگاری عجیب. وقت جمع‌بندی اصول معماری است.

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

جمع‌بندی: ⁨OAuth⁩ تفویض دسترسی است، نه لاگین به‌تنهایی؛ برای هویت، ⁨OIDC⁩ را روی همان چارچوب ببینید. ⁨Authorization Code + PKCE⁩ استاندارد جهانی است. توکن‌ها نقش‌های سخت دارند؛ ⁨Scope⁩ جایگزین مجوز دامنه‌ای نیست؛ ⁨BFF⁩، ⁨Redirect⁩ دقیق، ⁨state⁩ و ⁨nonce⁩ مرزها را نگه می‌دارند؛ و ⁨Implicit⁩ و ⁨ROPC⁩ جایی در طراحی مدرن ندارند.

سؤال پایانی برای یکپارچگی فعلی‌تان: اگر امروز مهاجم یک ⁨Authorization Code⁩ را از ⁨Redirect⁩ شما بدزدد، آیا ⁨PKCE⁩، اعتبارسنجی ⁨state⁩ و تطبیق دقیق ⁨URI⁩ از همین حالا آن کد را بی‌ارزش کرده‌اند؟ اگر جواب روشن نیست، همان‌جا را اول سخت کنید. ممنون که تا پایان همراه بودید.

</div>
-->
