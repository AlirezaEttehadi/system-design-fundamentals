---
theme: default
title: Authentication & Authorization
info: |
  Authentication & Authorization (AuthN & AuthZ) — System Design Fundamentals, Session 29.
  A Persian-narrated educational video covering AuthN vs AuthZ, request-boundary flow,
  authentication factors and methods, password login pipelines, authorization models,
  resource-scoped checks, 401 vs 403, production safeguards, logging, and common mistakes.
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
  ogTitle: Authentication & Authorization
  ogDescription: Identity vs. Access Control · Modern Auth Patterns · System Design Safeguards
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 54%">
<div class="sc-kicker">System Design Foundations · Session 29</div>
<h1 style="font-size: 2.35rem; line-height: 1.05">Authentication &amp;<br>Authorization</h1>
<div class="mt-3 text-base muted leading-snug">Identity vs. Access Control · Modern Auth Patterns · System Design Safeguards</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip teal" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">AuthN</span>
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">AuthZ</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">Sessions &amp; Tokens</span>
<span class="sc-chip good" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Deny by Default</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 420 280" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="36" width="170" height="128" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
<circle cx="105" cy="72" r="16" fill="none" stroke="#99f6e4" stroke-width="2.8"/>
<rect x="119" y="68" width="32" height="7" rx="2" fill="#99f6e4"/>
<rect x="141" y="68" width="3.5" height="14" rx="1" fill="#99f6e4"/>
<rect x="148" y="68" width="3.5" height="11" rx="1" fill="#99f6e4"/>
<text x="105" y="118" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">AuthN</text>
<text x="105" y="140" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Who are you?</text>
</g>
<g class="sc-in" style="--d:.22s">
<text x="210" y="104" text-anchor="middle" fill="#93a6bd" style="font-size: 22px" font-weight="700">→</text>
</g>
<g class="sc-in" style="--d:.32s">
<rect x="230" y="36" width="170" height="128" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.8" />
<path d="M315 46 L336 55 L336 74 Q336 90 315 100 Q294 90 294 74 L294 55 Z" fill="none" stroke="#fde68a" stroke-width="2.2"/>
<text x="315" y="78" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">✓</text>
<text x="315" y="118" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">AuthZ</text>
<text text-anchor="middle" fill="#93a6bd" style="font-size: 11px" font-weight="600">
<tspan x="315" y="136">What can</tspan>
<tspan x="315" y="150">you do?</tspan>
</text>
</g>
<g class="sc-in" style="--d:.48s">
<rect x="50" y="200" width="320" height="50" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="210" y="230" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="600">Two distinct checks — both required, in order</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام و خوش اومدید به جلسه‌ی بیست‌ونهم از مجموعه‌ی ⁨System Design Foundations⁩. موضوع این ویدیو ⁨Authentication⁩ و ⁨Authorization⁩ است—یا کوتاه‌تر، ⁨AuthN⁩ و ⁨AuthZ⁩.

در بسیاری از تیم‌ها این دو مفهوم با هم قاطی می‌شوند. بعضی‌ها فکر می‌کنند اگر کاربر ⁨Login⁩ کرده، پس به همه‌چیز دسترسی دارد. بعضی دیگر فقط نقش‌ها را چک می‌کنند و هویت را جدی نمی‌گیرند. در سیستم‌های توزیع‌شده، اشتباه در ترتیب یا مرز این دو لایه، مستقیم به نشت داده و حمله‌های دسترسی منجر می‌شود.

در حدود ۱۲ تا ۱۵ دقیقه‌ی آینده می‌بینیم تفاوت بنیادین ⁨AuthN⁩ و ⁨AuthZ⁩ چیست، درخواست چطور از مرز هویت تا مجوز عبور می‌کند، روش‌های احراز هویت و مدل‌های مجوزدهی کدام‌اند، و چه قواعد عملیاتی در پروداکشن جلوی اشتباه‌های رایج را می‌گیرند. هدف این است که هر دو را درست، و به‌ترتیب درست، پیاده کنید.

</div>
-->

---
layout: default
class: sc
section: Fundamentals
---

<div class="sc-kicker">Fundamentals</div>

# AuthN vs AuthZ: The Fundamental Difference

<div class="sc-lead">Prove identity first. Then evaluate what that identity may do.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.9rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 1rem 1.1rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.7rem; padding: 0.08rem 0.5rem">AuthN · Authentication</div>
<div class="sc-card-title mt-3" style="font-size: 1.45rem; color: #99f6e4">Who are you?</div>
<div class="sc-card-sub mt-2" style="font-size: 0.95rem; line-height: 1.45">Verify the caller’s identity before trusting any claim about them.</div>
<div class="mt-4 flex flex-wrap gap-2">
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.1rem 0.5rem">Password</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.1rem 0.5rem">Passkey</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.1rem 0.5rem">Token</span>
</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 1rem 1.1rem; border-color: rgba(244,193,74,0.45)">
<div class="sc-chip gold" style="font-size: 0.7rem; padding: 0.08rem 0.5rem">AuthZ · Authorization</div>
<div class="sc-card-title mt-3" style="font-size: 1.45rem; color: #fde68a">What are you allowed to do?</div>
<div class="sc-card-sub mt-2" style="font-size: 0.95rem; line-height: 1.45">Evaluate permissions, scopes, and resource access for that identity.</div>
<div class="mt-4 flex flex-wrap gap-2">
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.1rem 0.5rem">Permissions</span>
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.1rem 0.5rem">Scopes</span>
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.1rem 0.5rem">Resources</span>
</div>
</div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.34s; padding: 0.7rem 1rem; text-align: center; border-color: rgba(165,180,252,0.4)">
<div style="font-size: 1.05rem; color: #c7d2fe; font-weight: 700">Order matters: <span style="color:#99f6e4">AuthN</span> always precedes <span style="color:#fde68a">AuthZ</span></div>
</div>

