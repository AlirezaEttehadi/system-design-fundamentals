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
<ScArrow :x1="206" :y1="78" :x2="248" :y2="78" color="#5eead4" :width="2.2" flow />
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

سلام، خوش اومدید به جلسه‌ی سی‌ویکم از System Design Foundations. موضوع این ویدیو JSON Web Token، همون JWT، هست: معماری، رمزنگاری، و تله‌های production.

توی سیستم‌های توزیع‌شده، احراز هویت دیگه فقط یه پایگاه سشن مرکزی نیست. سرویس‌ها می‌خوان بدون رفت‌وبرگشت مداوم به یه Store مشترک، هویت رو بررسی کنن. اینجا JWT وارد می‌شه. ولی باید از همین اول روشن کنیم: JWT یه Token Format هست، نه یه پروتکل احراز هویت. پروتکل‌هایی مثل OAuth 2.0 و OIDC از این قالب استفاده می‌کنن.

توی حدود ۱۲ تا ۱۵ دقیقه‌ی آینده می‌بینیم سشن متمرکز توی می‌کروسرویس‌ها کجا گیر می‌کنه، آناتومی JWT و فرق JWS با JWE چیه، امضای متقارن و نامتقارن چطور کار می‌کنه، چرخه‌ی Access و Refresh و ID Token، ریسک ذخیره‌سازی توی مرورگر، ابطال، و چک‌لیست امنیتی حیاتی. هدف اینه که JWT رو به‌عنوان ابزار بشناسید، نه به‌عنوان شعار.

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
<ScArrow :x1="120" :y1="118" :x2="120" :y2="145" color="#5eead4" :width="2" flow />
<rect x="55" y="148" width="130" height="40" rx="10" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="1.4" />
<text x="120" y="174" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Session Store</text>
</g>
<g class="sc-in" style="--d:.16s">
<text x="280" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 20px" font-weight="700">vs</text>
</g>
<g class="sc-in" style="--d:.24s">
<rect x="340" y="16" width="110" height="48" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="395" y="46" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800">Gateway</text>
<ScArrow :x1="455" :y1="40" :x2="490" :y2="40" color="#93a6bd" :width="1.6" />
<rect x="495" y="16" width="100" height="48" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="545" y="46" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="800">User Svc</text>
<ScArrow :x1="600" :y1="40" :x2="635" :y2="40" color="#93a6bd" :width="1.6" />
<rect x="640" y="16" width="100" height="48" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="1.5" />
<text x="690" y="46" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="800">Order Svc</text>
<ScArrow :x1="745" :y1="40" :x2="780" :y2="40" color="#93a6bd" :width="1.6" />
<rect x="785" y="16" width="110" height="48" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.5" />
<text x="840" y="46" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="800">Payment</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="395" :y1="70" :x2="395" :y2="120" color="#fb7185" :width="2.2" />
<ScArrow :x1="545" :y1="70" :x2="545" :y2="120" color="#fb7185" :width="2.2" />
<ScArrow :x1="690" :y1="70" :x2="690" :y2="120" color="#fb7185" :width="2.2" />
<ScArrow :x1="840" :y1="70" :x2="840" :y2="120" color="#fb7185" :width="2.2" />
<ScArrow :x1="395" :y1="120" :x2="840" :y2="120" color="#fb7185" :width="2.2" />
<ScArrow :x1="618" :y1="120" :x2="618" :y2="148" color="#fb7185" :width="3" />
<rect x="500" y="162" width="235" height="42" rx="12" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-width="1.8" />
<text x="618" y="189" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">Central Session Store · bottleneck</text>
</g>
</svg>

<!--
<div dir="rtl">

توی یه مونولیت، سشن سمت سرور معمولاً ساده‌ست. یه جستجو توی دیتابیس یا Redis و تمام. ولی وقتی همون الگو رو می‌برید به مش می‌کروسرویس، تصویر عوض می‌شه. API Gateway، سرویس کاربر، سرویس سفارش و سرویس پرداخت، هر کدوم برای هر درخواست دوباره به همون Session Store مرکزی می‌کوبن.

نتیجه کوپلینگ سفت و گلوگاه شبکه‌ست. هر سرویس برای اثبات هویت به یه نقطه‌ی مشترک وابسته می‌شه. تأخیر جمع می‌شه، در دسترس بودن اون Store به همه‌ی مسیرها سرایت می‌کنه، و مقیاس افقی سرویس‌ها زیر سایه‌ی یه منبع متمرکز می‌مونه.

