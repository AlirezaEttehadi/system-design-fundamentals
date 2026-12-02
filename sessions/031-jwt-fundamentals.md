---
theme: default
title: JSON Web Token (JWT)
info: |
  JSON Web Token (JWT): Architecture, Cryptography, and Production Pitfalls —
  System Design Fundamentals, Session 31.
  A Persian-narrated educational video covering centralized session bottlenecks,
  JWT as a token format (JWS vs JWE), three-part anatomy, header/JWKS rotation,
  registered claims, HS256 vs RS256/ES256, Bearer multi-service verification,
  access/refresh/ID token segregation, browser storage risks, revocation
  strategies, sessions vs JWTs decision criteria, and a security checklist.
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
  ogTitle: JSON Web Token (JWT)
  ogDescription: Decentralized Identity Verification · Cryptographic Mechanics · Production Hardening
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 52%">
<div class="sc-kicker">System Design Foundations · Session 31</div>
<h1 style="font-size: 2.35rem; line-height: 1.05">JSON Web Token<br>(JWT)</h1>
<div class="mt-3 text-base muted leading-snug">Decentralized Identity Verification · Cryptographic Mechanics · Production Hardening</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip teal" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">JWS / JWE</span>
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">RS256 · HS256</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">JWKS</span>
<span class="sc-chip bad" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Pitfalls</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 420 280" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="16" y="28" width="180" height="120" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<text x="106" y="70" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Auth Server</text>
<text x="106" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Private Key</text>
<text x="106" y="118" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">Sign · Issue JWT</text>
</g>
<g class="sc-in" style="--d:.2s">
<path d="M206 78 H248" stroke="#5eead4" stroke-width="2.2" />
<polygon points="248,73 260,78 248,83" fill="#5eead4" />
</g>
<g class="sc-in" style="--d:.28s">
<rect x="268" y="28" width="136" height="120" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
<text x="336" y="64" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Microservices</text>
<text x="336" y="88" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">Public Key</text>
<text x="336" y="112" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Verify locally</text>
</g>
<g class="sc-in" style="--d:.44s">
<rect x="40" y="188" width="340" height="58" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="210" y="214" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="600">Token format · not an auth protocol</text>
<text x="210" y="234" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">Sessions vs. decentralized verification</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام و خوش اومدید به جلسه‌ی سی‌ویکم از مجموعه‌ی ⁨System Design Foundations⁩. موضوع این ویدیو ⁨JSON Web Token⁩ یا همان ⁨JWT⁩ است: معماری، رمزنگاری، و تله‌های پروداکشن.

در سیستم‌های توزیع‌شده، احراز هویت دیگر فقط یک پایگاه سشن مرکزی نیست. سرویس‌ها می‌خواهند بدون رفت‌وبرگشت مداوم به یک ⁨Store⁩ مشترک، هویت را بررسی کنند. اینجا ⁨JWT⁩ وارد می‌شود—ولی باید از همین ابتدا روشن کنیم: ⁨JWT⁩ یک ⁨Token Format⁩ است، نه یک پروتکل احراز هویت. پروتکل‌هایی مثل ⁨OAuth 2.0⁩ و ⁨OIDC⁩ از این قالب استفاده می‌کنند.

در حدود ۱۲ تا ۱۵ دقیقه‌ی آینده می‌بینیم سشن متمرکز در میکروسرویس‌ها کجا گیر می‌کند، آناتومی ⁨JWT⁩ و تفاوت ⁨JWS⁩ با ⁨JWE⁩ چیست، امضای متقارن و نامتقارن چطور کار می‌کند، چرخه‌ی ⁨Access / Refresh / ID Token⁩، ریسک ذخیره‌سازی در مرورگر، ابطال، و چک‌لیست امنیتی حیاتی. هدف این است که ⁨JWT⁩ را به‌عنوان ابزار بشناسید—نه به‌عنوان شعار.

</div>
-->

---
layout: default
class: sc
section: Scaling Barrier
---

<div class="sc-kicker">Problem · Centralized Sessions</div>

# The Scaling Barrier: Centralized Sessions in Microservices

<div class="sc-lead">One session store. Many services. Repeated network hammering.</div>

<svg viewBox="0 0 920 210" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="20" y="20" width="200" height="90" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.6" />
<text x="120" y="52" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Monolith</text>
<text x="120" y="76" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">1 session lookup</text>
<path d="M120 118 V145" stroke="#5eead4" stroke-width="2" />
<rect x="55" y="148" width="130" height="40" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="1.4" />
<text x="120" y="174" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Session Store</text>
</g>
<g class="sc-in" style="--d:.16s">
<text x="280" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 20px" font-weight="700">vs</text>
</g>
<g class="sc-in" style="--d:.24s">
<rect x="340" y="16" width="110" height="48" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="395" y="46" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800">Gateway</text>
<path d="M455 40 H490" stroke="#93a6bd" stroke-width="1.6" />
<rect x="495" y="16" width="100" height="48" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="545" y="46" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="800">User Svc</text>
<path d="M600 40 H635" stroke="#93a6bd" stroke-width="1.6" />
<rect x="640" y="16" width="100" height="48" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="1.5" />
<text x="690" y="46" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="800">Order Svc</text>
<path d="M745 40 H780" stroke="#93a6bd" stroke-width="1.6" />
<rect x="785" y="16" width="110" height="48" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.5" />
<text x="840" y="46" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="800">Payment</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M395 70 V120" stroke="#fb7185" stroke-width="2.2" />
<path d="M545 70 V120" stroke="#fb7185" stroke-width="2.2" />
<path d="M690 70 V120" stroke="#fb7185" stroke-width="2.2" />
<path d="M840 70 V120" stroke="#fb7185" stroke-width="2.2" />
<path d="M395 120 H840" stroke="#fb7185" stroke-width="2.2" />
<path d="M618 120 V148" stroke="#fb7185" stroke-width="3" />
<polygon points="612,148 618,160 624,148" fill="#fb7185" />
<rect x="500" y="162" width="235" height="42" rx="12" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-width="1.8" />
<text x="618" y="189" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">Central Session Store · bottleneck</text>
</g>
</svg>

<!--
<div dir="rtl">