<!--
<div dir="rtl">

تفاوت بنیادین را از همین‌جا قفل کنید: ⁨AuthN⁩ یا ⁨Authentication⁩ می‌پرسد «تو کیستی؟»؛ ⁨AuthZ⁩ یا ⁨Authorization⁩ می‌پرسد «اجازه داری چه کاری بکنی؟»

⁨AuthN⁩ هویت را اثبات می‌کند—با رمز عبور، ⁨Passkey⁩، یا ⁨Token⁩. تا وقتی هویت تأیید نشده، حرف زدن از مجوز بی‌معنی است. ⁨AuthZ⁩ بعد از آن، روی همان هویت، دسترسی را ارزیابی می‌کند: ⁨Permission⁩ها، ⁨Scope⁩ها، و دسترسی به ⁨Resource⁩های مشخص.

ترتیب حیاتی است: همیشه اول ⁨AuthN⁩، بعد ⁨AuthZ⁩. اگر فقط هویت را بشناسید و مجوز را چک نکنید، هر کاربر لاگین‌شده می‌تواند به داده‌ی دیگران برسد. اگر بدون هویت معتبر مجوز بدهید، اصلاً نمی‌دانید تصمیم را برای چه کسی گرفته‌اید. حالا ببینیم این ترتیب روی مرز یک درخواست واقعی چطور اجرا می‌شود.

</div>
-->

---
layout: default
class: sc
section: Request Boundary
---

<div class="sc-kicker">Request Boundary</div>

# The Request Boundary: From Request to Resource

<div class="sc-lead">Authenticated identity alone must not grant universal access.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="10" y="70" width="150" height="90" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="85" y="105" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700" class="sc-mono">GET</text>
<text x="85" y="128" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="800">/invoices/123</text>
</g>
<path class="sc-in" style="--d:.12s" d="M168 115 H198" stroke="#5eead4" stroke-width="2" />
<polygon class="sc-in" style="--d:.12s" points="198,110 210,115 198,120" fill="#5eead4" />
<g class="sc-in" style="--d:.18s">
<rect x="218" y="40" width="210" height="150" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.6" />
<text x="323" y="68" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">AuthN</text>
<text x="323" y="98" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Validate Session / Token</text>
<text x="323" y="128" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Identity:</text>
<text x="323" y="150" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700" class="sc-mono">user_42 · tenant_a</text>
</g>
<path class="sc-in" style="--d:.28s" d="M436 115 H466" stroke="#f4c14a" stroke-width="2" />
<polygon class="sc-in" style="--d:.28s" points="466,110 478,115 466,120" fill="#f4c14a" />
<g class="sc-in" style="--d:.34s">
<rect x="486" y="40" width="210" height="150" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.6" />
<text x="591" y="68" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">AuthZ</text>
<text x="591" y="105" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Check ownership of</text>
<text x="591" y="130" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700" class="sc-mono">invoice_123</text>
<text x="591" y="158" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">tenant + owner scope</text>
</g>
<path class="sc-in" style="--d:.44s" d="M704 90 H740" stroke="#34d399" stroke-width="2" />
<path class="sc-in" style="--d:.44s" d="M704 140 H740" stroke="#fb7185" stroke-width="2" />
<g class="sc-in" style="--d:.5s">
<rect x="750" y="55" width="150" height="50" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="1.5" />
<text x="825" y="86" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Allow · 200</text>
<rect x="750" y="120" width="150" height="50" rx="12" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="1.5" />
<text x="825" y="151" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="800">Deny · 403</text>
</g>
</svg>

<div class="sc-card mt-2" style="padding: 0.65rem 1rem; text-align: center">
<div style="font-size: 0.95rem; color: #d5e0ee">Pipeline: <b style="color:#bae6fd">Request</b> → <b style="color:#99f6e4">AuthN → Identity</b> → <b style="color:#fde68a">AuthZ scope</b> → Allow / Deny</div>
</div>

<!--
<div dir="rtl">

روی مرز درخواست، اجرا معمولاً چندمرحله‌ای است. فرض کنید کلاینت می‌زند ⁨GET /invoices/123⁩. اول لایه‌ی ⁨AuthN⁩: ⁨Session⁩ یا ⁨Token⁩ را اعتبارسنجی می‌کنید و هویت را استخراج می‌کنید—مثلاً ⁨user_42⁩ در ⁨tenant_a⁩. تا این‌جا فقط فهمیده‌اید درخواست از طرف کیست؛ هنوز اجازه‌ای صادر نشده است.

بعد نوبت ⁨AuthZ⁩ است: آیا همین هویت اجازه‌ی دیدن ⁨invoice_123⁩ را دارد؟ مالکیت، تعلق به ⁨Tenant⁩، و ⁨Scope⁩ عملیات را چک می‌کنید. اگر بله، پاسخ ⁨200⁩ است؛ اگر هویت معتبر باشد ولی مالکیت یا محدوده‌ی مستأجر جور نباشد، ⁨403⁩.

نکته‌ی کلیدی: دانستن هویت به‌تنهایی نباید دسترسی جهانی به همه‌ی منابع بدهد. کاربر لاگین‌شده هنوز ممکن است اجازه‌ی همین فاکتور خاص را نداشته باشد. مرز درست یعنی ⁨Session/Token → Identity → AuthZ scope⁩؛ نه «لاگین کرده پس همه‌چیز آزاد است». این تفکیک، پایه‌ی دفاع در برابر دسترسی افقی بین کاربران و ⁨Tenant⁩هاست.