همین فشاره که تأیید هویت غیرمتمرکز با توکن امضاشده رو محبوب کرد. به‌جای پرس‌وجوی مکرر از یه سشن مرکزی، هر سرویس بتونه خودش امضا رو بررسی کنه. حالا ببینیم JWT دقیقاً چیه، و چی نیست.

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

اولین خطای مفهومی رو همین‌جا درست کنیم. JWT فقط یه قالب داده‌ی فشرده و URL-safe برای حمل Claimهاست. نه پروتکل احراز هویت. OAuth 2.0 و OIDC پروتکلن. جریان‌ها، نقش‌ها و Grantها رو تعریف می‌کنن و اغلب داخلشون JWT حمل می‌شه. ولی JWT مساوی OAuth نیست.

داخل خانواده‌ی JOSE دو حالت مهم داریم. JWS یعنی توکن امضاشده. یکپارچگی و اصالت رو حفظ می‌کنه، ولی محرمانگی رو نه. این حالت برای دسترسی API رایجه و هرکس توکن رو داشته باشه می‌تونه Payload رو بخونه. JWE توکن رمزگذاری‌شده‌ست و وقتی Claimها باید محرمانه بمونن استفاده می‌شه. حالت تخصصی‌تر.

پس وقتی می‌گیم «JWT برای احراز هویت»، معمولاً منظورمون یه JWS امضاشده‌ست که پروتکل‌ها یا جریان‌های داخلی شما اون رو صادر و مصرف می‌کنن. حالا بریم سراغ آناتومی سه‌بخشی.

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

یه JWT سه بخش داره که با نقطه از هم جدا می‌شن: Header، Payload، و Signature. هر بخش با Base64URL کدگذاری شده، نه رمزگذاری‌شده. این تمایز حیاتیه. هر کسی که توکن رو در اختیار داره می‌تونه Payload رو بخونه.

Header متادیتا رو حمل می‌کنه. مثلاً الگوریتم و نوع. Payload، Claimها رو داره: هویت، انقضا، مخاطب و ادعاهای سفارشی. Signature اثبات رمزنگاری روی ترکیب هدر و پی‌لوده تا دستکاری قابل تشخیص باشه.

قانون عملی: رمز عبور، کلیدهای مخفی، یا داده‌ی فوق‌حساس رو داخل Payload نذارید. امضا جلوی تغییر بی‌سروصدا رو می‌گیره، ولی جلوی خوندن رو نمی‌گیره. حالا دقیق‌تر به هدر و نقش kid توی چرخش کلید نگاه کنیم.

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
<ScArrow :x1="210" :y1="60" :x2="210" :y2="88" color="#5eead4" :width="2" flow />
</g>
<g class="sc-in" style="--d:.32s">
<rect x="70" y="105" width="280" height="50" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.5" />
<text x="210" y="136" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">API caches JWKS by kid</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="210" :y1="160" :x2="210" :y2="185" color="#a5b4fc" :width="2" flow />
<rect x="55" y="188" width="310" height="36" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.4" />
<text x="210" y="212" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">Verify signature with matched public key</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

Header می‌گه توکن چطور باید تفسیر بشه. فیلد alg الگوریتم امضاست و باید سمت سرور توی یه Allowlist سخت قفل بشه. نه اینکه کورکورانه از هدر خونده بشه. typ معمولاً JWT هست. kid یا Key ID کلید درست رو توی مجموعه‌ی کلیدها مشخص می‌کنه تا چرخش کلید بدون قطعی ممکن بشه.

الگوی استاندارد اینه: سرویس احراز هویت کلیدهای عمومی رو توی `/.well-known/jwks.json` منتشر می‌کنه. APIها این JWKS رو از یه Endpoint پیکربندی‌شده می‌گیرن و کش می‌کنن، بعد با kid داخل توکن کلید مناسب رو انتخاب می‌کنن. مهم: آدرس JWKS رو از خودِ توکن نگیرید. مهاجم می‌تونه شما رو به کلید جعلی هدایت کنه.

با kid، کلید جدید اضافه می‌شه، توکن‌های قدیمی با کلید قبلی تا انقضا معتبر می‌مونن، و کلید کهنه بعداً حذف می‌شه. یعنی چرخش بدون Downtime. حالا بریم سراغ Payload و Claimهای استاندارد.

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

