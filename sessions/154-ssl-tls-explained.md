---
theme: default
title: SSL/TLS Explained
info: |
  SSL/TLS Explained: Confidentiality, Integrity, and Authentication in
  Distributed Systems — System Design Fundamentals, Session 154.
  A Persian-narrated educational video covering the coffee-shop Wi-Fi threat
  model, SSL vs TLS history, where TLS sits in the stack, HTTP/2 and HTTP/3,
  hybrid cryptography, the TLS 1.3 1-RTT handshake, SNI/ALPN/ECH, ECDHE and
  forward secrecy, certificates and the chain of trust, ACME and short
  lifetimes, AEAD cipher suites, TLS 1.2 vs 1.3, 0-RTT replay risks, TLS
  termination topologies, mTLS and service meshes, production failures, and
  an engineering checklist. All slide text is English; speaker notes are Persian.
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
  ogTitle: SSL/TLS Explained — Confidentiality, Integrity, Authentication
  ogDescription: TLS handshake, certificates, AEAD, termination, and mTLS for system design
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 154</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Network Security</div>
<h1 style="font-size: 1.55rem; line-height: 1.12">SSL/TLS Explained<br><span style="color:#f4c14a">Confidentiality · Integrity · Authentication</span></h1>
<div class="mt-4 text-base muted leading-snug" style="max-width:26rem">
Secure transport for distributed systems on hostile networks
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 300" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="10" y="40" width="90" height="70" rx="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2"/>
    <text x="55" y="72" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Browser</text>
    <text x="55" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Coffee shop</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="108" :y1="75" :x2="145" :y2="75" color="#fb7185" :width="2" flow/>
    <rect x="150" y="40" width="90" height="70" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2"/>
    <text x="195" y="68" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Wi-Fi AP</text>
    <text x="195" y="90" text-anchor="middle" fill="#fecaca" style="font-size:10px">eavesdrop</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <ScArrow :x1="248" :y1="75" :x2="285" :y2="75" color="#fb7185" :width="2" flow/>
    <rect x="290" y="40" width="70" height="70" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185"/>
    <text x="325" y="72" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">ISP</text>
    <text x="325" y="92" text-anchor="middle" fill="#fecaca" style="font-size:10px">modify</text>
  </g>
  <g class="sc-in" style="--d:.34s">
    <ScArrow :x1="368" :y1="75" :x2="400" :y2="75" color="#93a6bd" :width="2"/>
    <rect x="405" y="40" width="45" height="70" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc"/>
    <text x="427" y="80" text-anchor="middle" fill="#c7d2fe" style="font-size:11px" font-weight="800">…</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <rect x="130" y="160" width="200" height="70" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2"/>
    <text x="230" y="192" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Origin Server</text>
    <text x="230" y="214" text-anchor="middle" fill="#93a6bd" style="font-size:11px">or a rogue impostor?</text>
  </g>
  <g class="sc-in" style="--d:.5s">
    <text x="230" y="270" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Plain HTTP = readable · mutable · forgeable</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی صد و پنجاه و چهارم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع امروز ⁨SSL/TLS Explained⁩ است: چطور ترافیک را روی شبکه‌ای که ذاتاً خصمانه است امن کنیم.

تصویر را ببینید—کافه‌ای با ⁨Wi-Fi⁩ عمومی. مرورگر شما درخواست ⁨HTTP⁩ ساده می‌فرستد. روتر کافه، ⁨ISP⁩، و هر گره‌ی میانی می‌توانند اعتبارنامه را بخوانند، پاسخ را عوض کنند، یا حتی خودشان را جای سرور جا بزنند. شبکه‌ی عمومی دوست شما نیست؛ هر واسط می‌تواند شنود کند، دستکاری کند، یا جعل هویت کند. در حدود دوازده تا پانزده دقیقه‌ی آینده سه هدف امنیتی، تاریخچه‌ی ⁨SSL⁩ و ⁨TLS⁩، هندشیک ⁨TLS 1.3⁩، گواهی‌ها، و معماری خاتمه‌ی ⁨TLS⁩ را قدم‌به‌قدم مرور می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Pillars
---

<div class="sc-kicker">Security Goals</div>

# The Three Security Pillars of TLS

<div class="sc-lead">Encryption alone is not enough — you need all three.</div>

<div class="sc-grid-3 mt-2" style="gap:0.75rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:1rem">
    <div class="sc-chip teal" style="font-size:0.72rem">1 · Confidentiality</div>
    <div class="sc-card-title mt-3" style="font-size:1.05rem">Nobody reads</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Payloads are opaque to Wi-Fi, ISP, and transit hops</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:1rem">
    <div class="sc-chip gold" style="font-size:0.72rem">2 · Integrity</div>
    <div class="sc-card-title mt-3" style="font-size:1.05rem">Nobody alters</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Bit flips and script injection fail cryptographic checks</div>
  </div>
  <div class="sc-card sc-in" style="--d:.22s; padding:1rem">
    <div class="sc-chip good" style="font-size:0.72rem">3 · Authentication</div>
    <div class="sc-card-title mt-3" style="font-size:1.05rem">Real server</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">You talk to the domain you intended — not an impostor</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨TLS⁩ سه ستون امنیتی می‌دهد. اول ⁨Confidentiality⁩: کسی در مسیر نباید محتوای پیام را بخواند. دوم ⁨Integrity⁩: کسی نباید پاسخ را عوض کند یا اسکریپت تزریق کند بدون اینکه گیرنده متوجه شود. سوم ⁨Authentication⁩: باید مطمئن باشید با سرور واقعی حرف می‌زنید، نه یک جعلی روی همان ⁨Wi-Fi⁩.

رمزنگاریِ صرف بدون احراز هویت کافی نیست—اگر کلید را با مهاجم رد‌وبدل کنید، همه‌چیز محرمانه می‌ماند ولی برای دشمن. بدون یکپارچگی هم مهاجم می‌تواند بیت‌ها را بچرخاند. هر سه با هم لازم‌اند. حالا ببینیم چرا هنوز مردم می‌گویند «⁨SSL certificate⁩» در حالی که پروتکل امروز ⁨TLS⁩ است.

</div>
-->

---
layout: default
class: sc
section: History
---

<div class="sc-kicker">Protocol History</div>

# SSL vs. TLS: Evolution and Protocol Status

<div class="sc-lead">Legacy name · modern baseline is TLS 1.2 and TLS 1.3 only</div>

<table class="sc-table mt-2" style="font-size:0.72rem">
  <thead>
    <tr>
      <th style="width:22%">Version</th>
      <th style="width:28%">Era</th>
      <th style="width:50%">Status</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.05s">
      <td style="color:#fecaca">SSL 2.0 / 3.0</td>
      <td>Netscape · 1990s</td>
      <td style="color:#fecaca">Deprecated — serious security flaws</td>
    </tr>
    <tr class="sc-in" style="--d:.1s">
      <td style="color:#fecaca">TLS 1.0 / 1.1</td>
      <td>IETF successors</td>
      <td style="color:#fecaca">Deprecated — do not enable in production</td>
    </tr>
    <tr class="sc-in" style="--d:.15s">
      <td style="color:#fde68a">TLS 1.2</td>
      <td>Still widely deployed</td>
      <td style="color:#fde68a">In use — only with modern cipher suites</td>
    </tr>
    <tr class="sc-in" style="--d:.2s">
      <td style="color:#a7f3d0">TLS 1.3</td>
      <td>Current standard</td>
      <td style="color:#a7f3d0">Preferred production baseline</td>
    </tr>
  </tbody>