</div>
-->

---
layout: default
class: sc
section: AuthN Factors
---

<div class="sc-kicker">Authentication · Factors</div>

# Authentication Factors &amp; Modern Proofs

<div class="sc-lead">Three classical factors — and where biometrics actually live.</div>

<table class="sc-table flat mt-2" style="font-size: 0.98rem">
<thead>
<tr>
<th style="width:28%">Factor</th>
<th>Proof</th>
<th style="width:34%">Examples</th>
</tr>
</thead>
<tbody>
<tr class="sc-in" style="--d:.08s">
<td style="color:#99f6e4">Something you know</td>
<td>Shared secret recall</td>
<td>Password · PIN</td>
</tr>
<tr class="sc-in" style="--d:.16s">
<td style="color:#fde68a">Something you have</td>
<td>Possession of a device/key</td>
<td>Passkey · Security Key · Authenticator</td>
</tr>
<tr class="sc-in" style="--d:.24s">
<td style="color:#c7d2fe">Something you are</td>
<td>Biometric unlock locally</td>
<td>Fingerprint · Face unlock</td>
</tr>
</tbody>
</table>

<div class="sc-card sc-in mt-3" style="--d:.36s; padding: 0.85rem 1.05rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.68rem; padding: 0.06rem 0.45rem">WebAuthn / Passkey</div>
<div class="mt-2" style="font-size: 1.05rem; color: #99f6e4; font-weight: 700">Biometrics stay on the device</div>
<div class="sc-card-sub mt-1" style="font-size: 0.92rem; line-height: 1.4">
They unlock a local private key that signs a cryptographic challenge.
The biometric template is <b style="color:#eaf0f8">never sent to the server</b>.
</div>
</div>

<!--
<div dir="rtl">

سه عامل کلاسیک احراز هویت را مرور کنیم. «چیزی که می‌دانی» مثل رمز عبور یا ⁨PIN⁩. «چیزی که داری» مثل ⁨Passkey⁩، ⁨Security Key⁩، یا ⁨Authenticator⁩. و «چیزی که هستی» یعنی باز کردن قفل با زیست‌سنجی.

نکته‌ی مهم درباره‌ی ⁨WebAuthn⁩ و ⁨Passkey⁩: زیست‌سنجی روی دستگاه محلی می‌ماند. اثرش این است که کلید خصوصی محلی را آزاد می‌کند تا یک ⁨Challenge⁩ رمزنگاری را امضا کند. الگوی اثر انگشت یا چهره به سرور فرستاده نمی‌شود.

پس سرور امضای معتبر روی چالش را می‌بیند، نه خود زیست‌سنجی را. این همان دلیلی است که ⁨Passkey⁩ها هم قوی‌اند و هم حریم‌خصوصی بهتری نسبت به ارسال مستقیم اثر انگشت دارند. بعداً می‌بینیم این اثبات‌ها در چه روش‌های احراز هویتی به‌کار می‌روند.

</div>
-->

---
layout: default
class: sc
section: AuthN Methods
---

<div class="sc-kicker">Authentication · Methods</div>

# Authentication Methods &amp; Token Strategies

<div class="sc-lead">Match the proof to the client: Web SaaS, Mobile/API, Enterprise SSO, Service-to-Service.</div>

<table class="sc-table flat mt-1" style="font-size: 0.82rem">
<thead>
<tr>
<th style="width:22%">Method</th>
<th>Typical home</th>
<th style="width:42%">Notes</th>
</tr>
</thead>
<tbody>
<tr><td style="color:#99f6e4">Password Login</td><td>Web SaaS</td><td>Hash with Argon2id / bcrypt · never fast SHA-256 alone</td></tr>
<tr><td style="color:#99f6e4">Passkeys (WebAuthn)</td><td>Web / Mobile</td><td>Phishing-resistant cryptographic proof</td></tr>
<tr><td style="color:#fde68a">Session Cookies</td><td>Browser apps</td><td>Server-side session · HttpOnly · Secure</td></tr>
<tr><td style="color:#fde68a">Bearer Tokens</td><td>Mobile / API</td><td>JWT or opaque · Authorization: Bearer</td></tr>
<tr><td style="color:#c7d2fe">OAuth 2.0 / OIDC</td><td>Delegated access</td><td>OAuth = delegation · OIDC = identity layer</td></tr>
<tr><td style="color:#c7d2fe">SAML</td><td>Enterprise SSO</td><td>Common in corporate IdP integrations</td></tr>
<tr><td style="color:#a7f3d0">mTLS</td><td>Service-to-Service</td><td>Mutual certificate authentication</td></tr>
</tbody>
</table>

<!--
<div dir="rtl">

روش‌های احراز هویت را بر اساس نوع کلاینت دسته‌بندی کنید. برای ⁨Web SaaS⁩ هنوز ⁨Password Login⁩ رایج است—البته با هش قوی مثل ⁨Argon2id⁩ یا ⁨bcrypt⁩. ⁨Passkey⁩ مبتنی بر ⁨WebAuthn⁩ گزینه‌ی مدرن و مقاوم به ⁨Phishing⁩ است.

برای اپلیکیشن مرورگر، ⁨Session Cookie⁩ سمت‌سرور با پرچم‌های ⁨HttpOnly⁩ و ⁨Secure⁩ الگوی کلاسیک است. برای موبایل و ⁨API⁩، معمولاً ⁨Bearer Token⁩ می‌فرستید—⁨JWT⁩ یا ⁨Opaque⁩—در هدر ⁨Authorization: Bearer⁩.