Payload مجموعه‌ی Claimهاست. sub می‌گه توکن درباره‌ی کیه. iss صادرکننده رو مشخص می‌کنه. aud مخاطب مجاز رو محدود می‌کنه تا توکن یه سرویس توی سرویس دیگه Replay نشه. exp زمان انقضا، nbf زمان شروع اعتبار، iat زمان صدور، و jti شناسه‌ی یکتای توکنه. مفید برای ردگیری یا Deny List.

علاوه بر Claimهای ثبت‌شده، ادعاهای سفارشی مثل نقش‌ها، مجوزها و Tenant رایجن. ولی اینجا ریسک تازگی ظاهر می‌شه. نقش داخل JWT یه عکس فوریه. اگه کاربر رو از نقش admin خارج کنید، تا وقتی توکن منقضی نشده همون ادعا ممکنه هنوز معتبر به نظر برسه. مگر عمر خیلی کوتاه داشته باشه، یا وارسی مکمل سمت سرور داشته باشید.

پس امضای معتبر لازمه ولی کافی نیست. بدون اعتبارسنجی صریح iss، aud، exp و بقیه‌ی مرزهای کسب‌وکار، فقط یکپارچگی بایت‌ها رو ثابت کردید. نه اعتماد کامل.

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
<ScArrow :x1="290" :y1="55" :x2="340" :y2="55" color="#fb7185" :width="2.2" />
<text x="320" y="40" text-anchor="middle" fill="#fda4af" style="font-size: 11px" font-weight="700">tamper</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="360" y="20" width="260" height="70" rx="14" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="1.6" />
<text x="490" y="50" text-anchor="middle" fill="#fecaca" style="font-size: 13px" font-weight="800">role: "admin"</text>
<text x="490" y="72" text-anchor="middle" fill="#fda4af" style="font-size: 11px">signature breaks</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="630" :y1="55" :x2="680" :y2="55" color="#93a6bd" :width="2" />
<rect x="690" y="20" width="210" height="70" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="795" y="50" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="800">Rejected</text>
<text x="795" y="72" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">no private key</text>
</g>
</svg>

<!--
<div dir="rtl">

امضا یکپارچگی پیام رو تضمین می‌کنه. Sign روی Base64URL(Header) به‌علاوه‌ی نقطه و Base64URL(Payload) با کلید مناسب. اگه مهاجم role رو از user به admin عوض کنه، بدون کلید خصوصی، یا سکرت متقارن، نمی‌تونه امضای ریاضی معتبر بسازه و توکن رد می‌شه.

توی مدل متقارن مثل HS256، یه سکرت مشترک هم برای امضا و هم برای تأیید استفاده می‌شه. برای دامنه‌ی اعتماد داخلی کوچیک مناسبه، ولی توزیع امن همون سکرت بین سرویس‌های زیاد سخت و خطرناکه.

توی مدل نامتقارن مثل RS256 یا ES256، فقط سرور احراز هویت با کلید خصوصی امضا می‌کنه و می‌کروسرویس‌ها با کلید عمومی تأیید می‌کنن. این همون فدراسیون چندسرویسیه: صدور متمرکز، تأیید غیرمتمرکز. بدون اشتراک سکرت امضا بین همه‌ی سرویس‌ها.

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
<ScArrow :x1="142" :y1="48" :x2="172" :y2="48" color="#5eead4" :width="2" flow />
</g>
<g class="sc-in" style="--d:.16s">
<rect x="190" y="20" width="150" height="58" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.5" />
<text x="265" y="45" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">2 · Auth issues</text>
<text x="265" y="64" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">signed JWT</text>
</g>
<g class="sc-in" style="--d:.22s">
<ScArrow :x1="346" :y1="48" :x2="376" :y2="48" color="#5eead4" :width="2" flow />
</g>
<g class="sc-in" style="--d:.26s">
<rect x="394" y="20" width="200" height="58" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.5" />
<text x="494" y="45" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">3 · Bearer call</text>
<text x="494" y="64" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">Authorization: Bearer …</text>
</g>
<g class="sc-in" style="--d:.32s">
<ScArrow :x1="600" :y1="48" :x2="630" :y2="48" color="#5eead4" :width="2" flow />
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