</table>

<div class="sc-chip gold mt-3 sc-in" style="--d:.28s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.8rem">
  “SSL certificate” is a legacy label for a TLS certificate
</div>

<!--
<div dir="rtl" lang="fa">

⁨SSL⁩ یا ⁨Secure Sockets Layer⁩ را نت‌اسکیپ در دهه‌ی نود ساخت. نسخه‌های ⁨2.0⁩ و ⁨3.0⁩ هر دو منسوخ‌اند و نقص امنیتی جدی دارند. ⁨TLS⁩ یا ⁨Transport Layer Security⁩ جایگزین ⁨SSL⁩ شد؛ ولی ⁨TLS 1.0⁩ و ⁨1.1⁩ هم منسوخ شده‌اند.

خط مبنای پروداکشن امروز فقط ⁨TLS 1.2⁩ با رمزهای مدرن و ترجیحاً ⁨TLS 1.3⁩ است. وقتی فروشنده‌ای می‌گوید «گواهی ⁨SSL⁩»، معمولاً همان گواهی ⁨TLS⁩ است—یک نام قدیمی که در صنعت گیر کرده. از اسلاید بعد جایگاه ⁨TLS⁩ را در پشته‌ی شبکه می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Stack
---

<div class="sc-kicker">Network Stack</div>

# Where TLS Sits in the Network Stack

<div class="sc-lead"><b>HTTPS</b> = HTTP over TLS — agnostic to what rides above</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="80" y="20" width="760" height="48" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2"/>
    <text x="460" y="50" text-anchor="middle" fill="#bae6fd" style="font-size:16px" font-weight="800">Application — HTTP · gRPC · DB protocols · brokers · email</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="80" y="80" width="760" height="52" rx="12" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2.5"/>
    <text x="460" y="112" text-anchor="middle" fill="#fde68a" style="font-size:17px" font-weight="800">Security — TLS</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="80" y="144" width="760" height="42" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc"/>
    <text x="460" y="171" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="700">Transport — TCP</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="80" y="198" width="760" height="38" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
    <text x="460" y="223" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="700">Network — IP</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨TLS⁩ بین پروتکل کاربرد—مثل ⁨HTTP⁩—و لایه‌ی انتقال ⁨TCP⁩ می‌نشیند. ⁨HTTPS⁩ همان ⁨HTTP⁩ روی ⁨TLS⁩ است. مهم‌تر از نام وب: ⁨TLS⁩ نسبت به بار بی‌طرف است. همان لایه می‌تواند پایگاه‌داده، ⁨message broker⁩، ایمیل، یا میکروسرویس‌های داخلی را محافظت کند.

پس وقتی می‌گوییم «ترافیک را رمز کنیم»، یعنی یک لوله‌ی امن زیر پروتکل کاربرد می‌گذاریم، نه اینکه فقط مرورگر را امن کنیم. بعداً می‌بینیم ⁨HTTP/2⁩ و ⁨HTTP/3⁩ این الگو را کمی تغییر می‌دهند، و اینکه ⁨TLS⁩ چه چیزهایی را عمداً پنهان نمی‌کند.

</div>
-->

---
layout: default
class: sc
section: Boundaries
---

<div class="sc-kicker">Scope &amp; Limits</div>

# Modern Variations &amp; What TLS Does NOT Protect

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#99f6e4">Protocol variations</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">HTTP/2 typically runs over TLS</div>
    <div class="sc-card-sub mt-1" style="font-size:0.82rem">HTTP/3 embeds TLS 1.3 in QUIC over UDP</div>
    <div class="sc-card-sub mt-1" style="font-size:0.82rem">Not “TLS over TCP” in the classic sense</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.14s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">TLS does NOT hide / fix</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem; color:#fecaca">Packet timing · packet sizes</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem; color:#fecaca">Source / destination IP addresses</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem; color:#fecaca">Hostname via classic SNI (usually)</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem; color:#fecaca">SQLi · app authz bugs · data at rest</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

دو نکته‌ی مدرن: ⁨HTTP/2⁩ معمولاً روی ⁨TLS⁩ اجرا می‌شود. ⁨HTTP/3⁩ ⁨TLS 1.3⁩ را مستقیماً داخل ⁨QUIC⁩ روی ⁨UDP⁩ جا می‌دهد—دیگر مدل کلاسیک «⁨TLS⁩ روی ⁨TCP⁩» نیست.

و مرز امنیتی را شفاف بگوییم: ⁨TLS⁩ زمان‌بندی بسته، اندازه‌ی بسته، و آدرس‌های ⁨IP⁩ مبدأ و مقصد را پنهان نمی‌کند؛ و معمولاً نام میزبان از طریق ⁨SNI⁩ دیده می‌شود. جلوی ⁨SQL injection⁩، باگ مجوزدهی اپلیکیشن، یا سرقت داده روی دیسک سرور را هم نمی‌گیرد. ⁨TLS⁩ امنیت مسیر انتقال است، نه جایگزین منطق امن برنامه. حالا به خود رمزنگاری برویم.

</div>
-->

---
layout: default
class: sc
section: Crypto
---

<div class="sc-kicker">Cryptography</div>

# Symmetric vs. Public Key Cryptography

<div class="sc-lead">Speed versus safe key distribution on an untrusted network</div>

<div class="sc-grid-2 mt-2" style="gap:0.75rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.9rem">
    <div class="sc-chip teal" style="font-size:0.7rem">Symmetric</div>
    <div class="sc-card-title mt-2" style="font-size:1rem">One shared secret</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Very fast · encrypts all application data</div>
    <div class="sc-card-sub mt-1" style="font-size:0.82rem; color:#99f6e4">AES-GCM · ChaCha20-Poly1305</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem; color:#fecaca">Problem: how to share the key safely?</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.9rem">
    <div class="sc-chip gold" style="font-size:0.7rem">Asymmetric / Public Key</div>
    <div class="sc-card-title mt-2" style="font-size:1rem">Public + private pair</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Much slower · handshake duties</div>
    <div class="sc-card-sub mt-1" style="font-size:0.82rem; color:#fde68a">ECDHE · RSA / ECDSA signatures</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem; color:#a7f3d0">Solves key exchange &amp; identity proof</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

رمزنگاری متقارن یک کلید مشترک دارد، خیلی سریع است، و برای رمز کردن همه‌ی داده‌ی کاربرد استفاده می‌شود—مثل ⁨AES-GCM⁩ و ⁨ChaCha20-Poly1305⁩. مشکلش توزیع کلید روی شبکه‌ی غیرقابل‌اعتماد است: اگر کلید را باز بفرستید، شنودگر هم آن را دارد.