در اکوسیستم سازمانی، ⁨OAuth 2.0⁩ برای تفویض دسترسی است و ⁨OpenID Connect⁩ لایه‌ی هویت روی آن است؛ این دو را قاطی نکنید. ⁨SAML⁩ هنوز در ⁨Enterprise SSO⁩ دیده می‌شود. بین سرویس‌ها، ⁨mTLS⁩ با گواهی دوطرفه هویت Caller و Receiver را ثابت می‌کند. انتخاب روش باید با نوع کلاینت و تهدید هم‌خوان باشد، نه مد روز.

</div>
-->

---
layout: default
class: sc
section: Login Flow
---

<div class="sc-kicker">Password Login · Production Pipeline</div>

# Inside a Production Password Login Flow

<div class="sc-lead">More than “match the password” — state, hashing, MFA, then session.</div>

<div class="sc-chips mt-3" style="gap: 0.4rem; flex-wrap: wrap; justify-content: center">
<span v-click class="sc-chip teal sc-step" style="font-size: 0.78rem"><span class="n">1</span> Submit Credentials</span>
<span class="muted" style="font-size: 1rem">→</span>
<span v-click class="sc-chip gold sc-step" style="font-size: 0.78rem"><span class="n">2</span> Account State &amp; Lock</span>
<span class="muted" style="font-size: 1rem">→</span>
<span v-click class="sc-chip sc-step" style="font-size: 0.78rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe"><span class="n">3</span> Hash Verify</span>
<span class="muted" style="font-size: 1rem">→</span>
<span v-click class="sc-chip sc-step" style="font-size: 0.78rem; border-color: rgba(216,180,254,0.5); color: #e9d5ff"><span class="n">4</span> MFA Challenge</span>
<span class="muted" style="font-size: 1rem">→</span>
<span v-click class="sc-chip good sc-step" style="font-size: 0.78rem"><span class="n">5</span> Create / Rotate Session</span>
</div>

<div class="sc-grid-2 mt-4" style="gap: 0.75rem">
<div v-click class="sc-card" style="padding: 0.85rem 1rem">
<div class="sc-card-title" style="font-size: 1.05rem; color: #c7d2fe">Hash verification</div>
<div class="sc-card-sub mt-2" style="font-size: 0.9rem; line-height: 1.45">
Use <b style="color:#99f6e4">Argon2id</b> or <b style="color:#99f6e4">bcrypt</b> (or scrypt).<br>
Fast hashes like <b style="color:#fda4af">SHA-256 alone</b> are the wrong tool for passwords.
</div>
</div>
<div v-click class="sc-card" style="padding: 0.85rem 1rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-card-title" style="font-size: 1.05rem; color: #fde68a">Before / after the hash</div>
<div class="sc-card-sub mt-2" style="font-size: 0.9rem; line-height: 1.45">
Check lockouts and account state first.<br>
Then MFA. Then create or rotate the session — don’t skip revocation-aware rotation.
</div>
</div>
</div>

<!--
<div dir="rtl">

لاگین رمز عبور در پروداکشن فقط «رمز را مقایسه کن» نیست. مسیر درست تقریباً این است: ارسال اعتبارنامه‌ها، بررسی وضعیت حساب و قفل بودن، تأیید هش، چالش ⁨MFA⁩، و در نهایت ساخت یا چرخش ⁨Session⁩.

قبل از هش، وضعیت حساب و ⁨Lockout⁩ را چک کنید تا حساب قفل‌شده یا غیرفعال را بی‌دلیل فشار ندهید. برای ذخیره‌ی رمز، از ⁨Argon2id⁩ یا ⁨bcrypt⁩—و در صورت نیاز ⁨scrypt⁩—استفاده کنید. هش‌های سریع مثل ⁨SHA-256⁩ به‌تنهایی برای رمز عبور ابزار اشتباه‌اند، چون حمله‌ی آفلاین را ارزان می‌کنند.

بعد از موفقیت رمز، ⁨MFA⁩ را اعمال کنید و تازه بعد از آن ⁨Session⁩ بسازید یا بچرخانید. این خط لوله همان چیزی است که لاگین اسباب‌بازی را از لاگین پروداکشن جدا می‌کند.

</div>
-->

---
layout: default
class: sc
section: AuthZ Models
---

<div class="sc-kicker">Authorization · Models</div>

# Authorization Models: From RBAC to Policy Engine

<div class="sc-lead">Real systems combine models — roles, attributes, relationships, lists, policies.</div>

<div class="mt-2" style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 0.55rem">
<div class="sc-card sc-in" style="--d:.06s; padding: 0.7rem 0.75rem">
<div class="sc-chip teal" style="font-size: 0.62rem; padding: 0.04rem 0.35rem">RBAC</div>
<div class="sc-card-title mt-2" style="font-size: 0.98rem">Roles</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem; line-height: 1.35">editor, admin → permission sets</div>
</div>
<div class="sc-card sc-in" style="--d:.1s; padding: 0.7rem 0.75rem">
<div class="sc-chip gold" style="font-size: 0.62rem; padding: 0.04rem 0.35rem">ABAC</div>
<div class="sc-card-title mt-2" style="font-size: 0.98rem">Attributes</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem; line-height: 1.35">dept, clearance, time, IP</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.7rem 0.75rem">
<div class="sc-chip" style="font-size: 0.62rem; padding: 0.04rem 0.35rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">ReBAC</div>
<div class="sc-card-title mt-2" style="font-size: 0.98rem">Relationships</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem; line-height: 1.35">owner_of, member_of, parent</div>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 0.7rem 0.75rem">
<div class="sc-chip" style="font-size: 0.62rem; padding: 0.04rem 0.35rem; border-color: rgba(251,113,133,0.45); color: #fda4af">ACL</div>
<div class="sc-card-title mt-2" style="font-size: 0.98rem">Per-resource</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem; line-height: 1.35">explicit allow/deny lists</div>
</div>
<div class="sc-card sc-in" style="--d:.22s; padding: 0.7rem 0.75rem; grid-column: span 2">
<div class="sc-chip good" style="font-size: 0.62rem; padding: 0.04rem 0.35rem">Policy</div>
<div class="sc-card-title mt-2" style="font-size: 0.98rem">OPA / Cedar</div>
<div class="sc-card-sub mt-1" style="font-size: 0.78rem; line-height: 1.35">central policy evaluation for complex rules</div>
</div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.4s; padding: 0.75rem 1rem; text-align: center">
<div style="font-size: 0.95rem; color: #d5e0ee">Example path: <b style="color:#99f6e4">RBAC</b> for coarse roles → <b style="color:#c7d2fe">ReBAC</b> for ownership → <b style="color:#a7f3d0">policy engine</b> for complex rules</div>
</div>