در یک مونولیت، سشن سمت‌سرور معمولاً ساده است: یک جستجو در پایگاه یا ⁨Redis⁩ و تمام. اما وقتی همان الگو را به مش میکروسرویس می‌برید، تصویر عوض می‌شود. ⁨API Gateway⁩، سرویس کاربر، سرویس سفارش و سرویس پرداخت—هر کدام برای هر درخواست دوباره به همان ⁨Session Store⁩ مرکزی می‌کوبند.

نتیجه کوپلینگ سفت و گلوگاه شبکه است. هر سرویس برای اثبات هویت به یک نقطه‌ی مشترک وابسته می‌شود؛ تأخیر جمع می‌شود، در دسترس‌بودن آن ⁨Store⁩ به همه‌ی مسیرها سرایت می‌کند، و مقیاس افقی سرویس‌ها زیر سایه‌ی یک منبع متمرکز می‌ماند.

همین فشار است که تأیید هویت غیرمتمرکز با توکن امضاشده را محبوب کرد: به‌جای پرس‌وجوی مکرر از یک سشن مرکزی، هر سرویس بتواند خودش امضا را بررسی کند. حالا ببینیم ⁨JWT⁩ دقیقاً چیست—و چه چیزی نیست.

</div>
-->

---
layout: default
class: sc
section: Fundamentals
---

<div class="sc-kicker">Fundamentals · Format vs Protocol</div>

# JWT Fundamentals: JWS vs. JWE &amp; Protocol Boundaries

<div class="sc-lead">JWT is a token format. OAuth 2.0 / OIDC are protocols that may carry it.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.7rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.85rem 1rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.68rem; padding: 0.06rem 0.45rem">Token format</div>
<div class="sc-card-title mt-2" style="font-size: 1.15rem; color: #99f6e4">JWT</div>
<div class="sc-card-sub mt-2" style="font-size: 0.86rem; line-height: 1.4">A compact, URL-safe representation of claims — not an authentication protocol by itself.</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.85rem 1rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.68rem; padding: 0.06rem 0.45rem">Protocols</div>
<div class="sc-card-title mt-2" style="font-size: 1.15rem; color: #fde68a">OAuth 2.0 / OIDC</div>
<div class="sc-card-sub mt-2" style="font-size: 0.86rem; line-height: 1.4">Define flows, roles, and grants. They often transport JWTs — but JWT ≠ OAuth.</div>
</div>
</div>

<div class="sc-grid-2 mt-2" style="gap: 0.7rem">
<div class="sc-card sc-in" style="--d:.24s; padding: 0.75rem 0.9rem">
<div class="sc-chip" style="font-size: 0.65rem; padding: 0.05rem 0.4rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">JWS · Signed</div>
<div class="sc-card-title mt-2" style="font-size: 1rem; color: #c7d2fe">Integrity, not confidentiality</div>
<div class="sc-card-sub mt-1" style="font-size: 0.82rem">Common for API access. Payload is readable if the token is held.</div>
</div>
<div class="sc-card sc-in" style="--d:.32s; padding: 0.75rem 0.9rem; border-color: rgba(251,113,133,0.35)">
<div class="sc-chip bad" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">JWE · Encrypted</div>
<div class="sc-card-title mt-2" style="font-size: 1rem; color: #fda4af">Confidential claims</div>
<div class="sc-card-sub mt-1" style="font-size: 0.82rem">Specialized when claims must stay secret in transit/at rest for holders.</div>
</div>
</div>

<!--
<div dir="rtl">

اولین خطای مفهومی را همین‌جا اصلاح کنیم: ⁨JWT⁩ فقط یک قالب داده‌ی فشرده و ⁨URL-safe⁩ برای حمل ⁨Claim⁩هاست—نه پروتکل احراز هویت. ⁨OAuth 2.0⁩ و ⁨OIDC⁩ پروتکل‌اند: جریان‌ها، نقش‌ها و ⁨Grant⁩ها را تعریف می‌کنند و اغلب داخلشان ⁨JWT⁩ حمل می‌شود. ولی ⁨JWT⁩ مساوی ⁨OAuth⁩ نیست.

داخل خانواده‌ی ⁨JOSE⁩ دو حالت مهم داریم. ⁨JWS⁩ یعنی توکن امضاشده: یکپارچگی و اصالت را حفظ می‌کند، ولی محرمانگی را نه. این حالت برای دسترسی ⁨API⁩ رایج است و هرکس توکن را داشته باشد می‌تواند ⁨Payload⁩ را بخواند. ⁨JWE⁩ توکن رمزگذاری‌شده است و وقتی ⁨Claim⁩ها باید محرمانه بمانند استفاده می‌شود—حالت تخصصی‌تر.

پس وقتی می‌گوییم «⁨JWT⁩ برای احراز هویت»، معمولاً منظورمان ⁨JWS⁩ امضاشده‌ای است که پروتکل‌ها یا جریان‌های داخلی شما آن را صادر و مصرف می‌کنند. حالا برویم سراغ آناتومی سه‌بخشی.

</div>
-->

---
layout: default
class: sc
section: Anatomy
---

<div class="sc-kicker">Structure · Three Parts</div>

# Anatomy of a JWT: Three Encoded Parts