رمزنگاری کلید عمومی جفت کلید عمومی و خصوصی می‌سازد، خیلی کندتر است، و در هندشیک برای تبادل کلید و اثبات هویت سرور به کار می‌رود—⁨ECDHE⁩، امضای ⁨RSA⁩ یا ⁨ECDSA⁩. دوگانگی اینجاست: متقارن سریع ولی نمی‌تواند کلید را علنی به اشتراک بگذارد؛ نامتقارن مسئله‌ی اشتراک را حل می‌کند ولی برای حجم داده سنگین است. ⁨TLS⁩ هر دو را ترکیب می‌کند.

</div>
-->

---
layout: default
class: sc
section: Hybrid
---

<div class="sc-kicker">Architecture</div>

# The Hybrid TLS Architecture

<div class="sc-lead">Asymmetric handshake · then fast symmetric AEAD for every byte</div>

<svg viewBox="0 0 920 240" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="40" width="380" height="160" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2"/>
    <text x="230" y="80" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Phase 1 · Handshake</text>
    <text x="230" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Public-key crypto</text>
    <text x="230" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Authenticate server · agree on secrets</text>
    <text x="230" y="175" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">ECDHE · CertificateVerify</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="440" :y1="120" :x2="500" :y2="120" color="#5eead4" :width="2.5" flow/>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="520" y="40" width="360" height="160" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="2"/>
    <text x="700" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size:16px" font-weight="800">Phase 2 · Application Data</text>
    <text x="700" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Symmetric AEAD</text>
    <text x="700" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">High-throughput encrypted payloads</text>
    <text x="700" y="175" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">AES-GCM · ChaCha20-Poly1305</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

معماری دورگه‌ی ⁨TLS⁩ دقیقاً همین دو فاز است. فاز یک هندشیک: با رمزنگاری نامتقارن هویت سرور را ثابت می‌کنیم و روی کلید نشست توافق می‌کنیم. فاز دو داده‌ی کاربرد: همه‌ی بایت‌های بعدی با رمزنگاری متقارن سریع و احراز‌هویت‌شده—⁨AEAD⁩—می‌روند.

این ترکیب قدرت هر دو پارادایم را می‌گیرد: امنیت تبادل کلید بدون فرستادن راز روی سیم، و عملکرد بالا برای جریان واقعی ترافیک. حالا قدم‌به‌قدم هندشیک ⁨TLS 1.3⁩ را می‌بینیم که این توافق را در یک رفت‌وبرگشت انجام می‌دهد.

</div>
-->

---
layout: default
class: sc
section: Handshake
---

<div class="sc-kicker">TLS 1.3</div>

# The TLS 1.3 Handshake (1-RTT)

<div class="sc-lead">Keys computed right after ServerHello — then handshake messages encrypt</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <text x="120" y="28" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Client</text>
  <text x="800" y="28" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Server</text>
  <line x1="120" y1="40" x2="120" y2="265" stroke="#2a3f5c" stroke-width="1.5"/>
  <line x1="800" y1="40" x2="800" y2="265" stroke="#2a3f5c" stroke-width="1.5"/>

  <g v-click class="sc-in" style="--d:.04s">
    <ScArrow :x1="140" :y1="70" :x2="780" :y2="70" color="#7dd3fc" :width="2" flow/>
    <text x="460" y="58" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">1 · ClientHello — versions · ciphers · SNI · ALPN · key share</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <ScArrow :x1="780" :y1="115" :x2="140" :y2="115" color="#f4c14a" :width="2" flow/>
    <text x="460" y="103" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">2 · ServerHello — chosen version/ciphers · server key share</text>
    <text x="460" y="138" text-anchor="middle" fill="#99f6e4" style="font-size:11px">Shared secret now · later handshake msgs encrypted</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <ScArrow :x1="780" :y1="175" :x2="140" :y2="175" color="#a5b4fc" :width="2" flow/>
    <text x="460" y="163" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="700">3 · Certificate · CertificateVerify · Finished  (encrypted)</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <ScArrow :x1="140" :y1="225" :x2="780" :y2="225" color="#34d399" :width="2" flow/>
    <text x="460" y="213" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">4 · Client validates chain · verifies signature · Finished</text>
    <text x="460" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Finished covers full transcript → blocks tampering / downgrade</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

هندشیک ⁨TLS 1.3⁩ در یک رفت‌وبرگشت یا ⁨1-RTT⁩ تمام می‌شود. قدم یک: مرورگر ⁨ClientHello⁩ می‌فرستد با نسخه‌های پشتیبانی‌شده، الگوریتم‌ها، ⁨SNI⁩، ⁨ALPN⁩ برای ⁨http/1.1⁩ یا ⁨h2⁩، و سهم کلید خودش.

قدم دو: سرور ⁨ServerHello⁩ می‌فرستد، نسخه و رمز را انتخاب می‌کند و سهم کلیدش را می‌دهد. از همین لحظه هر دو راز مشترک را حساب می‌کنند و پیام‌های بعدی هندشیک رمز می‌شوند. قدم سه: سرور ⁨Certificate⁩ رمزشده، ⁨CertificateVerify⁩ با امضای کلید خصوصی، و ⁨Finished⁩ را می‌فرستد. قدم چهار: کلاینت زنجیره را چک می‌کند، امضا را می‌سنجد، و ⁨Finished⁩ خودش را می‌فرستد—محاسبه‌شده روی کل متن هندشیک تا دستکاری یا ⁨downgrade⁩ لو برود. بعد از این، داده‌ی کاربرد می‌تواند جریان یابد.

</div>
-->

---
layout: default
class: sc
section: ClientHello
---

<div class="sc-kicker">ClientHello Extensions</div>

# SNI, ALPN, and Encrypted Client Hello (ECH)

<div class="sc-grid-3 mt-2" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.8rem">
    <div class="sc-chip teal" style="font-size:0.68rem">SNI</div>
    <div class="sc-card-title mt-2" style="font-size:0.95rem">Server Name Indication</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Routes multi-tenant hosts to the right certificate</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem; color:#fecaca">Classic SNI is plaintext on the wire</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.8rem">
    <div class="sc-chip gold" style="font-size:0.68rem">ALPN</div>
    <div class="sc-card-title mt-2" style="font-size:0.95rem">App-Layer Protocol Negotiation</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Negotiate http/1.1 vs h2 during the handshake</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem; color:#fde68a">Avoids an extra round trip later</div>
  </div>
  <div class="sc-card sc-in" style="--d:.22s; padding:0.8rem">
    <div class="sc-chip good" style="font-size:0.68rem">ECH</div>
    <div class="sc-card-title mt-2" style="font-size:0.95rem">Encrypted Client Hello</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Hides the domain name from on-path observers</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem; color:#a7f3d0">Modern answer to SNI metadata leakage</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

داخل ⁨ClientHello⁩ چند افزونه‌ی مهم هست. ⁨SNI⁩ یا ⁨Server Name Indication⁩ به سرور چند‌مستأجری می‌گوید کدام دامنه را می‌خواهید تا گواهی درست را بیاورد—ولی در مدل کلاسیک، ⁨SNI⁩ روی سیم متن‌باز است و شنودگر می‌فهمد به کجا می‌روید.