جریان کامل این‌طوره. کاربر با Credential لاگین می‌کنه. سرور احراز هویت یه JWT امضاشده صادر می‌کنه. کلاینت توی درخواست‌های بعدی هدر `Authorization: Bearer` رو می‌فرسته. Gateway و سرویس‌های پایین‌دستی با کلید عمومی کش‌شده از JWKS امضا و Claimها رو بررسی می‌کنن. بدون رفت‌وبرگشت دیتابیس برای هر چک احراز هویت توی مسیر داغ.

توی مش چندسرویسی، هر سرویس می‌تونه مستقلاً همون اثبات رو تأیید کنه. این دقیقاً همون مزیت غیرمتمرکزه که سشن مرکزی نداشت. نتیجه‌ی نهایی: 200 OK توی موفقیت. 401 وقتی توکن نامعتبر یا منقضیه. 403 وقتی هویت معتبره ولی مجوز کافی نیست.

فرق 401 و 403 رو قاطی نکنید. توی لاگ و توی قرارداد API هر دو معنای عملیاتی متفاوتی دارن. حالا سه نوع توکن رو از هم جدا کنیم: Access، Refresh و ID Token.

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
<ScArrow :x1="210" :y1="50" :x2="255" :y2="50" color="#93a6bd" :width="2" dashed />
<rect x="265" y="25" width="200" height="50" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.5" />
<text x="365" y="56" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">Refresh grant</text>
<ScArrow :x1="475" :y1="50" :x2="520" :y2="50" color="#34d399" :width="2" flow />
<rect x="540" y="25" width="360" height="50" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.5" />
<text x="720" y="56" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="800">New access · old refresh invalidated</text>
</g>
</svg>

<!--
<div dir="rtl">

سه تا توکن، سه تا شغل جدا. Access Token برای مجوزدهی به API هست، معمولاً پنج تا پانزده دقیقه عمر داره، و با Bearer فرستاده می‌شه. باید کوتاه‌عمر بمونه. Refresh Token فقط برای گرفتن Access جدید نزد سرور احراز هویت استفاده می‌شه. روزها یا هفته‌ها زنده می‌مونه، اغلب مات یا محافظت‌شده‌ست، می‌چرخه، و هرگز نباید به APIهای منبع فرستاده بشه.

ID Token توی OIDC برای مصرف اپلیکیشن کلاینته تا هویت کاربر رو به خودِ کلاینت ثابت کنه. اون رو به‌عنوان Access Token به Resource API نفرستید و نپذیرید. این یکی از اشتباه‌های کلاسیک یکپارچه‌سازیه.

Refresh Token Rotation شعاع آسیب سرقت رو محدود می‌کنه. با هر تازه‌سازی، توکن قبلی باطل می‌شه و استفاده‌ی موازی می‌تونه نشانه‌ی سرقت باشه. جداسازی عمر و مخاطب، اساس ایمنی چرخه‌ست.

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

توی مرورگر، محل ذخیره‌ی توکن تعیین می‌کنه کدوم مهاجم برنده‌تره. localStorage ساده و پایداره، ولی برای JavaScript کاملاً خوناست. یه XSS می‌تونه توکن رو بدزده و با Bearer به API شما حمله کنه. برای توکن‌های باارزش، localStorage انتخاب ناامنیه.

HttpOnly Cookie جلوی خوندن با اسکریپت رو می‌گیره، ولی اگه بدون دفاع CSRF بمونه آسیب‌پذیره. پرچم‌های Secure و SameSite، به‌همراه الگوی BFF، سطح حمله رو پایین می‌ارن. مرورگر فقط سشن وب رو می‌بینه و توکن‌های API سمت سرور می‌مونن.

توی موبایل، Keychain و Keystore. توی سرویس‌ها، Secret Manager. اصل مشترک: توکن رو جایی بذارید که مدل تهدید همون پلتفرم رو می‌فهمه. نه جایی که فقط برای دمو راحته.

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

محدودیت اصلی JWT خودمتکی، ابطال زودهنگامه. تا وقتی توکن منقضی نشده، سرویس‌هایی که فقط امضا رو چک می‌کنن ممکنه اون رو بپذیرن. حتی اگه کاربر رو اخراج کرده باشید.