<!--
<div dir="rtl">

مدل‌های مجوزدهی را مثل جعبه‌ابزار ببینید، نه مذهب واحد. ⁨RBAC⁩ با نقش‌ها کار می‌کند: ⁨editor⁩ یا ⁨admin⁩ مجموعه‌ای از مجوزها می‌گیرند. ⁨ABAC⁩ تصمیم را از ویژگی‌ها می‌سازد—دپارتمان، سطح محرمانگی، زمان، یا ⁨IP⁩.

⁨ReBAC⁩ روی روابط تمرکز دارد: ⁨owner_of⁩، ⁨member_of⁩، سلسله‌مراتب والد. ⁨ACL⁩ لیست اجازه‌ی صریح روی هر منبع است. و مدل مبتنی بر سیاست با موتورهایی مثل ⁨OPA⁩ یا ⁨Cedar⁩ قوانین را متمرکز ارزیابی می‌کند.

سیستم‌های واقعی معمولاً ترکیب می‌کنند: نقش‌های درشت با ⁨RBAC⁩، مالکیت با ⁨ReBAC⁩، و قوانین پیچیده‌تر در موتور سیاست. مهم این است بدانید تصمیم مجوز روی چه معیاری گرفته می‌شود—نقش جهانی، ویژگی، رابطه، لیست منبع، یا سیاست.

</div>
-->

---
layout: default
class: sc
section: Resource Scope
---

<div class="sc-kicker">Authorization · Scope</div>

# Resource-Scoped Authorization: The Critical Check

<div class="sc-lead">Global roles are not enough — verify ownership and tenant boundaries.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.8rem">
<div class="sc-card bad sc-in" style="--d:.1s; padding: 0.9rem 1rem">
<div class="sc-chip bad" style="font-size: 0.68rem; padding: 0.06rem 0.45rem">Naive · BOLA / IDOR risk</div>
<pre class="sc-mono mt-3" style="margin:0; font-size:0.95rem; line-height:1.55; color:#fecaca; white-space:pre-wrap">if (user.hasRole("editor")) {
  // allow edit on any post
}</pre>
<div class="sc-card-sub mt-3" style="font-size: 0.85rem">Checks a global permission — ignores which resource</div>
</div>
<div class="sc-card good sc-in" style="--d:.22s; padding: 0.9rem 1rem">
<div class="sc-chip good" style="font-size: 0.68rem; padding: 0.06rem 0.45rem">Scoped · ownership + tenant</div>
<pre class="sc-mono mt-3" style="margin:0; font-size:0.88rem; line-height:1.55; color:#a7f3d0; white-space:pre-wrap">user.id == post.owner_id
&amp;&amp; user.tenant_id == post.tenant_id</pre>
<div class="sc-card-sub mt-3" style="font-size: 0.85rem">Ties the identity to this post and this tenant</div>
</div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.34s; padding: 0.7rem 1rem; border-color: rgba(244,193,74,0.4); text-align: center">
<div style="font-size: 0.95rem; color: #fde68a; font-weight: 700">Changing <span class="sc-mono">/posts/123</span> → <span class="sc-mono">/posts/456</span> must not bypass AuthZ</div>
</div>

<!--
<div dir="rtl">

اینجا جایی است که خیلی از سیستم‌ها می‌شکنند. فقط چک کردن نقش سراسری مثل ⁨user.hasRole("editor")⁩ کافی نیست. اگر نقش ویرایشگر دارید ولی مالکیت و مرز ⁨Tenant⁩ را روی همان منبع بررسی نکنید، با آسیب‌پذیری‌هایی مثل ⁨BOLA⁩ یا ⁨IDOR⁩ روبه‌رو می‌شوید.

چک درست منبع‌گراست: آیا ⁨user.id⁩ همان ⁨post.owner_id⁩ است و آیا ⁨user.tenant_id⁩ با ⁨post.tenant_id⁩ یکی است؟ نقش ممکن است بگوید «اصلاً مجاز به ویرایش هستی»، ولی ⁨Scope⁩ می‌گوید «روی کدام شیء و در کدام ⁨Tenant⁩».

اگر مهاجم فقط شناسه‌ی مسیر را عوض کند—از ⁨/posts/123⁩ به ⁨/posts/456⁩—و سیستم فقط نقش را ببیند، داده‌ی دیگران لو می‌رود. مجوز بدون محدوده‌ی منبع، مجوز نیست؛ یک سوراخ معماری است.

</div>
-->

---
layout: default
class: sc
section: HTTP Semantics
---

<div class="sc-kicker">HTTP Semantics</div>

# HTTP 401 Unauthorized vs HTTP 403 Forbidden