⁨ALPN⁩ مذاکره‌ی پروتکل کاربرد است: ⁨http/1.1⁩ یا ⁨h2⁩، بدون یک رفت‌وبرگشت اضافه بعداً. ⁨Encrypted Client Hello⁩ یا ⁨ECH⁩ استاندارد مدرن‌تری است که نام دامنه را از دید ناظر مسیر پنهان می‌کند و نشت فراداده‌ی ⁨SNI⁩ را هدف می‌گیرد. حالا برویم سراغ ریاضیات شهودی ⁨ECDHE⁩.

</div>
-->

---
layout: default
class: sc
section: ECDHE
---

<div class="sc-kicker">Key Exchange</div>

# Ephemeral Diffie-Hellman (ECDHE)

<div class="sc-lead">Public halves travel · the shared secret never does</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="30" width="240" height="120" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="160" y="65" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Client</text>
    <text x="160" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Temp key pair</text>
    <text x="160" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:11px">priv_c · pub_c</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="640" y="30" width="240" height="120" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc"/>
    <text x="760" y="65" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Server</text>
    <text x="760" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Temp key pair</text>
    <text x="760" y="120" text-anchor="middle" fill="#93a6bd" style="font-size:11px">priv_s · pub_s</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="290" :y1="70" :x2="630" :y2="70" color="#f4c14a" :width="2" flow/>
    <text x="460" y="55" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">exchange pub_c ↔ pub_s</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="200" y="175" width="520" height="60" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2"/>
    <text x="460" y="200" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Both compute: local private + peer public → identical secret</text>
    <text x="460" y="222" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Attacker sees only public parts · ephemeral keys discarded after session</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨ECDHE⁩ را مهندسی‌محور ببینید، نه اثبات ریاضی محض. هر طرف یک جفت کلید موقت می‌سازد و فقط نیمه‌ی عمومی را می‌فرستد. هر کس کلید خصوصی خودش را با عمومی طرف مقابل ترکیب می‌کند و به یک راز مشترک یکسان می‌رسد—بدون اینکه خود راز هرگز روی شبکه برود.

مهاجم فقط بخش‌های عمومی را می‌بیند. کلیدهای موقتی بعد از پایان نشست دور ریخته می‌شوند. همین «موقتی بودن» پایه‌ی رازداری پیش‌رو است که در اسلاید بعد تعریف می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: PFS
---

<div class="sc-kicker">Forward Secrecy</div>

# Forward Secrecy (PFS)

<div class="sc-lead">Steal tomorrow’s long-term key — yesterday’s sessions stay sealed</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="40" width="250" height="100" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185"/>
    <text x="165" y="80" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Today</text>
    <text x="165" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Attacker records traffic</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="310" :y1="90" :x2="380" :y2="90" color="#93a6bd" :width="2"/>
    <rect x="390" y="40" width="250" height="100" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a"/>
    <text x="515" y="80" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">+1 year</text>
    <text x="515" y="110" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Steals server private key</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="660" :y1="90" :x2="720" :y2="90" color="#93a6bd" :width="2"/>
    <rect x="730" y="40" width="150" height="100" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2"/>
    <text x="805" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Still</text>
    <text x="805" y="110" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">opaque</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="120" y="175" width="680" height="55" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
    <text x="460" y="208" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Long-term key proves identity · session keys already discarded</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨Forward Secrecy⁩ یا ⁨PFS⁩ یعنی اگر مهاجم امروز ترافیک رمزشده را ضبط کند و سال بعد کلید خصوصی بلندمدت سرور را بدزدد، باز هم نمی‌تواند نشست‌های قدیمی را باز کند—چون کلیدهای نشست دیگر وجود ندارند.

کلید خصوصی بلندمدت هویت سرور را ثابت می‌کند، نه اینکه خودش کلید رمز داده‌ی نشست باشد. ⁨TLS 1.3⁩ رازداری پیش‌رو را اجباری کرده؛ در ⁨TLS 1.2⁩ باید سوئیت‌های ⁨ECDHE⁩ را انتخاب کنید تا به آن برسید. به همین دلیل تبادل کلید ایستای ⁨RSA⁩ از ⁨TLS 1.3⁩ کاملاً حذف شد. حالا ببینیم گواهی‌ها هویت را چگونه به کلید عمومی گره می‌زنند.

</div>
-->

---
layout: default
class: sc
section: Certs
---

<div class="sc-kicker">Certificates</div>

# Certificates: Binding Identity to Public Keys

<div class="sc-lead">A CA-signed document that maps domains to a public key</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="180" y="20" width="560" height="210" rx="18" fill="rgba(21,35,56,0.95)" stroke="#f4c14a" stroke-width="2"/>
    <text x="460" y="55" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">X.509 Certificate</text>
    <text x="260" y="95" fill="#93a6bd" style="font-size:13px">Valid domains (SAN)</text>
    <text x="560" y="95" fill="#eaf0f8" style="font-size:13px" font-weight="700">api.example.com</text>
    <text x="260" y="125" fill="#93a6bd" style="font-size:13px">Server public key</text>
    <text x="560" y="125" fill="#99f6e4" style="font-size:13px" font-weight="700">ECDSA / RSA</text>
    <text x="260" y="155" fill="#93a6bd" style="font-size:13px">Validity period</text>
    <text x="560" y="155" fill="#eaf0f8" style="font-size:13px" font-weight="700">Not Before → Not After</text>
    <text x="260" y="185" fill="#93a6bd" style="font-size:13px">Issuer (CA)</text>
    <text x="560" y="185" fill="#c7d2fe" style="font-size:13px" font-weight="700">Intermediate CA name</text>
    <text x="260" y="215" fill="#93a6bd" style="font-size:13px">CA digital signature</text>
    <text x="560" y="215" fill="#a7f3d0" style="font-size:13px" font-weight="700">Binds the fields above</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

گواهی دیجیتال مشکل جعل هویت را حل می‌کند: نام دامنه را به‌صورت رمزنگاری‌شده به یک کلید عمومی گره می‌زند. داخلش دامنه‌های معتبر، کلید عمومی سرور، بازه‌ی اعتبار، صادرکننده یعنی ⁨Certificate Authority⁩، و امضای همان ⁨CA⁩ را می‌بینید.

بدون این پیوند، هر کسی می‌تواند یک جفت کلید بسازد و بگوید «من ⁨api.example.com⁩ هستم». امضای ⁨CA⁩ به کلاینت می‌گوید یک مرجع مورد اعتماد این نگاشت را تأیید کرده. اسلاید بعد چک‌لیست اعتبارسنجی کلاینت را می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Validation
---

<div class="sc-kicker">Client Checks</div>

# What the Client Validates

<div class="sc-lead">A stolen public certificate is useless without the private key</div>

<div class="sc-grid-2 mt-1" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.05s; padding:0.7rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#bae6fd">Hostname · SAN</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Match requested host · CN is legacy</div>
  </div>
  <div class="sc-card sc-in" style="--d:.09s; padding:0.7rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#fde68a">Validity dates</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Not Before / Not After window</div>
  </div>
  <div class="sc-card sc-in" style="--d:.13s; padding:0.7rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#99f6e4">Chain to trusted root</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Unbroken path in the OS/browser trust store</div>
  </div>
  <div class="sc-card sc-in" style="--d:.17s; padding:0.7rem 0.85rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#c7d2fe">Usage &amp; algorithms</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Server auth flag · allowed sigs / key sizes</div>
  </div>