چهار تا استراتژی رایج. اول، Access Token کوتاه‌عمر تا پنجره‌ی آسیب پنج تا پانزده دقیقه بمونه. دوم، چرخش و ابطال Refresh Token سمت سرور احراز هویت تا مسیر صدور مجدد بسته بشه. سوم، Deny List یا بلک‌لیست توی Redis برای فراخوانی‌های حساس بر اساس jti یا هویت. چهارم، نسخه‌ی توکن کاربر: با افزایش نسخه، JWTهای قدیمی توی یه چک سمت سرور رد می‌شن.

طیف رو ببینید. خالصِ بدون‌حالت سریعه ولی سخت ابطال می‌شه. ابطال حالت‌دار کنترل می‌ده ولی دوباره وابستگی مرکزی می‌اره. استاندارد عملی معمولاً عمر کوتاه به‌علاوه‌ی چرخش Refresh هست. برای اقدام‌های بحرانی، چک حالت‌دار اجباری می‌شه.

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
<ScArrow :x1="460" :y1="50" :x2="250" :y2="70" color="#34d399" :width="2" flow />
<ScArrow :x1="460" :y1="50" :x2="670" :y2="70" color="#34d399" :width="2" flow />
<rect x="140" y="70" width="220" height="30" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="1.4" />
<text x="250" y="90" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">Yes → JWT</text>

<rect x="560" y="70" width="220" height="30" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="1.4" />
<text x="670" y="90" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="800">No → Session</text>
</g>
</svg>

<!--
<div dir="rtl">

هیاهوی JWT رو کم کنیم. برای مونولیت و اپلیکیشن وب ساده، سشن سمت سرور اغلب ساده‌تر، امن‌تر و کاملاً کافیه. خروج فوری، دیباگ روشن‌تر، پیچیدگی کمتر، و HttpOnly Cookie طبیعی.

برای می‌کروسرویس‌ها و APIهای عمومی، JWT معنی پیدا می‌کنه. تأیید فدراتیو، Scope قابل‌حمل، و یکپارچگی با OAuth 2.0، موبایل و فراخوانی سرویس‌به‌سرویس.

درخت تصمیم رو ساده نگه دارید. آیا چند تا بک‌اند مستقل دارید که باید کاربر رو تأیید کنن؟ اگه بله، JWT، یا الگوی ترکیبی با BFF، منطقیه. اگه نه، سشن رو بی‌دلیل پیچیده نکنید. ابزار رو با توپولوژی انتخاب کنید، نه با مد.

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

چک‌لیست امنیتی رو جدی بگیرید. اول، Allowlist سمت سرور برای الگوریتم. `alg: none` رو رد کنید و حمله‌ی سردرگمی RS256-to-HS256 رو ببندید. مهاجم alg رو به HS256 عوض می‌کنه و با کلید عمومی RSA به‌عنوان سکرت HMAC امضا می‌سازه. اگه کتابخانه کورکورانه به هدر اعتماد کنه، احراز هویت دور زده می‌شه.

دوم، aud و iss رو صریح اعتبارسنجی کنید تا Replay بین سرویس‌ها ممکن نشه. سوم، برای exp و nbf کمی Clock Skew بپذیرید، سی تا شصت ثانیه. چهارم، توکن خام رو از لاگ‌ها و هدر Authorization حذف کنید. پنجم، کلیدهای هر محیط رو جدا کنید. ششم، راز رو داخل Payload نذارید.

این شش قاعده، بیشتر بای‌پس‌های کلاسیک JWT توی production رو قطع می‌کنن. حالا جمع‌بندی معماری.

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

جمع‌بندی: JWT یه قالب امضاشده‌ست، نه پروتکل. کلیدهای نامتقارن سرویس‌ها رو از سکرت مشترک جدا می‌کنن. Access باید کوتاه‌عمر باشه، Refresh بچرخه، و ID Token هرگز جای Access رو نگیره. ابطال بدون طراحی قبلی غافلگیرتون می‌کنه. برای خیلی از مونولیت‌ها سشن هنوز بهتره. و چک‌لیست alg، aud، iss و حذف توکن از لاگ قابل چشم‌پوشی نیست.

تأیید JWT یعنی هم رمزنگاری و هم Claimهای کسب‌وکار. سؤال پایانی برای سیستم خودتون: اگه دسترسی یه کاربر باید توی چند ثانیه توی همه‌ی سرویس‌ها بمیره، آیا طراحی JWT شما هنوز سرپاست، یا به سشن یا Deny List هیبریدی نیاز دارید؟ ممنون که تا پایان همراه بودید.

</div>
-->