<div class="sc-lead">Naming is confusing — semantics are not: unknown identity vs known-but-denied.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.85rem">
<div class="sc-card sc-in" style="--d:.1s; padding: 1rem 1.1rem; border-color: rgba(125,211,252,0.45)">
<div class="sc-chip" style="font-size: 0.72rem; padding: 0.08rem 0.5rem; border-color: rgba(125,211,252,0.5); color: #bae6fd">401 Unauthorized</div>
<div class="sc-card-title mt-3" style="font-size: 1.2rem; color: #bae6fd">Identity unknown or unverified</div>
<div class="sc-card-sub mt-2" style="font-size: 0.9rem; line-height: 1.4">Missing, expired, or invalid credentials. AuthN failed or was not attempted.</div>
<pre class="sc-mono mt-3" style="margin:0; font-size:0.82rem; color:#93a6bd; line-height:1.45">{
  "status": 401,
  "title": "Unauthorized",
  "detail": "Valid Bearer token required"
}</pre>
</div>
<div class="sc-card sc-in" style="--d:.22s; padding: 1rem 1.1rem; border-color: rgba(251,113,133,0.45)">
<div class="sc-chip bad" style="font-size: 0.72rem; padding: 0.08rem 0.5rem">403 Forbidden</div>
<div class="sc-card-title mt-3" style="font-size: 1.2rem; color: #fda4af">Identity known, access denied</div>
<div class="sc-card-sub mt-2" style="font-size: 0.9rem; line-height: 1.4">AuthN succeeded. AuthZ rejected this action on this resource.</div>
<pre class="sc-mono mt-3" style="margin:0; font-size:0.82rem; color:#93a6bd; line-height:1.45">{
  "status": 403,
  "title": "Forbidden",
  "detail": "Not owner of invoice_123"
}</pre>
</div>
</div>

<!--
<div dir="rtl">

نام‌گذاری ⁨HTTP⁩ اینجا گیج‌کننده است، ولی معنا روشن است. ⁨401 Unauthorized⁩ یعنی هویت ناشناخته یا تأییدنشده: اعتبارنامه نیست، منقضی است، یا نامعتبر است. یعنی لایه‌ی ⁨AuthN⁩ شکست خورده یا اصلاً انجام نشده. پاسخ نمونه می‌تواند بگوید ⁨Valid Bearer token required⁩.

⁨403 Forbidden⁩ یعنی هویت را می‌شناسیم، ولی دسترسی رد شده. ⁨AuthN⁩ موفق بوده؛ ⁨AuthZ⁩ این عمل روی این منبع را مجاز ندانسته—مثلاً مالک ⁨invoice_123⁩ نیستید. اینجا مشکل «کیست» نیست؛ مشکل «اجازه دارد» است.

پس با وجود واژه‌ی ⁨Unauthorized⁩ در مشخصات ⁨401⁩، از نظر عملی آن را برای شکست هویت بگذارید و ⁨403⁩ را برای رد مجوز. کلاینت و مانیتورینگ وقتی این دو را درست ببینند، مسیر اصلاح را اشتباه نمی‌گیرند: برای ⁨401⁩ معمولاً دوباره احراز هویت، برای ⁨403⁩ درخواست دسترسی یا تغییر نقش—نه لزوماً لاگین دوباره.

</div>
-->

---
layout: default
class: sc
section: Safeguards
---

<div class="sc-kicker">Production · Safeguards</div>

# Production Safeguards: Edge Auth &amp; Operational Rules

<div class="sc-lead">Authenticate at the edge. Authorize at the operation. Deny by default.</div>

<svg viewBox="0 0 920 118" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="25" width="200" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="140" y="55" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Client</text>
<text x="140" y="75" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">browser / mobile / service</text>
</g>
<path d="M250 60 H300" stroke="#5eead4" stroke-width="2" />
<g class="sc-in" style="--d:.18s">
<rect x="310" y="25" width="240" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.6" />
<text x="430" y="55" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">API Gateway · AuthN</text>
<text x="430" y="75" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">validate token / session at edge</text>
</g>
<path d="M560 60 H610" stroke="#f4c14a" stroke-width="2" />
<g class="sc-in" style="--d:.28s">
<rect x="620" y="25" width="260" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="750" y="55" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Service / Resolver · AuthZ</text>
<text x="750" y="75" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">operation + resource scope</text>
</g>
</svg>

<div class="mt-2" style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 0.5rem">
<div class="sc-card sc-in" style="--d:.1s; padding: 0.6rem 0.7rem">
<div style="font-size: 0.88rem; font-weight: 700; color: #99f6e4; line-height: 1.35">Authenticate at edge, authorize at operation</div>
</div>
<div class="sc-card sc-in" style="--d:.12s; padding: 0.6rem 0.7rem">
<div style="font-size: 0.88rem; font-weight: 700; color: #fde68a; line-height: 1.35">Deny by default</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.6rem 0.7rem">
<div style="font-size: 0.88rem; font-weight: 700; color: #c7d2fe; line-height: 1.35">Validate on every request</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.6rem 0.7rem">
<div style="font-size: 0.88rem; font-weight: 700; color: #e9d5ff; line-height: 1.35">Step-up authentication</div>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 0.6rem 0.7rem; grid-column: span 2">
<div style="font-size: 0.88rem; font-weight: 700; color: #a7f3d0; line-height: 1.35">Revocation design</div>
</div>
</div>

<!--
<div dir="rtl">

قواعد عملیاتی پروداکشن را جدی بگیرید. هویت را در لبه—مثلاً ⁨API Gateway⁩—اعتبارسنجی کنید، ولی مجوز را نزدیک عملیات و منبع، داخل سرویس یا ⁨Resolver⁩، اعمال کنید. احراز هویت لبه، مجوز عملیات.