</div>

<div class="sc-chip gold mt-2 sc-in" style="--d:.24s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.78rem">
  Only the private-key holder can create a valid CertificateVerify signature · CRL/OCSP often fail open — prioritize key safety &amp; automated replacement
</div>

<!--
<div dir="rtl" lang="fa">

کلاینت چند چیز را چک می‌کند: تطبیق نام میزبان با ⁨SAN⁩—⁨Common Name⁩ میراثی است؛ تاریخ اعتبار؛ زنجیره تا ریشه‌ی مورد اعتماد؛ پرچم استفاده‌ی احراز هویت سرور؛ و الگوریتم‌ها و اندازه‌ی کلید مجاز. بعد ⁨CertificateVerify⁩ ثابت می‌کند طرف مقابل واقعاً کلید خصوصی متناظر را دارد.

گواهی عمومی دزدیده‌شده بدون کلید خصوصی بی‌ضرر است؛ فقط صاحب کلید خصوصی می‌تواند امضای معتبر هندشیک بسازد. درباره‌ی ابطال: ⁨CRL⁩ و ⁨OCSP⁩ در عمل اغلب ⁨fail open⁩ هستند—روی ابطال به‌عنوان دفاع اصلی حادثه حساب نکنید؛ ایمنی کلید خصوصی و جایگزینی خودکار اولویت دارند. حالا زنجیره‌ی اعتماد را ببینیم.

</div>
-->

---
layout: default
class: sc
section: Trust
---

<div class="sc-kicker">PKI</div>

# The Chain of Trust: Roots, Intermediates, and Leaves

<div class="sc-lead">Server must send leaf + intermediate — missing intermediates break headless clients</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="310" y="15" width="300" height="55" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2"/>
    <text x="460" y="40" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Root CA</text>
    <text x="460" y="58" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Offline · in OS / browser trust store</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <line x1="460" y1="70" x2="460" y2="95" stroke="#2a3f5c" stroke-width="2"/>
    <rect x="310" y="95" width="300" height="55" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2"/>
    <text x="460" y="120" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Intermediate CA</text>
    <text x="460" y="138" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Signed by Root · signs leaves</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <line x1="460" y1="150" x2="460" y2="175" stroke="#2a3f5c" stroke-width="2"/>
    <rect x="310" y="175" width="300" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="2"/>
    <text x="460" y="200" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Server Leaf Certificate</text>
    <text x="460" y="218" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Signed by Intermediate · served to clients</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سیستم‌عامل و مرورگرها انبار اعتماد ریشه‌ها را دارند. کلید ⁨Root CA⁩ معمولاً آفلاین و به‌شدت محافظت‌شده است. ریشه یک ⁨Intermediate CA⁩ را امضا می‌کند؛ آن واسطه گواهی برگ سرور را امضا می‌کند.

سرور باید هم برگ و هم واسطه را بفرستد تا کلاینت زنجیره‌ی بی‌گسست تا ریشه‌ی مورد اعتمادش را بسازد. قطعی رایج پروداکشن: فراموش کردن ارسال گواهی واسطه. مرورگر دسکتاپ گاهی واسطه را کش کرده، اما اپ موبایل و میکروسرویس‌های بی‌سر اغلب فوراً شکست می‌خورند. بعد می‌رسیم به عمر گواهی و تمدید خودکار.

</div>
-->

---
layout: default
class: sc
section: ACME
---

<div class="sc-kicker">Lifecycle</div>

# Certificate Expiry and Automated Renewal (ACME)

<div class="sc-lead">Shorter lifetimes shrink compromise windows — automation prevents outages</div>

<svg viewBox="0 0 920 240" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="30" width="200" height="80" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185"/>
    <text x="140" y="65" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Historic</text>
    <text x="140" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Years-long validity</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="255" :y1="70" :x2="300" :y2="70" color="#93a6bd" :width="2"/>
    <rect x="310" y="30" width="200" height="80" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="410" y="65" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Today</text>
    <text x="410" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:12px">~90 days (Let's Encrypt)</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="525" :y1="70" :x2="570" :y2="70" color="#93a6bd" :width="2"/>
    <rect x="580" y="30" width="300" height="80" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
    <text x="730" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Toward 2029</text>
    <text x="730" y="90" text-anchor="middle" fill="#93a6bd" style="font-size:12px">~47-day lifetimes</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="120" y="140" width="680" height="75" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
    <text x="460" y="172" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">ACME automation</text>
    <text x="460" y="198" text-anchor="middle" fill="#93a6bd" style="font-size:12px">cert-manager · cloud certificate managers · alert before expiry · test renewals</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

قدیم‌ها گواهی‌ها سال‌ها معتبر بودند. امروز ⁨Let's Encrypt⁩ حدود نود روز می‌دهد، و صنعت به سمت حدود چهل‌وهفت روز تا ۲۰۲۹ حرکت می‌کند تا پنجره‌ی افشای کلید به‌سرقت‌رفته کوچک‌تر شود.

تمدید دستی خطاست: گواهی منقضی خاموشی‌های گسترده می‌سازد. صدور خودکار با ⁨ACME⁩—مثل ⁨cert-manager⁩ در ⁨Kubernetes⁩ یا مدیران گواهی ابری—ضروری است. فقط صدور اول کافی نیست؛ هشدار خیلی قبل از انقضا و تست پایپ‌لاین تمدید هم لازم است. حالا برویم سراغ رمزنگاری داده‌ی در حال پرواز.

</div>
-->

---
layout: default
class: sc
section: AEAD
---

<div class="sc-kicker">In Flight</div>

# Authenticated Encryption (AEAD) in Flight

<div class="sc-lead">Confidentiality + integrity in one construct — bit-flips fail the tag</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="60" y="40" width="360" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2"/>
    <text x="240" y="75" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Encrypted Payload</text>
    <text x="240" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">AES-GCM · ChaCha20-Poly1305</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="450" y="40" width="220" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2"/>
    <text x="560" y="75" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Auth Tag</text>
    <text x="560" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">AEAD integrity</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="700" y="40" width="180" height="90" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2"/>
    <text x="790" y="75" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Bit flip</text>
    <text x="790" y="100" text-anchor="middle" fill="#fecaca" style="font-size:12px">→ drop conn</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="160" y="160" width="600" height="60" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc"/>
    <text x="460" y="196" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">AEAD = Authenticated Encryption with Associated Data</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨AEAD⁩ یعنی رمزنگاری احراز‌هویت‌شده با داده‌ی همراه. ⁨AES-GCM⁩ و ⁨ChaCha20-Poly1305⁩ هم محرمانگی می‌دهند هم یک تگ احراز هویت. اگر مهاجم یک بیت را بچرخاند، چک تگ شکست می‌خورد و اتصال قطع می‌شود—دیگر دستکاری خاموش ممکن نیست.

این همان یکپارچگی در پرواز است که ستون دوم ⁨TLS⁩ را عملی می‌کند. اسلاید بعد می‌بینیم چطور سوئیت‌های رمزی از رشته‌های پیچیده‌ی ⁨TLS 1.2⁩ به گزینه‌های ساده‌ی امن در ⁨TLS 1.3⁩ رسیدند.

</div>
-->