<div class="sc-lead"><code>header.payload.signature</code> — Base64URL encoded, separated by dots.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.55rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.7rem 0.75rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">1 · Header</div>
<div class="sc-card-title mt-2" style="font-size: 0.95rem; color: #99f6e4">Metadata</div>
<pre style="margin: 0.55rem 0 0; font-size: 0.68rem; line-height: 1.35; color: #99f6e4; background: transparent; border: none; padding: 0">{
{ "alg": "RS256",
  "typ": "JWT" }
</pre>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.7rem 0.75rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">2 · Payload</div>
<div class="sc-card-title mt-2" style="font-size: 0.95rem; color: #fde68a">Claims</div>
<pre style="margin: 0.55rem 0 0; font-size: 0.68rem; line-height: 1.35; color: #fde68a; background: transparent; border: none; padding: 0">{
{ "sub": "u-42",
  "exp": 1735689600 }
</pre>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.7rem 0.75rem; border-color: rgba(165,180,252,0.45)">
<div class="sc-chip" style="font-size: 0.65rem; padding: 0.05rem 0.4rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">3 · Signature</div>
<div class="sc-card-title mt-2" style="font-size: 0.95rem; color: #c7d2fe">Integrity</div>
<div class="sc-card-sub mt-2" style="font-size: 0.78rem; line-height: 1.35">Cryptographic proof over header + payload</div>
</div>
</div>

<svg viewBox="0 0 920 78" class="sc-svg mt-2">
<g class="sc-in" style="--d:.28s">
<rect x="20" y="14" width="270" height="50" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="1.5" />
<text x="155" y="45" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">eyJhbGciOi...</text>
<text x="305" y="45" fill="#93a6bd" style="font-size: 22px" font-weight="700">.</text>
<rect x="320" y="14" width="270" height="50" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="1.5" />
<text x="455" y="45" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">eyJzdWIiOi...</text>
<text x="605" y="45" fill="#93a6bd" style="font-size: 22px" font-weight="700">.</text>
<rect x="620" y="14" width="280" height="50" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="760" y="45" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">SflKxwRJ...</text>
</g>
</svg>

<div class="sc-card bad sc-in mt-2" style="--d:.36s; padding: 0.55rem 0.9rem; text-align: center">
<div style="font-size: 0.95rem; color: #fecaca; font-weight: 700">Base64URL Encoded ≠ Encrypted! Never store passwords or secrets in the payload.</div>
</div>

<!--
<div dir="rtl">

یک ⁨JWT⁩ سه بخش دارد که با نقطه از هم جدا می‌شوند: ⁨Header⁩، ⁨Payload⁩، و ⁨Signature⁩. هر بخش با ⁨Base64URL⁩ کدگذاری شده—نه رمزگذاری‌شده. این تمایز حیاتی است: هر کسی که توکن را در اختیار دارد می‌تواند ⁨Payload⁩ را بخواند.

⁨Header⁩ متادیتا را حمل می‌کند—مثلاً الگوریتم و نوع. ⁨Payload⁩ ⁨Claim⁩ها را دارد: هویت، انقضا، مخاطب و ادعاهای سفارشی. ⁨Signature⁩ اثبات رمزنگاری روی ترکیب هدر و پی‌لود است تا دستکاری قابل تشخیص باشد.

قانون عملی: رمز عبور، کلیدهای مخفی، یا داده‌ی فوق‌حساس را داخل ⁨Payload⁩ نگذارید. امضا جلوی تغییر بی‌سروصدا را می‌گیرد، ولی جلوی خواندن را نمی‌گیرد. حالا دقیق‌تر به هدر و نقش ⁨kid⁩ در چرخش کلید نگاه کنیم.

</div>
-->

---
layout: default
class: sc
section: Header & JWKS
---

<div class="sc-kicker">Header · Key Rotation</div>

# The Header &amp; Key Rotation with JWKS

<div class="sc-lead">Use <code>kid</code> to pick the right key. Fetch JWKS from a configured endpoint — never from the token.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.7rem; align-items: start">
<div>
<pre class="sc-card sc-in" style="--d:.08s; margin: 0; padding: 0.75rem 0.9rem; font-size: 0.78rem; line-height: 1.45; color: #99f6e4">{
{
  "alg": "RS256",
  "typ": "JWT",
  "kid": "key-2026-10"
}
</pre>
<table class="sc-table flat mt-2" style="font-size: 0.74rem">
<thead>
<tr><th style="width:18%">Field</th><th>Role</th></tr>
</thead>
<tbody>
<tr><td style="color:#99f6e4">alg</td><td>Signing algorithm (must be allowlisted server-side)</td></tr>
<tr><td style="color:#fde68a">typ</td><td>Token type — typically <code>JWT</code></td></tr>
<tr><td style="color:#c7d2fe">kid</td><td>Key ID for graceful rotation without downtime</td></tr>
</tbody>
</table>
</div>
<div>
<svg viewBox="0 0 420 230" class="sc-svg">
<g class="sc-in" style="--d:.18s">
<rect x="40" y="10" width="340" height="44" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.5" />
<text x="210" y="38" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Auth · /.well-known/jwks.json</text>
</g>
<g class="sc-in" style="--d:.26s">
<path d="M210 60 V88" stroke="#5eead4" stroke-width="2" />
<polygon points="205,88 210,98 215,88" fill="#5eead4" />
</g>
<g class="sc-in" style="--d:.32s">
<rect x="70" y="105" width="280" height="50" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.5" />
<text x="210" y="136" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">API caches JWKS by kid</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M210 160 V185" stroke="#a5b4fc" stroke-width="2" />
<rect x="55" y="188" width="310" height="36" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.4" />
<text x="210" y="212" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">Verify signature with matched public key</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

⁨Header⁩ می‌گوید توکن چطور باید تفسیر شود. فیلد ⁨alg⁩ الگوریتم امضاست و باید سمت سرور در یک ⁨Allowlist⁩ سخت قفل شود—نه اینکه کورکورانه از هدر خوانده شود. ⁨typ⁩ معمولاً ⁨JWT⁩ است. ⁨kid⁩ یا ⁨Key ID⁩ کلید درست را در مجموعه‌ی کلیدها مشخص می‌کند تا چرخش کلید بدون قطعی ممکن شود.

الگوی استاندارد این است: سرویس احراز هویت کلیدهای عمومی را در ⁨/.well-known/jwks.json⁩ منتشر می‌کند. ⁨API⁩ها این ⁨JWKS⁩ را از یک ⁨Endpoint⁩ پیکربندی‌شده می‌گیرند و کش می‌کنند، بعد با ⁨kid⁩ داخل توکن کلید مناسب را انتخاب می‌کنند. مهم: آدرس ⁨JWKS⁩ را از خود توکن نگیرید—مهاجم می‌تواند شما را به کلید جعلی هدایت کند.

با ⁨kid⁩، کلید جدید اضافه می‌شود، توکن‌های قدیمی با کلید قبلی تا انقضا معتبر می‌مانند، و کلید کهنه بعداً حذف می‌شود. این یعنی چرخش بدون ⁨Downtime⁩. حالا برویم سراغ ⁨Payload⁩ و ⁨Claim⁩های استاندارد.

</div>
-->

---
layout: default
class: sc
section: Payload Claims
---

<div class="sc-kicker">Payload · Registered &amp; Custom Claims</div>

# The Payload: Standard Registered &amp; Custom Claims

<div class="sc-lead">Cryptography proves integrity. Claims define trust boundaries.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.65rem; align-items: start">
<table class="sc-table flat" style="font-size: 0.72rem">
<thead>
<tr><th style="width:14%">Claim</th><th>Meaning</th></tr>
</thead>
<tbody>
<tr><td style="color:#99f6e4">sub</td><td>Subject — who the token is about</td></tr>
<tr><td style="color:#99f6e4">iss</td><td>Issuer — who minted it</td></tr>
<tr><td style="color:#fde68a">aud</td><td>Audience — who may accept it</td></tr>
<tr><td style="color:#fde68a">exp</td><td>Expiration time</td></tr>
<tr><td style="color:#c7d2fe">nbf</td><td>Not before — valid from</td></tr>
<tr><td style="color:#c7d2fe">iat</td><td>Issued at</td></tr>
<tr><td style="color:#a7f3d0">jti</td><td>JWT ID — unique token identifier</td></tr>
</tbody>
</table>
<div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.7rem 0.85rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Custom claims</div>
<pre style="margin: 0.45rem 0 0; font-size: 0.72rem; line-height: 1.4; color: #fde68a; background: transparent; border: none; padding: 0">{
"roles": ["editor"],
"permissions": ["orders:write"],
"tenant": "acme-eu"
</pre>
</div>
<div class="sc-card bad sc-in mt-2" style="--d:.24s; padding: 0.65rem 0.85rem">
<div style="font-size: 0.84rem; color: #fecaca; font-weight: 700; line-height: 1.35">Roles inside a JWT are a static snapshot — they can go stale before <code>exp</code>.</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

⁨Payload⁩ مجموعه‌ی ⁨Claim⁩هاست. ⁨sub⁩ می‌گوید توکن درباره‌ی کیست. ⁨iss⁩ صادرکننده را مشخص می‌کند. ⁨aud⁩ مخاطب مجاز را محدود می‌کند تا توکن یک سرویس در سرویس دیگر ⁨Replay⁩ نشود. ⁨exp⁩ زمان انقضا، ⁨nbf⁩ زمان شروع اعتبار، ⁨iat⁩ زمان صدور، و ⁨jti⁩ شناسه‌ی یکتای توکن است—مفید برای ردگیری یا ⁨Deny List⁩.

علاوه بر ⁨Claim⁩های ثبت‌شده، ادعاهای سفارشی مثل نقش‌ها، مجوزها و ⁨Tenant⁩ رایج‌اند. اما اینجا ریسک تازگی ظاهر می‌شود: نقش داخل ⁨JWT⁩ یک عکس فوری است. اگر کاربر را از نقش ⁨admin⁩ خارج کنید، تا وقتی توکن منقضی نشده همان ادعا ممکن است هنوز معتبر به‌نظر برسد—مگر عمر خیلی کوتاه، یا وارسی مکمل سمت سرور داشته باشید.

پس امضای معتبر لازم است ولی کافی نیست. بدون اعتبارسنجی صریح ⁨iss⁩، ⁨aud⁩، ⁨exp⁩ و بقیه‌ی مرزهای کسب‌وکار، فقط یکپارچگی بایت‌ها را ثابت کرده‌اید—نه اعتماد کامل.

</div>
-->

---
layout: default
class: sc
section: Cryptography
---

<div class="sc-kicker">Signature · Symmetric vs Asymmetric</div>

# The Cryptographic Signature: Symmetric vs. Asymmetric

<div class="sc-lead"><code>Sign(Base64URL(header) + "." + Base64URL(payload), key)</code></div>

<div class="sc-grid-2 mt-1" style="gap: 0.65rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.75rem 0.9rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.68rem; padding: 0.06rem 0.45rem">Symmetric · HS256</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem; color: #fde68a">Shared secret</div>
<div class="sc-card-sub mt-1" style="font-size: 0.82rem; line-height: 1.35">Same key signs and verifies. Fits tight internal trust domains — secret distribution is the hard part.</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.75rem 0.9rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.68rem; padding: 0.06rem 0.45rem">Asymmetric · RS256 / ES256</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem; color: #99f6e4">Private sign · public verify</div>
<div class="sc-card-sub mt-1" style="font-size: 0.82rem; line-height: 1.35">Auth server keeps the private key. Many services verify with the public key — ideal for federation.</div>
</div>
</div>

<svg viewBox="0 0 920 115" class="sc-svg mt-2">
<g class="sc-in" style="--d:.24s">
<rect x="20" y="20" width="260" height="70" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="150" y="50" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">role: "user"</text>
<text x="150" y="72" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">valid signature</text>
</g>
<g class="sc-in" style="--d:.3s">
<path d="M290 55 H340" stroke="#fb7185" stroke-width="2.2" />
<polygon points="340,50 352,55 340,60" fill="#fb7185" />
<text x="320" y="40" text-anchor="middle" fill="#fda4af" style="font-size: 11px" font-weight="700">tamper</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="360" y="20" width="260" height="70" rx="14" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="1.6" />
<text x="490" y="50" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">role: "admin"</text>
<text x="490" y="72" text-anchor="middle" fill="#fda4af" style="font-size: 11px">signature breaks</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M630 55 H680" stroke="#93a6bd" stroke-width="2" />
<rect x="690" y="20" width="210" height="70" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="795" y="50" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="800">Rejected</text>
<text x="795" y="72" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">no private key</text>
</g>
</svg>

<!--
<div dir="rtl">

امضا یکپارچگی پیام را تضمین می‌کند: ⁨Sign⁩ روی ⁨Base64URL(Header)⁩ به‌علاوه‌ی نقطه و ⁨Base64URL(Payload)⁩ با کلید مناسب. اگر مهاجم ⁨role⁩ را از ⁨user⁩ به ⁨admin⁩ عوض کند، بدون کلید خصوصی (یا سکرت متقارن) نمی‌تواند امضای ریاضی معتبر بسازد و توکن رد می‌شود.

در مدل متقارن مثل ⁨HS256⁩، یک سکرت مشترک هم برای امضا و هم برای تأیید استفاده می‌شود. برای دامنه‌ی اعتماد داخلی کوچک مناسب است، ولی توزیع امن همان سکرت بین سرویس‌های زیاد سخت و خطرناک است.

در مدل نامتقارن مثل ⁨RS256⁩ یا ⁨ES256⁩، فقط سرور احراز هویت با کلید خصوصی امضا می‌کند و میکروسرویس‌ها با کلید عمومی تأیید می‌کنند. این همان فدراسیون چندسرویسی است: صدور متمرکز، تأیید غیرمتمرکز—بدون اشتراک سکرت امضا بین همه‌ی سرویس‌ها.

</div>
-->

---
layout: default
class: sc
section: Auth Flow
---

<div class="sc-kicker">Flow · Bearer &amp; Multi-Service Verify</div>

# End-to-End Authentication &amp; Multi-Service Verification

<div class="sc-lead">One signed JWT. Many services verify locally via cached public keys — no session DB on the hot path.</div>

<svg viewBox="0 0 920 195" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="16" y="20" width="120" height="58" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="76" y="45" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800">1 · Login</text>
<text x="76" y="64" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">credentials</text>
</g>
<g class="sc-in" style="--d:.12s">
<path d="M142 48 H172" stroke="#5eead4" stroke-width="2" />
<polygon points="172,43 184,48 172,53" fill="#5eead4" />
</g>
<g class="sc-in" style="--d:.16s">
<rect x="190" y="20" width="150" height="58" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.5" />
<text x="265" y="45" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">2 · Auth issues</text>
<text x="265" y="64" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">signed JWT</text>
</g>
<g class="sc-in" style="--d:.22s">
<path d="M346 48 H376" stroke="#5eead4" stroke-width="2" />
<polygon points="376,43 388,48 376,53" fill="#5eead4" />
</g>
<g class="sc-in" style="--d:.26s">
<rect x="394" y="20" width="200" height="58" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.5" />
<text x="494" y="45" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">3 · Bearer call</text>
<text x="494" y="64" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">Authorization: Bearer …</text>
</g>
<g class="sc-in" style="--d:.32s">
<path d="M600 48 H630" stroke="#5eead4" stroke-width="2" />
<polygon points="630,43 642,48 630,53" fill="#5eead4" />
</g>
<g class="sc-in" style="--d:.36s">
<rect x="648" y="20" width="256" height="58" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="776" y="45" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="800">4 · Verify sig + claims</text>
<text x="776" y="64" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">cached JWKS public key</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="120" y="110" width="160" height="70" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.4" />
<text x="200" y="140" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">Gateway</text>
<text x="200" y="160" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">verify</text>
<rect x="320" y="110" width="160" height="70" rx="12" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.4" />
<text x="400" y="140" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="800">Order Svc</text>
<text x="400" y="160" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">verify again</text>
<rect x="520" y="110" width="160" height="70" rx="12" fill="rgba(216,180,254,0.1)" stroke="#d8b4fe" stroke-width="1.4" />
<text x="600" y="140" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="800">Payment</text>
<text x="600" y="160" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">verify again</text>
<rect x="720" y="110" width="160" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.5" />
<text x="800" y="140" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="800">5 · 200 / 401 / 403</text>
<text x="800" y="160" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">outcome</text>
</g>
</svg>

<div class="sc-card sc-in mt-2" style="--d:.4s; padding: 0.5rem 0.85rem; text-align: center; border-color: rgba(165,180,252,0.35)">
<div style="font-size: 0.88rem; color: #c7d2fe; font-weight: 600"><span style="color:#fda4af">401</span> = invalid/expired token · <span style="color:#fde68a">403</span> = valid identity, insufficient permission</div>
</div>

<!--
<div dir="rtl">

جریان کامل این‌طور است: کاربر با ⁨Credential⁩ لاگین می‌کند؛ سرور احراز هویت یک ⁨JWT⁩ امضاشده صادر می‌کند؛ کلاینت در درخواست‌های بعدی هدر ⁨Authorization: Bearer⁩ را می‌فرستد؛ ⁨Gateway⁩ و سرویس‌های پایین‌دستی با کلید عمومی کش‌شده از ⁨JWKS⁩ امضا و ⁨Claim⁩ها را بررسی می‌کنند—بدون رفت‌وبرگشت پایگاه برای هر چک احراز هویت در مسیر داغ.

در مش چندسرویسی، هر سرویس می‌تواند مستقلاً همان اثبات را تأیید کند. این دقیقاً همان مزیت غیرمتمرکز است که سشن مرکزی فاقدش بود. نتیجه‌ی نهایی: ⁨200 OK⁩ در موفقیت؛ ⁨401⁩ وقتی توکن نامعتبر یا منقضی است؛ ⁨403⁩ وقتی هویت معتبر است ولی مجوز کافی نیست.

تفاوت ⁨401⁩ و ⁨403⁩ را قاطی نکنید—در لاگ و در قرارداد ⁨API⁩ هر دو معنای عملیاتی متفاوت دارند. حالا سه نوع توکن را از هم جدا کنیم: ⁨Access⁩، ⁨Refresh⁩ و ⁨ID Token⁩.

</div>
-->

---
layout: default
class: sc
section: Token Segregation
---

<div class="sc-kicker">Lifecycle · Three Token Types</div>

# Token Segregation: Access vs. Refresh vs. ID Tokens

<div class="sc-lead">Different jobs. Different lifetimes. Different audiences — never mix them.</div>

<table class="sc-table flat mt-1" style="font-size: 0.7rem">
<thead>
<tr>
<th style="width:18%">Token</th>
<th style="width:28%">Purpose</th>
<th style="width:18%">Lifetime</th>
<th>Rule</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color:#fde68a">Access Token</td>
<td>API authorization (Bearer)</td>
<td>5–15 minutes</td>
<td style="color:#a7f3d0">Short-lived · sent to resource APIs</td>
</tr>
<tr>
<td style="color:#99f6e4">Refresh Token</td>
<td>Obtain new access tokens</td>
<td>Days / weeks</td>
<td style="color:#fda4af">Auth server only · rotate · never send to APIs</td>
</tr>
<tr>
<td style="color:#c7d2fe">ID Token (OIDC)</td>
<td>Client-app identity assertion</td>
<td>Varies</td>
<td style="color:#fda4af">Client consumption only · never as access token</td>
</tr>
</tbody>
</table>

<svg viewBox="0 0 920 100" class="sc-svg mt-2">
<g class="sc-in" style="--d:.2s">
<rect x="20" y="25" width="180" height="50" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.5" />
<text x="110" y="56" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">Access expires</text>
<path d="M210 50 H255" stroke="#93a6bd" stroke-width="2" stroke-dasharray="5 4" />
<rect x="265" y="25" width="200" height="50" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.5" />
<text x="365" y="56" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">Refresh grant</text>
<path d="M475 50 H520" stroke="#34d399" stroke-width="2" />
<polygon points="520,45 532,50 520,55" fill="#34d399" />
<rect x="540" y="25" width="360" height="50" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.5" />
<text x="720" y="56" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="800">New access · old refresh invalidated</text>
</g>
</svg>

<!--
<div dir="rtl">

سه توکن، سه شغل جدا. ⁨Access Token⁩ برای مجوزدهی به ⁨API⁩ است، معمولاً پنج تا پانزده دقیقه عمر دارد، و با ⁨Bearer⁩ فرستاده می‌شود—باید کوتاه‌عمر بماند. ⁨Refresh Token⁩ فقط برای گرفتن ⁨Access⁩ جدید نزد سرور احراز هویت استفاده می‌شود؛ روزها یا هفته‌ها زنده می‌ماند، اغلب مات یا محافظت‌شده است، می‌چرخد، و هرگز نباید به ⁨API⁩های منبع فرستاده شود.

⁨ID Token⁩ در ⁨OIDC⁩ برای مصرف اپلیکیشن کلاینت است تا هویت کاربر را به خود کلاینت ثابت کند. آن را به‌عنوان ⁨Access Token⁩ به ⁨Resource API⁩ نفرستید و نپذیرید—این یکی از اشتباه‌های کلاسیک یکپارچه‌سازی است.

⁨Refresh Token Rotation⁩ شعاع آسیب سرقت را محدود می‌کند: با هر تازه‌سازی، توکن قبلی باطل می‌شود و استفاده‌ی موازی می‌تواند نشانه‌ی سرقت باشد. جداسازی عمر و مخاطب، اساس ایمنی چرخه است.

</div>
-->

---
layout: default
class: sc
section: Browser Storage
---

<div class="sc-kicker">Browser · XSS vs CSRF</div>

# Browser Storage Realities: XSS vs. CSRF

<div class="sc-lead">Where the token lives decides which attacker wins.</div>

<table class="sc-table flat mt-1" style="font-size: 0.72rem">
<thead>
<tr>
<th style="width:26%">Storage</th>
<th>Trait</th>
<th style="width:30%">Main risk</th>
</tr>
</thead>
<tbody>
<tr>
<td style="color:#fda4af">localStorage</td>
<td>Simple · persistent · JS-readable</td>
<td style="color:#fecaca">XSS → full token theft</td>
</tr>
<tr>
<td style="color:#fde68a">HttpOnly cookie</td>
<td>JS cannot read the cookie</td>
<td>CSRF if unprotected</td>
</tr>
<tr>
<td style="color:#a7f3d0">Mobile / server storage</td>
<td>Keychain · Keystore · Secret Manager</td>
<td>Platform-appropriate vaults</td>
</tr>
</tbody>
</table>

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div class="sc-card bad sc-in" style="--d:.16s; padding: 0.7rem 0.85rem">
<div class="sc-chip bad" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">XSS vector</div>
<div class="sc-card-sub mt-2" style="font-size: 0.84rem; line-height: 1.4">Injected script reads <code>localStorage</code> and exfiltrates the Bearer token.</div>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding: 0.7rem 0.85rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Cookie defenses</div>
<div class="sc-card-sub mt-2" style="font-size: 0.84rem; line-height: 1.4"><code>HttpOnly</code> · <code>Secure</code> · <code>SameSite</code> · prefer BFF so the browser never holds API tokens.</div>
</div>
</div>

<!--
<div dir="rtl">

در مرورگر، محل ذخیره‌ی توکن تعیین می‌کند کدام مهاجم برنده‌تر است. ⁨localStorage⁩ ساده و پایدار است، ولی برای ⁨JavaScript⁩ کاملاً خواناست؛ یک ⁨XSS⁩ می‌تواند توکن را بدزدد و با ⁨Bearer⁩ به ⁨API⁩ شما حمله کند. برای توکن‌های باارزش، ⁨localStorage⁩ انتخاب ناامنی است.

⁨HttpOnly Cookie⁩ جلوی خواندن با اسکریپت را می‌گیرد، ولی اگر بدون دفاع ⁨CSRF⁩ بماند آسیب‌پذیر است. پرچم‌های ⁨Secure⁩ و ⁨SameSite⁩، به‌همراه الگوی ⁨BFF⁩، سطح حمله را پایین می‌آورند: مرورگر فقط سشن وب را می‌بیند و توکن‌های ⁨API⁩ سمت سرور می‌مانند.

در موبایل، ⁨Keychain⁩ و ⁨Keystore⁩؛ در سرویس‌ها، ⁨Secret Manager⁩. اصل مشترک: توکن را جایی بگذارید که مدل تهدید همان پلتفرم را می‌فهمد—نه جایی که فقط برای دمو راحت است.

</div>
-->

---
layout: default
class: sc
section: Revocation
---

<div class="sc-kicker">Limitation · Stateless Revocation</div>

# The Revocation Challenge: Taming Statelessness

<div class="sc-lead">Pure stateless verification is fast — premature revoke is the hard part.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.65rem 0.8rem">
<div class="sc-chip teal" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">1</div>
<div class="sc-card-title mt-2" style="font-size: 0.95rem; color: #99f6e4">Short-lived access</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem">5–15 min damage window after theft or revoke intent</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.65rem 0.8rem">
<div class="sc-chip gold" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">2</div>
<div class="sc-card-title mt-2" style="font-size: 0.95rem; color: #fde68a">Refresh rotation</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem">Auth server revokes/rotates refresh — cuts re-issue path</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.65rem 0.8rem">
<div class="sc-chip" style="font-size: 0.65rem; padding: 0.05rem 0.4rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">3</div>
<div class="sc-card-title mt-2" style="font-size: 0.95rem; color: #c7d2fe">Deny list / blacklist</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem">Redis-backed checks on critical calls by <code>jti</code> / subject</div>
</div>
<div class="sc-card sc-in" style="--d:.26s; padding: 0.65rem 0.8rem">
<div class="sc-chip bad" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">4</div>
<div class="sc-card-title mt-2" style="font-size: 0.95rem; color: #fda4af">Token version checks</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem">Bump user token version → older JWTs fail a server check</div>
</div>
</div>

<svg viewBox="0 0 920 72" class="sc-svg mt-2">
<g class="sc-in" style="--d:.34s">
<rect x="20" y="14" width="880" height="44" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="160" y="42" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Pure stateless · fast</text>
<text x="460" y="42" text-anchor="middle" fill="#93a6bd" style="font-size: 16px">←———→</text>
<text x="760" y="42" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">Stateful revoke · central lookup</text>
</g>
</svg>

<!--
<div dir="rtl">

محدودیت اصلی ⁨JWT⁩ خودمتکی، ابطال زودهنگام است. تا وقتی توکن منقضی نشده، سرویس‌هایی که فقط امضا را چک می‌کنند ممکن است آن را بپذیرند—حتی اگر کاربر را اخراج کرده باشید.

چهار استراتژی رایج: اول، ⁨Access Token⁩ کوتاه‌عمر تا پنجره‌ی آسیب پنج تا پانزده دقیقه بماند. دوم، چرخش و ابطال ⁨Refresh Token⁩ سمت سرور احراز هویت تا مسیر صدور مجدد بسته شود. سوم، ⁨Deny List⁩ یا بلک‌لیست در ⁨Redis⁩ برای فراخوانی‌های حساس بر اساس ⁨jti⁩ یا هویت. چهارم، نسخه‌ی توکن کاربر: با افزایش نسخه، ⁨JWT⁩های قدیمی در یک چک سمت سرور رد می‌شوند.

طیف را ببینید: خالص بدون‌حالت سریع است ولی سخت ابطال می‌شود؛ ابطال حالت‌دار کنترل می‌دهد ولی دوباره وابستگی مرکزی می‌آورد. استاندارد عملی معمولاً عمر کوتاه به‌علاوه‌ی چرخش ⁨Refresh⁩ است؛ برای اقدامات بحرانی، چک حالت‌دار اجباری می‌شود.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Decision · Sessions vs JWTs</div>

# When to Use JWTs vs. Traditional Sessions

<div class="sc-lead">Demystify the hype. Pick the boring fit for your topology.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.7rem">
<div class="sc-card good sc-in" style="--d:.1s; padding: 0.8rem 0.95rem">
<div class="sc-chip good" style="font-size: 0.68rem; padding: 0.06rem 0.45rem">Monoliths &amp; simple web apps</div>
<div class="sc-card-title mt-2" style="font-size: 1.1rem; color: #a7f3d0">Use sessions</div>
<div class="sc-card-sub mt-2" style="font-size: 0.84rem; line-height: 1.4">Instant logout · simple debugging · lower complexity · HttpOnly cookies fit naturally.</div>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 0.8rem 0.95rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.68rem; padding: 0.06rem 0.45rem">Microservices &amp; public APIs</div>
<div class="sc-card-title mt-2" style="font-size: 1.1rem; color: #fde68a">Use JWTs</div>
<div class="sc-card-sub mt-2" style="font-size: 0.84rem; line-height: 1.4">Federated verification · portable scopes · OAuth 2.0 / mobile / S2S integration.</div>
</div>
</div>

<svg viewBox="0 0 920 105" class="sc-svg mt-2">
<g class="sc-in" style="--d:.28s">
<rect x="40" y="10" width="840" height="40" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="460" y="36" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="700">Multiple independent backends verifying the user?</text>
</g>
<g class="sc-in" style="--d:.36s">
<path d="M250 55 V68" stroke="#34d399" stroke-width="2" />
<rect x="140" y="70" width="220" height="30" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="1.4" />
<text x="250" y="90" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">Yes → JWT</text>
<path d="M670 55 V68" stroke="#34d399" stroke-width="2" />
<rect x="560" y="70" width="220" height="30" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="1.4" />
<text x="670" y="90" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="800">No → Session</text>
</g>
</svg>

<!--
<div dir="rtl">

هیاهوی ⁨JWT⁩ را کم کنیم. برای مونولیت و اپلیکیشن وب ساده، سشن سمت‌سرور اغلب ساده‌تر، امن‌تر و کاملاً کافی است: خروج فوری، دیباگ روشن‌تر، پیچیدگی کمتر، و ⁨HttpOnly Cookie⁩ طبیعی.

برای میکروسرویس‌ها و ⁨API⁩های عمومی، ⁨JWT⁩ معنی پیدا می‌کند: تأیید فدراتیو، ⁨Scope⁩ قابل‌حمل، و یکپارچگی با ⁨OAuth 2.0⁩، موبایل و فراخوانی سرویس‌به‌سرویس.

درخت تصمیم را ساده نگه دارید: آیا چند بک‌اند مستقل دارید که باید کاربر را تأیید کنند؟ اگر بله، ⁨JWT⁩ (یا الگوی ترکیبی با ⁨BFF⁩) منطقی است. اگر نه، سشن را بی‌دلیل پیچیده نکنید. ابزار را با توپولوژی انتخاب کنید—نه با مُد.

</div>
-->

---
layout: default
class: sc
section: Security Checklist
---

<div class="sc-kicker">Hardening · Attack Surface</div>

# Critical Security Checklist &amp; Common Attack Vectors

<div class="sc-lead">Whitelist algorithms. Validate audience. Assume every log line leaks.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.5rem">
<div class="sc-card bad sc-in" style="--d:.06s; padding: 0.6rem 0.7rem">
<div style="font-size: 0.8rem; color: #fecaca; font-weight: 700; line-height: 1.3">1 · Algorithm allowlist</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Block <code>alg: none</code> · stop RS256→HS256 confusion</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.6rem 0.7rem">
<div style="font-size: 0.8rem; color: #fde68a; font-weight: 700; line-height: 1.3">2 · Validate aud &amp; iss</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Explicit checks — reject foreign audiences</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.6rem 0.7rem">
<div style="font-size: 0.8rem; color: #99f6e4; font-weight: 700; line-height: 1.3">3 · Clock skew</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Allow 30–60s skew on exp / nbf</div>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 0.6rem 0.7rem">
<div style="font-size: 0.8rem; color: #c7d2fe; font-weight: 700; line-height: 1.3">4 · Redact tokens</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Never log raw JWTs or Authorization headers</div>
</div>
<div class="sc-card sc-in" style="--d:.22s; padding: 0.6rem 0.7rem">
<div style="font-size: 0.8rem; color: #a7f3d0; font-weight: 700; line-height: 1.3">5 · Isolate env keys</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Separate signing keys per environment</div>
</div>
<div class="sc-card sc-in" style="--d:.26s; padding: 0.6rem 0.7rem">
<div style="font-size: 0.8rem; color: #fda4af; font-weight: 700; line-height: 1.3">6 · No secrets in payload</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem">Readable claims ≠ a vault</div>
</div>
</div>

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div class="sc-card bad sc-in" style="--d:.32s; padding: 0.65rem 0.85rem">
<div class="sc-chip bad" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Algorithm confusion</div>
<div class="sc-card-sub mt-1" style="font-size: 0.8rem; line-height: 1.35">Attacker sets <code>alg: HS256</code> and signs with the RS256 public key treated as HMAC secret — bypass if library trusts header <code>alg</code>.</div>
</div>
<div class="sc-card bad sc-in" style="--d:.38s; padding: 0.65rem 0.85rem">
<div class="sc-chip bad" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">Audience replay</div>
<div class="sc-card-sub mt-1" style="font-size: 0.8rem; line-height: 1.35">A JWT minted for service A is replayed to service B unless <code>aud</code> is enforced.</div>
</div>
</div>

<!--
<div dir="rtl">

چک‌لیست امنیتی را جدی بگیرید. اول، ⁨Allowlist⁩ سمت‌سرور برای الگوریتم: ⁨alg: none⁩ را رد کنید و حمله‌ی سردرگمی ⁨RS256-to-HS256⁩ را ببندید—مهاجم ⁨alg⁩ را به ⁨HS256⁩ عوض می‌کند و با کلید عمومی ⁨RSA⁩ به‌عنوان سکرت ⁨HMAC⁩ امضا می‌سازد؛ اگر کتابخانه کورکورانه به هدر اعتماد کند، احراز هویت دور زده می‌شود.

دوم، ⁨aud⁩ و ⁨iss⁩ را صریح اعتبارسنجی کنید تا ⁨Replay⁩ بین سرویس‌ها ممکن نشود. سوم، برای ⁨exp⁩ و ⁨nbf⁩ کمی ⁨Clock Skew⁩—سی تا شصت ثانیه—بپذیرید. چهارم، توکن خام را از لاگ‌ها و هدر ⁨Authorization⁩ حذف کنید. پنجم، کلیدهای هر محیط را جدا کنید. ششم، راز را داخل ⁨Payload⁩ نگذارید.

این شش قاعده، بیشتر بای‌پس‌های کلاسیک ⁨JWT⁩ در پروداکشن را قطع می‌کنند. حالا جمع‌بندی معماری.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Closing · Takeaways</div>

# Summary &amp; Architectural Takeaways

<div class="sc-lead">Verify cryptography and business claims. Plan revocation before you ship.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.65rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.7rem 0.85rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-list pros" style="gap: 0.28rem">
<div class="item" style="font-size: 0.86rem; padding: 0.35rem 0.55rem 0.35rem 1.85rem !important">JWT is a signed format — not a protocol</div>
<div class="item" style="font-size: 0.86rem; padding: 0.35rem 0.55rem 0.35rem 1.85rem !important">Asymmetric keys decouple microservices</div>
<div class="item" style="font-size: 0.86rem; padding: 0.35rem 0.55rem 0.35rem 1.85rem !important">Access short-lived · refresh rotated · ID ≠ access</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.7rem 0.85rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-list" style="gap: 0.28rem">
<div class="item" style="font-size: 0.86rem; padding: 0.35rem 0.55rem 0.35rem 1.85rem !important">Revocation needs an explicit architecture</div>
<div class="item" style="font-size: 0.86rem; padding: 0.35rem 0.55rem 0.35rem 1.85rem !important">Sessions remain superior for many monoliths</div>
<div class="item" style="font-size: 0.86rem; padding: 0.35rem 0.55rem 0.35rem 1.85rem !important">Allowlist alg · validate aud/iss · redact logs</div>
</div>
</div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.3s; padding: 0.85rem 1.05rem; border-color: rgba(244,193,74,0.5); text-align: center">
<div style="font-size: 1.02rem; color: #fde68a; font-weight: 700; line-height: 1.45">
If a user’s access must die in seconds across every service — does your JWT design still hold, or do you need a session/deny-list hybrid?
</div>
</div>

<!--
<div dir="rtl">

جمع‌بندی: ⁨JWT⁩ یک قالب امضاشده است، نه پروتکل. کلیدهای نامتقارن سرویس‌ها را از سکرت مشترک جدا می‌کنند. ⁨Access⁩ باید کوتاه‌عمر باشد، ⁨Refresh⁩ بچرخد، و ⁨ID Token⁩ هرگز جای ⁨Access⁩ را نگیرد. ابطال بدون طراحی قبلی غافلگیرتان می‌کند؛ برای خیلی از مونولیت‌ها سشن هنوز برتر است؛ و چک‌لیست ⁨alg⁩، ⁨aud⁩، ⁨iss⁩ و حذف توکن از لاگ غیرقابل مذاکره است.

تأیید ⁨JWT⁩ یعنی هم رمزنگاری و هم ⁨Claim⁩های کسب‌وکار. سؤال پایانی برای سیستم خودتان: اگر دسترسی یک کاربر باید در چند ثانیه در همه‌ی سرویس‌ها بمیرد، آیا طراحی ⁨JWT⁩ شما هنوز سرپاست، یا به سشن یا ⁨Deny List⁩ هیبریدی نیاز دارید؟ ممنون که تا پایان همراه بودید.

</div>
-->