⁨Deny by default⁩: اگر قاعده‌ی اجازه‌ی صریح ندارید، رد کنید. روی هر درخواست، اعتبارسنجی سمت‌سرور انجام دهید؛ به وضعیت کلاینت اعتماد نکنید. برای کارهای حساس، ⁨Step-up authentication⁩ بخواهید—مثلاً ⁨MFA⁩ دوباره قبل از تغییر رمز یا انتقال پول.

و از روز اول برای ⁨Revocation⁩ طراحی کنید: خروج، ابطال ⁨Session⁩، لیست سیاه ⁨Token⁩، یا چرخش کلیدها. توکنی که تا انقضا بدون راه ابطال زنده بماند، در رخداد سرقت دردسرساز است. این پنج قاعده، اسکلت دفاع عملیاتی‌اند.

</div>
-->

---
layout: default
class: sc
section: Logging
---

<div class="sc-kicker">Observability · Audit</div>

# Security Event Logging &amp; Audit Trails

<div class="sc-lead">Log enough to investigate — never enough to become a credential leak.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.85rem">
<div class="sc-card good sc-in" style="--d:.1s; padding: 0.9rem 1rem">
<div class="sc-chip good" style="font-size: 0.68rem; padding: 0.06rem 0.45rem">What to log</div>
<div class="sc-list pros mt-3" style="gap: 0.35rem">
<div class="item" style="font-size: 0.9rem; padding: 0.45rem 0.7rem 0.45rem 2rem !important">AuthN success / failure</div>
<div class="item" style="font-size: 0.9rem; padding: 0.45rem 0.7rem 0.45rem 2rem !important">MFA events</div>
<div class="item" style="font-size: 0.9rem; padding: 0.45rem 0.7rem 0.45rem 2rem !important">Session revocation</div>
<div class="item" style="font-size: 0.9rem; padding: 0.45rem 0.7rem 0.45rem 2rem !important">403 denials</div>
<div class="item" style="font-size: 0.9rem; padding: 0.45rem 0.7rem 0.45rem 2rem !important">Role / permission changes</div>
</div>
</div>
<div class="sc-card bad sc-in" style="--d:.22s; padding: 0.9rem 1rem">
<div class="sc-chip bad" style="font-size: 0.68rem; padding: 0.06rem 0.45rem">What NEVER to log</div>
<div class="sc-list cons mt-3" style="gap: 0.35rem">
<div class="item" style="font-size: 0.9rem; padding: 0.45rem 0.7rem 0.45rem 2rem !important">Passwords</div>
<div class="item" style="font-size: 0.9rem; padding: 0.45rem 0.7rem 0.45rem 2rem !important">Tokens</div>
<div class="item" style="font-size: 0.9rem; padding: 0.45rem 0.7rem 0.45rem 2rem !important">Secrets</div>
<div class="item" style="font-size: 0.9rem; padding: 0.45rem 0.7rem 0.45rem 2rem !important">Sensitive PII</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

برای رسیدگی به حوادث امنیتی به ⁨Audit Trail⁩ نیاز دارید. چیزهایی که باید لاگ شوند: موفقیت و شکست ⁨AuthN⁩، رویدادهای ⁨MFA⁩، ابطال ⁨Session⁩، ردهای ⁨403⁩، و تغییر نقش یا مجوز. این‌ها به شما می‌گویند چه کسی، کی، از کدام مسیر، و چرا رد یا پذیرفته شد—بدون آن، تحقیق بعد از رخداد کور است.

و چیزهایی که هرگز نباید لاگ شوند: رمز عبور، ⁨Token⁩، ⁨Secret⁩ها، و ⁨PII⁩ حساس. اگر انبار لاگ پر از اعتبارنامه شود، خود لاگ به هدف حمله تبدیل می‌شود؛ دسترسی خواندن به لاگ‌ها تقریباً به اندازه‌ی دسترسی به پایگاه هویت خطرناک می‌شود.

لاگ امن یعنی شواهد کافی برای تحقیق، بدون تبدیل ذخیره‌ی لاگ به گاوصندوق لو‌رفته‌ی رمزها. این تعادل را در طراحی مشاهده‌پذیری از روز اول بنویسید، نه بعد از رخداد—و در بازبینی کد، هر لاگ نزدیک مسیر لاگین یا ⁨Gateway⁩ را از همین زاویه چک کنید.

</div>
-->

---
layout: default
class: sc
section: Pitfalls
---

<div class="sc-kicker">Pitfalls · Production</div>

# Common Architectural Mistakes

<div class="sc-lead">These keep showing up in real systems — treat them as review red flags.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.55rem 0.75rem">
<div class="sc-card bad sc-in" style="--d:.06s; padding: 0.7rem 0.85rem">
<div class="sc-card-title" style="font-size: 1rem; color: #fecaca">OAuth vs OIDC confusion</div>
<div class="sc-card-sub mt-1" style="font-size: 0.82rem">OAuth 2.0 delegates access; OpenID Connect asserts identity. Not the same job.</div>
</div>
<div class="sc-card bad sc-in" style="--d:.1s; padding: 0.7rem 0.85rem">
<div class="sc-card-title" style="font-size: 1rem; color: #fecaca">Trusting unverified JWTs</div>
<div class="sc-card-sub mt-1" style="font-size: 0.82rem">Always validate signature and claims — never decode-and-trust.</div>
</div>
<div class="sc-card bad sc-in" style="--d:.14s; padding: 0.7rem 0.85rem">
<div class="sc-card-title" style="font-size: 1rem; color: #fecaca">UI-only authorization</div>
<div class="sc-card-sub mt-1" style="font-size: 0.82rem">Hiding a button is not AuthZ. Enforce on the server.</div>
</div>
<div class="sc-card bad sc-in" style="--d:.18s; padding: 0.7rem 0.85rem">
<div class="sc-card-title" style="font-size: 1rem; color: #fecaca">Global role check isolation</div>
<div class="sc-card-sub mt-1" style="font-size: 0.82rem">Role without resource/tenant scope → BOLA / IDOR.</div>
</div>
<div class="sc-card bad sc-in" style="--d:.22s; padding: 0.7rem 0.85rem; grid-column: span 2">
<div class="sc-card-title" style="font-size: 1rem; color: #fecaca">Zero-trust internal service bypass</div>
<div class="sc-card-sub mt-1" style="font-size: 0.82rem">Do not assume mesh or private network traffic is automatically authorized. Authenticate and authorize internal callers too.</div>
</div>
</div>