---
layout: default
class: sc
section: Suites
---

<div class="sc-kicker">Cipher Suites</div>

# Evolution of Cipher Suites: TLS 1.2 vs. TLS 1.3

<div class="sc-lead">TLS 1.3 removed insecure options and configuration footguns</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.85rem">
    <div class="sc-chip" style="font-size:0.68rem; border-color:rgba(251,113,133,0.45); color:#fecaca; background:rgba(251,113,133,0.1)">TLS 1.2 packed string</div>
    <div class="sc-card-sub mt-3 sc-mono" style="font-size:0.72rem; color:#fecaca; line-height:1.45">TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Key exchange · auth · cipher · hash all named</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem; color:#fecaca">Many legacy suites were vulnerable</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem; color:#93a6bd">RSA key exchange · CBC · RC4 · 3DES</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.14s; padding:0.85rem">
    <div class="sc-chip good" style="font-size:0.68rem">TLS 1.3 simplified</div>
    <div class="sc-card-sub mt-3 sc-mono" style="font-size:0.78rem; color:#a7f3d0; line-height:1.45">TLS_AES_128_GCM_SHA256</div>
    <div class="sc-card-sub mt-1 sc-mono" style="font-size:0.78rem; color:#a7f3d0">TLS_AES_256_GCM_SHA384</div>
    <div class="sc-card-sub mt-1 sc-mono" style="font-size:0.78rem; color:#a7f3d0">TLS_CHACHA20_POLY1305_SHA256</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Only AEAD cipher + hash · secure by default</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

در ⁨TLS 1.2⁩ یک رشته‌ی طولانی همه‌چیز را بسته‌بندی می‌کرد: تبادل کلید، احراز هویت، رمز، و هش—مثلاً ⁨TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384⁩. خیلی از سوئیت‌های قدیمی آسیب‌پذیر بودند: تبادل کلید ⁨RSA⁩ ایستا، ⁨CBC⁩، ⁨RC4⁩، ⁨3DES⁩.

⁨TLS 1.3⁩ سوئیت را ساده کرد تا فقط رمز ⁨AEAD⁩ و هش را مشخص کند—مثل ⁨TLS_AES_128_GCM_SHA256⁩، ⁨TLS_AES_256_GCM_SHA384⁩، و ⁨TLS_CHACHA20_POLY1305_SHA256⁩. هر گزینه‌ی باقی‌مانده به‌صورت پیش‌فرض امن است؛ دیگر تله‌ی پیکربندی برای انتخاب رمز ضعیف وجود ندارد. حالا مقایسه‌ی معماری کامل‌تر ⁨1.2⁩ و ⁨1.3⁩.

</div>
-->

---
layout: default
class: sc
section: Compare
---

<div class="sc-kicker">Version Comparison</div>

# TLS 1.2 vs. TLS 1.3: Architectural Comparison

<table class="sc-table mt-2" style="font-size:0.7rem">
  <thead>
    <tr>
      <th style="width:34%">Dimension</th>
      <th style="width:33%">TLS 1.2</th>
      <th style="width:33%">TLS 1.3</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.05s">
      <td>Handshake latency</td>
      <td style="color:#fecaca">2-RTT</td>
      <td style="color:#a7f3d0">1-RTT</td>
    </tr>
    <tr class="sc-in" style="--d:.1s">
      <td>Forward secrecy</td>
      <td style="color:#fde68a">Needs ECDHE suites</td>
      <td style="color:#a7f3d0">Mandatory</td>
    </tr>
    <tr class="sc-in" style="--d:.15s">
      <td>Certificates in transit</td>
      <td style="color:#fecaca">Visible</td>
      <td style="color:#a7f3d0">Encrypted</td>
    </tr>
    <tr class="sc-in" style="--d:.2s">
      <td>Weak primitives</td>
      <td style="color:#fecaca">CBC · RC4 · 3DES possible</td>
      <td style="color:#a7f3d0">Removed</td>
    </tr>
    <tr class="sc-in" style="--d:.25s">
      <td>Static RSA key exchange</td>
      <td style="color:#fecaca">Still configurable</td>
      <td style="color:#a7f3d0">Gone</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

از نظر مهندسی و تأخیر، مهاجرت به ⁨TLS 1.3⁩ برد واضحی دارد: دو رفت‌وبرگشت در برابر یک رفت‌وبرگشت، رازداری پیش‌رو اجباری، گواهی‌ها در مسیر رمزشده، و حذف کامل ابتدایی‌های ضعیف مثل ⁨CBC⁩ و ⁨RC4⁩ و ⁨3DES⁩ به‌همراه تبادل کلید ایستای ⁨RSA⁩.

⁨TLS 1.2⁩ هنوز با سوئیت‌های مدرن قابل‌قبول است، ولی سطح حمله و پیچیدگی پیکربندی بالاتر است. یک قابلیت خاص ⁨1.3⁩ هم هست که باید با احتیاط مصرف شود: ⁨0-RTT Resumption⁩.

</div>
-->

---
layout: default
class: sc
section: ZeroRTT
---

<div class="sc-kicker">Resumption</div>

# 0-RTT Resumption and Replay Attack Risks

<div class="sc-lead">Latency win for returning clients — only for idempotent requests</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="30" width="280" height="100" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="180" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Returning client</text>
    <text x="180" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Early data on first packet</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="340" :y1="80" :x2="400" :y2="80" color="#fb7185" :width="2" flow/>
    <rect x="410" y="30" width="220" height="100" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
    <text x="520" y="70" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Attacker</text>
    <text x="520" y="100" text-anchor="middle" fill="#fecaca" style="font-size:12px">Captures &amp; replays</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="40" y="160" width="400" height="70" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2"/>
    <text x="240" y="190" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">✓ Idempotent GET</text>
    <text x="240" y="212" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Safe early data</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="480" y="160" width="400" height="70" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2"/>
    <text x="680" y="190" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">✗ POST /transfer</text>
    <text x="680" y="212" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Never without app replay protection</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨0-RTT⁩ به کلاینت بازگشتی اجازه می‌دهد داده‌ی اولیه را همان بسته‌ی اول بفرستد—صرفه‌جویی بزرگ تأخیر، به‌ویژه برای موبایل. اما آسیب‌پذیری ⁨replay⁩ دارد: مهاجم می‌تواند همان درخواست را دوباره پخش کند.

پس ⁨0-RTT⁩ را فقط برای درخواست‌های ⁨idempotent⁩ مثل ⁨GET⁩های امن استفاده کنید؛ هرگز برای تراکنش مالی یا ⁨POST /transfer⁩ بدون محافظت ضد‌تکرار در لایه‌ی کاربرد. تأخیر کمتر ارزش ریسک دوباره‌اجرا شدن یک پرداخت را ندارد. حالا جای خاتمه‌ی ⁨TLS⁩ در معماری سیستم را ببینیم.

</div>
-->

---
layout: default
class: sc
section: Termination
---

<div class="sc-kicker">System Design</div>

# TLS Termination Topologies

<div class="sc-lead">Always name the termination point, re-encryption hops, and private-key owner</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <text x="230" y="28" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Legacy anti-pattern</text>
    <rect x="20" y="45" width="90" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="65" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="700">Client</text>
    <ScArrow :x1="120" :y1="70" :x2="160" :y2="70" color="#34d399" :width="2"/>
    <rect x="165" y="45" width="120" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="225" y="68" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">LB / CDN</text>
    <text x="225" y="84" text-anchor="middle" fill="#93a6bd" style="font-size:9px">TLS ends</text>
    <ScArrow :x1="295" :y1="70" :x2="335" :y2="70" color="#fb7185" :width="2"/>
    <rect x="340" y="45" width="100" height="50" rx="10" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
    <text x="390" y="75" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">HTTP plain</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <text x="690" y="28" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Zero-trust modern</text>
    <rect x="480" y="45" width="90" height="50" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="525" y="75" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="700">Client</text>
    <ScArrow :x1="580" :y1="70" :x2="620" :y2="70" color="#34d399" :width="2"/>
    <rect x="625" y="45" width="110" height="50" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="680" y="68" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">LB / Edge</text>
    <text x="680" y="84" text-anchor="middle" fill="#93a6bd" style="font-size:9px">terminate</text>
    <ScArrow :x1="745" :y1="70" :x2="785" :y2="70" color="#34d399" :width="2"/>
    <rect x="790" y="45" width="110" height="50" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
    <text x="845" y="68" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">Backend</text>
    <text x="845" y="84" text-anchor="middle" fill="#93a6bd" style="font-size:9px">re-encrypt</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="80" y="130" width="760" height="100" rx="14" fill="rgba(165,180,252,0.08)" stroke="#a5b4fc"/>
    <text x="460" y="165" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Terminate at NGINX · Envoy · Cloud LB · Ingress</text>
    <text x="460" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Simplifies certs · enables WAF · headers · routing</text>
    <text x="460" y="215" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Modern systems re-encrypt LB→backend and service↔service</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

خاتمه‌ی ⁨TLS⁩ روی ریورس‌پراکسی، ⁨load balancer⁩، یا ⁨CDN⁩—مثل ⁨NGINX⁩، ⁨Envoy⁩، ⁨Cloud LB⁩، ⁨Ingress⁩—مدیریت گواهی را ساده می‌کند و اجازه‌ی ⁨WAF⁩، تغییر هدر، و مسیریابی می‌دهد.

مدل قدیمی بعد از لبه ترافیک داخلی را ⁨HTTP⁩ ساده می‌گذاشت. معماری ⁨zero-trust⁩ مدرن از لبه تا نمونه‌ی پشتی و بین سرویس‌های داخلی دوباره رمز می‌کند. در طراحی سیستم همیشه بگویید ⁨TLS⁩ کجا تمام می‌شود، چند hop دوباره رمز می‌شود، و کلید خصوصی پیش کیست. بعد ⁨mTLS⁩ را برای هویت دو طرف می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: mTLS
---

<div class="sc-kicker">Mutual TLS</div>

# Mutual TLS (mTLS) for Internal Microservices

<div class="sc-lead">Both peers present certificates — common for service-to-service and partner APIs</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <text x="160" y="30" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Order Service</text>
  <text x="760" y="30" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Payment Service</text>
  <line x1="160" y1="42" x2="160" y2="230" stroke="#2a3f5c" stroke-width="1.5"/>
  <line x1="760" y1="42" x2="760" y2="230" stroke="#2a3f5c" stroke-width="1.5"/>
  <g v-click class="sc-in" style="--d:.04s">
    <ScArrow :x1="180" :y1="80" :x2="740" :y2="80" color="#7dd3fc" :width="2" flow/>
    <text x="460" y="68" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">ClientHello + client certificate intent</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <ScArrow :x1="740" :y1="125" :x2="180" :y2="125" color="#f4c14a" :width="2" flow/>
    <text x="460" y="113" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Server cert · requests client cert</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <ScArrow :x1="180" :y1="170" :x2="740" :y2="170" color="#34d399" :width="2" flow/>
    <text x="460" y="158" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Client Certificate · CertificateVerify · Finished</text>
  </g>
  <g v-click class="sc-in" style="--d:.04s">
    <rect x="260" y="195" width="400" height="40" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
    <text x="460" y="221" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Both identities verified · traffic may flow</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در ⁨TLS⁩ استاندارد فقط سرور احراز هویت می‌شود؛ کلاینت معمولاً در لایه‌ی کاربرد هویتش را ثابت می‌کند. ⁨mTLS⁩ هر دو طرف را در هندشیک با گواهی رمزنگاری می‌کند.

این الگو در ارتباط سرویس‌به‌سرویس میکروسرویس‌ها، ⁨API⁩ شرکا، و ناوگان دستگاه‌ها رایج است. سفارش و پرداخت قبل از عبور ترافیک، گواهی می‌دهند و امضا را می‌سنجند. مرز اعتماد صفر پیرامون شبکه را قوی‌تر می‌کند—ولی یک تمایز حیاتی باقی می‌ماند که اسلاید بعد روشن می‌کند.

</div>
-->

---
layout: default
class: sc
section: AuthZ
---

<div class="sc-kicker">Identity vs Policy</div>

# Identity vs. Authorization in mTLS

<div class="sc-lead">mTLS answers “who” — application policy answers “may they?”</div>

<svg viewBox="0 0 920 240" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="60" y="50" width="380" height="140" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2"/>
    <text x="250" y="95" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Step 1 · mTLS Handshake</text>
    <text x="250" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Cryptographic identity</text>
    <text x="250" y="158" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="700">“This is Order Service”</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="460" :y1="120" :x2="520" :y2="120" color="#f4c14a" :width="2.5" flow/>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="540" y="50" width="340" height="140" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2"/>
    <text x="710" y="95" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Step 2 · App Policy</text>
    <text x="710" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Authorization decision</text>
    <text x="710" y="158" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">“May Order call Refund?”</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تمایز حیاتی: ⁨mTLS⁩ فقط هویت همتا را ثابت می‌کند—مثلاً «این واقعاً ⁨Order Service⁩ است». اینکه آیا سفارش اجازه‌ی فراخوانی ⁨Refund⁩ را دارد، یک تصمیم سیاست لایه‌ی کاربرد است و جدا می‌ماند.

هویت رمزنگاری‌شده پیش‌نیاز مجوزدهی خوب است، ولی جایگزین آن نیست. اگر فقط ⁨mTLS⁩ روشن کنید و سیاست دسترسی ننویسید، هر سرویس معتبر داخل مش می‌تواند هر ⁨API⁩ای را بزند. حالا ببینیم در مقیاس بزرگ چطور گواهی‌های ⁨mTLS⁩ را بدون دردسر دستی مدیریت می‌کنند.

</div>
-->

---
layout: default
class: sc
section: Mesh
---

<div class="sc-kicker">Service Mesh</div>

# Managing mTLS at Scale with Service Meshes