<!--
<div dir="rtl">

چند اشتباه معماری مدام در پروداکشن تکرار می‌شوند. اول: قاطی کردن ⁨OAuth 2.0⁩ با ورود کاربر. ⁨OAuth⁩ تفویض دسترسی است؛ ⁨OpenID Connect⁩ لایه‌ی هویت است. «با ⁨OAuth⁩ لاگین کردیم» اغلب یعنی در واقع ⁨OIDC⁩ می‌خواستید.

دوم: اعتماد به ⁨JWT⁩ بدون اعتبارسنجی امضا و ⁨Claim⁩ها—فقط ⁨Decode⁩ کردن خطرناک است. سوم: مجوز فقط در رابط کاربری؛ مخفی کردن دکمه ⁨AuthZ⁩ نیست، باید سمت سرور اعمال شود.

چهارم: چک نقش سراسری بدون محدوده‌ی منبع و ⁨Tenant⁩. پنجم: دور زدن اعتماد صفر برای ترافیک داخلی؛ صرف بودن داخل ⁨Mesh⁩ یا شبکه‌ی خصوصی به‌معنی مجوز خودکار نیست. Caller داخلی هم باید احراز هویت و مجوز داشته باشد. این‌ها را در بازبینی طراحی مثل پرچم قرمز ببینید.

</div>
-->

---
layout: default
class: sc
section: Checklist
---

<div class="sc-kicker">Closing · Checklist</div>

# Summary &amp; Security Checklist

<div class="sc-lead">Key takeaways for every AuthN / AuthZ design review.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem 0.85rem">
<div class="sc-card good sc-in" style="--d:.06s; padding: 0.65rem 0.85rem">
<div style="font-size: 0.95rem"><b style="color:#fde68a">1.</b> AuthN before AuthZ — always</div>
</div>
<div class="sc-card good sc-in" style="--d:.1s; padding: 0.65rem 0.85rem">
<div style="font-size: 0.95rem"><b style="color:#fde68a">2.</b> Scope checks to resource + tenant</div>
</div>
<div class="sc-card good sc-in" style="--d:.14s; padding: 0.65rem 0.85rem">
<div style="font-size: 0.95rem"><b style="color:#fde68a">3.</b> 401 = identity · 403 = permission</div>
</div>
<div class="sc-card good sc-in" style="--d:.18s; padding: 0.65rem 0.85rem">
<div style="font-size: 0.95rem"><b style="color:#fde68a">4.</b> Edge AuthN · operation AuthZ</div>
</div>
<div class="sc-card good sc-in" style="--d:.22s; padding: 0.65rem 0.85rem">
<div style="font-size: 0.95rem"><b style="color:#fde68a">5.</b> Deny by default · validate every request</div>
</div>
<div class="sc-card good sc-in" style="--d:.26s; padding: 0.65rem 0.85rem">
<div style="font-size: 0.95rem"><b style="color:#fde68a">6.</b> Revocation · step-up · safe audit logs</div>
</div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.36s; padding: 0.9rem 1.1rem; border-color: rgba(244,193,74,0.5); text-align: center">
<div style="font-size: 1.05rem; color: #fde68a; font-weight: 700; line-height: 1.45">
Where in your system can a valid login still reach another tenant’s resource?
</div>
</div>

<!--
<div dir="rtl">

جمع‌بندی: ⁨AuthN⁩ هویت را ثابت می‌کند، ⁨AuthZ⁩ دسترسی را می‌سنجد، و ترتیبشان غیرقابل مذاکره است. روی هر درخواست، از ⁨Token⁩ یا ⁨Session⁩ به هویت، بعد به محدوده‌ی منبع و ⁨Tenant⁩ بروید—نه به اجازه‌ی جهانی.

چک‌لیست بازبینی طراحی شش‌تاست: اول ⁨AuthN⁩ بعد ⁨AuthZ⁩؛ چک محدوده‌ی منبع و مستأجر؛ معنای درست ⁨401⁩ و ⁨403⁩؛ احراز هویت در لبه و مجوز در عملیات؛ ⁨Deny by default⁩ و اعتبارسنجی سمت‌سرور روی هر درخواست؛ و در نهایت طراحی ⁨Revocation⁩، ⁨Step-up⁩ برای کارهای حساس، و لاگ ممیزی بدون نشت رمز و ⁨Token⁩.

سؤال پایانی برای سیستم خودتان: کجا یک لاگین معتبر هنوز می‌تواند به منبع ⁨Tenant⁩ دیگری برسد؟ همان نقطه، اولین جایی است که باید ⁨AuthZ⁩ منبع‌گرا را سفت کنید. ممنون که تا پایان همراه بودید—این چارچوب را روی طراحی بعدی‌تان اعمال کنید.

</div>
-->