<div class="sc-lead">Sidecars get short-lived certs — apps stay out of the crypto plumbing</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="30" width="420" height="190" rx="16" fill="rgba(21,35,56,0.9)" stroke="#a5b4fc" stroke-width="2"/>
    <text x="250" y="60" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Kubernetes Pod</text>
    <rect x="70" y="85" width="160" height="100" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="150" y="130" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">App</text>
    <text x="150" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:11px">business logic</text>
    <rect x="270" y="85" width="160" height="100" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="350" y="125" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Sidecar</text>
    <text x="350" y="148" text-anchor="middle" fill="#fde68a" style="font-size:12px">Envoy</text>
    <text x="350" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:11px">mTLS terminate</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="520" y="55" width="360" height="140" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="2"/>
    <text x="700" y="105" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Control Plane</text>
    <text x="700" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Istio · Linkerd</text>
    <text x="700" y="165" text-anchor="middle" fill="#99f6e4" style="font-size:12px">Issue &amp; rotate short-lived certs</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

توزیع دستی گواهی در ناوگان بزرگ میکروسرویس شکست می‌خورد—انقضا، نشت کلید، و ناهماهنگی اجتناب‌ناپذیر است. ⁨Service mesh⁩هایی مثل ⁨Istio⁩ و ⁨Linkerd⁩ با ⁨sidecar proxy⁩—معمولاً ⁨Envoy⁩—صدور و چرخش خودکار گواهی کوتاه‌عمر را انجام می‌دهند بدون اینکه کد برنامه عوض شود.

برنامه روی ⁨localhost⁩ حرف ساده‌تر می‌زند؛ پراکسی ⁨mTLS⁩ را هندل می‌کند. این همان اتوماسیونی است که برای عمر کوتاه گواهی‌ها ضروری شد. حالا به شکست‌های واقعی پروداکشن برگردیم—جایی که بیشتر حوادث از عملیات می‌آیند نه از شکستن الگوریتم.

</div>
-->

---
layout: default
class: sc
section: Failures
---

<div class="sc-kicker">Incidents</div>

# Top Production TLS Failures

<div class="sc-lead">Ops hygiene fails more often than cryptography does</div>

<div class="sc-grid-2 mt-2" style="gap:0.6rem">
  <div class="sc-card bad sc-in" style="--d:.05s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">1 · Expired certificate</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Manual renewal missed → widespread outage</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.1s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">2 · Missing intermediate</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Browsers may cache · apps &amp; services fail</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.15s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">3 · SAN hostname mismatch</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Cert for wrong name · clients reject</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.2s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fecaca">4 · Disabled verification</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Test shortcut leaks to prod · auth destroyed</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

چهار قطعی کلاسیک: گواهی منقضی، فراموشی گواهی واسطه، ناهماهنگی ⁨SAN⁩ با نام میزبان، و بدترین باگ برنامه—خاموش کردن اعتبارسنجی گواهی در کلاینت ⁨HTTP⁩ هنگام تست و نشت آن به پروداکشن، که احراز هویت را نابود می‌کند.

حملات ⁨downgrade⁩ هم وقتی پروتکل‌های قدیمی هنوز روشن‌اند رخ می‌دهند. در پست‌مورتم‌های واقعی، بهداشت پیکربندی و عملیات خیلی بیشتر از شکست الگوریتم‌های رمزنگاری مقصرند. اسلاید بعد یک چک‌لیست عملی برای سرور و توسعه‌دهنده است.

</div>
-->

---
layout: default
class: sc
section: Checklist
---

<div class="sc-kicker">Best Practices</div>

# Engineering Best Practices: Server &amp; Developer Checklist

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.85rem">
    <div class="sc-chip teal" style="font-size:0.7rem">Server / Ops</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Enforce TLS 1.2 / 1.3 only</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Strong keys: RSA-2048 min · ECDSA P-256</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">ACME automation + expiry alerts</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">HSTS cautiously (includeSubDomains / preload)</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Private keys in KMS / HSM</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.85rem">
    <div class="sc-chip gold" style="font-size:0.7rem">Developers</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Use platform TLS stacks — avoid DIY crypto</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Never skip certificate verification</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Disable legacy protocols &amp; weak suites</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">0-RTT only for idempotent paths</div>
    <div class="sc-card-sub mt-1" style="font-size:0.8rem">Specify termination + re-encrypt hops in designs</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

چک‌لیست عملی: سمت سرور فقط ⁨TLS 1.2⁩ و ⁨1.3⁩، کلید قوی حداقل ⁨RSA-2048⁩ یا ⁨ECDSA P-256⁩، اتوماسیون ⁨ACME⁩ و هشدار انقضا، ⁨HSTS⁩ با احتیاط برای ⁨includeSubDomains⁩ و ⁨preload⁩، و نگهداری کلید خصوصی در ⁨KMS⁩ یا ⁨HSM⁩.

سمت توسعه‌دهنده از پشته‌ی ⁨TLS⁩ پلتفرم استفاده کنید، هرگز اعتبارسنجی را رد نکنید، پروتکل و سوئیت قدیمی را خاموش کنید، ⁨0-RTT⁩ را محدود کنید، و در طراحی معماری نقطه‌ی خاتمه و hopهای رمز مجدد را صریح بنویسید. رمزنگاری خودساخته ننویسید. اسلاید آخر تصویر ذهنی یکپارچه را جمع می‌کند.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">Key Takeaways</div>

# Summary: Building Resilient and Secure Transport Layers

<div class="sc-grid-2 mt-1" style="gap:0.5rem">
  <div class="sc-card sc-in" style="--d:.05s; padding:0.6rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#bae6fd">1 · Three pillars</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Confidentiality · Integrity · Authentication</div>
  </div>
  <div class="sc-card sc-in" style="--d:.09s; padding:0.6rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#fde68a">2 · Hybrid crypto</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Asymmetric handshake → AEAD data path</div>
  </div>
  <div class="sc-card sc-in" style="--d:.13s; padding:0.6rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#99f6e4">3 · TLS 1.3 + PFS</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">1-RTT · ECDHE · encrypted certificates</div>
  </div>
  <div class="sc-card sc-in" style="--d:.17s; padding:0.6rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#c7d2fe">4 · Trust automation</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Chain of trust · ACME · short lifetimes</div>
  </div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.22s; padding:0.65rem 0.85rem; text-align:center">
  <div class="sc-card-title" style="font-size:0.9rem; color:#a7f3d0">5 · Design for zero-trust transit</div>
  <div class="sc-card-sub mt-1" style="font-size:0.78rem">Name termination · re-encrypt internals · mTLS proves identity · policy still authorizes</div>
</div>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی: سه ستون محرمانگی، یکپارچگی، احراز هویت؛ معماری دورگه با هندشیک نامتقارن و داده‌ی ⁨AEAD⁩؛ ⁨TLS 1.3⁩ با ⁨1-RTT⁩ و رازداری پیش‌رو؛ زنجیره‌ی اعتماد به‌همراه ⁨ACME⁩ و عمر کوتاه گواهی؛ و طراحی مسیر انتقال با ⁨zero-trust⁩—نقطه‌ی خاتمه مشخص، رمز مجدد داخلی، ⁨mTLS⁩ برای هویت، و سیاست جدا برای مجوز.

دفاع چندلایه، چرخه‌ی عمر خودکار، و رمزنگاری مسیر به‌عنوان پی‌ی معماری—نه وصله‌ی بعدی. ممنون که همراه بودید؛ تجربه‌ی قطعی گواهی یا پیکربندی ⁨TLS⁩تان را در نظرات بنویسید.

</div>
-->
