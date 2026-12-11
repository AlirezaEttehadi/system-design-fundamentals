---
theme: default
title: Peer-to-Peer (P2P) Architecture
info: |
  Peer-to-Peer (P2P) Architecture — System Design Fundamentals, Session 82.
  A Persian-narrated educational video covering the central-server bandwidth
  bottleneck, peer dual roles, BitTorrent chunks and swarms, rarest-first,
  discovery paradigms (Napster, Gnutella, DHT), Kademlia/Chord routing,
  bootstrapping, churn, Tit-for-Tat incentives, Sybil and integrity risks,
  WebRTC hybrid NAT traversal, real-world case studies, and when to adopt P2P.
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
  ogTitle: Peer-to-Peer (P2P) Architecture
  ogDescription: Distributed Resource Sharing, Swarms, DHTs, and Hybrid Networks
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 82</div>
<h1 style="font-size: 2.35rem; line-height: 1.05">Peer-to-Peer<br><span style="color:#99f6e4">(P2P) Architecture</span></h1>
<div class="mt-4 text-base muted leading-snug">Distributed Resource Sharing, Swarms,<br>DHTs, and Hybrid Networks</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Swarm</span>
<span class="sc-chip teal" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">DHT</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(125,211,252,0.5); color: #bae6fd">BitTorrent</span>
<span class="sc-chip good" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Hybrid</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <text x="110" y="28" text-anchor="middle" fill="#fda4af" style="font-size:13px" font-weight="800">Centralized</text>
    <circle cx="110" cy="120" r="28" fill="rgba(251,113,133,0.18)" stroke="#fb7185" stroke-width="2.2" />
    <text x="110" y="125" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Server</text>
    <circle cx="40" cy="210" r="16" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <circle cx="110" cy="240" r="16" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <circle cx="180" cy="210" r="16" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <line x1="110" y1="148" x2="48" y2="196" stroke="#fb7185" stroke-width="1.6" opacity="0.7" />
    <line x1="110" y1="148" x2="110" y2="224" stroke="#fb7185" stroke-width="1.6" opacity="0.7" />
    <line x1="110" y1="148" x2="172" y2="196" stroke="#fb7185" stroke-width="1.6" opacity="0.7" />
  </g>
  <g class="sc-in" style="--d:.22s">
    <text x="340" y="28" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Peer Mesh</text>
    <circle cx="300" cy="90" r="18" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
    <circle cx="390" cy="90" r="18" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
    <circle cx="270" cy="170" r="18" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
    <circle cx="345" cy="160" r="18" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
    <circle cx="415" cy="175" r="18" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
    <circle cx="320" cy="250" r="18" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
    <circle cx="400" cy="255" r="18" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
    <line x1="312" y1="100" x2="378" y2="100" stroke="#5eead4" stroke-width="1.4" opacity="0.65" />
    <line x1="290" y1="105" x2="278" y2="154" stroke="#5eead4" stroke-width="1.4" opacity="0.65" />
    <line x1="390" y1="108" x2="350" y2="145" stroke="#5eead4" stroke-width="1.4" opacity="0.65" />
    <line x1="390" y1="108" x2="410" y2="158" stroke="#5eead4" stroke-width="1.4" opacity="0.65" />
    <line x1="286" y1="178" x2="330" y2="168" stroke="#5eead4" stroke-width="1.4" opacity="0.65" />
    <line x1="360" y1="170" x2="400" y2="178" stroke="#5eead4" stroke-width="1.4" opacity="0.65" />
    <line x1="280" y1="186" x2="315" y2="235" stroke="#5eead4" stroke-width="1.4" opacity="0.65" />
    <line x1="355" y1="178" x2="330" y2="235" stroke="#5eead4" stroke-width="1.4" opacity="0.65" />
    <line x1="410" y1="192" x2="405" y2="238" stroke="#5eead4" stroke-width="1.4" opacity="0.65" />
    <line x1="338" y1="250" x2="382" y2="255" stroke="#5eead4" stroke-width="1.4" opacity="0.65" />
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام، خوش اومدید به جلسه‌ی هشتاد و دوم از ⁨System Design Fundamentals⁩. امروز می‌ریم سراغ یکی از قشنگ‌ترین الگوهای معماری: ⁨Peer-to-Peer⁩، همون همتا‌به‌همتا.

ببینید، این معماری چطور محدودیت شدید پهنای باند سرور مرکزی رو دور می‌زنه، و سیستم چطور بدون یه نقطه‌ی شکست وسط، ⁨scale⁩ می‌شه. تو راه هم به دردسرهای واقعی می‌رسیم: پیدا کردن داده، ⁨Churn⁩، امنیت، و سیستم‌های هیبریدی مثل ⁨WebRTC⁩. روی اسلاید هم چهار تا کلمه‌ی کلیدی رو می‌بینید: ⁨Swarm⁩، ⁨DHT⁩، ⁨BitTorrent⁩، و ⁨Hybrid⁩.

</div>
-->

---
layout: default
class: sc
section: Bottleneck
---

<div class="sc-kicker">Problem · Scale</div>

# The Central Server Bottleneck

<div class="sc-lead"><b>Scenario:</b> Releasing a New Linux OS · 4 GB × 1,000,000 users</div>

<div class="grid grid-cols-3 gap-3 mt-2">
  <div class="sc-card" style="padding:0.85rem 1rem; text-align:center">
    <div class="sc-card-sub" style="font-size:0.8rem">File size</div>
    <div class="sc-card-title mt-1" style="font-size:1.45rem; color:#bae6fd">4 GB</div>
  </div>
  <div class="sc-card" style="padding:0.85rem 1rem; text-align:center">
    <div class="sc-card-sub" style="font-size:0.8rem">Day-one downloaders</div>
    <div class="sc-card-title mt-1" style="font-size:1.45rem; color:#fde68a">1,000,000</div>
  </div>
  <div class="sc-card bad" style="padding:0.85rem 1rem; text-align:center">
    <div class="sc-card-sub" style="font-size:0.8rem">Outbound traffic</div>
    <div class="sc-card-title mt-1" style="font-size:1.25rem; color:#fda4af">~4 Petabytes</div>
    <div class="muted mt-1" style="font-size:0.75rem">~4,000,000 GB</div>
  </div>
</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-3" style="height:155px">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="app" :x="460" :y="55" :scale="0.85" label="Central server" :labelSize="12" state="hot" />
    <text x="460" y="105" text-anchor="middle" fill="#fb7185" style="font-size:11px" font-weight="700">saturated</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScGlyph kind="user" :x="80" :y="140" :scale="0.45" labelPos="none" />
    <ScGlyph kind="user" :x="160" :y="140" :scale="0.45" labelPos="none" />
    <ScGlyph kind="user" :x="240" :y="140" :scale="0.45" labelPos="none" />
    <ScGlyph kind="user" :x="680" :y="140" :scale="0.45" labelPos="none" />
    <ScGlyph kind="user" :x="760" :y="140" :scale="0.45" labelPos="none" />
    <ScGlyph kind="user" :x="840" :y="140" :scale="0.45" labelPos="none" />
    <text x="460" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:12px">1,000,000 download requests</text>
    <ScArrow :x1="120" :y1="120" :x2="420" :y2="70" color="#fb7185" :width="1.6" />
    <ScArrow :x1="200" :y1="120" :x2="430" :y2="75" color="#fb7185" :width="1.6" />
    <ScArrow :x1="280" :y1="120" :x2="435" :y2="80" color="#fb7185" :width="1.6" />
    <ScArrow :x1="640" :y1="120" :x2="490" :y2="80" color="#fb7185" :width="1.6" />
    <ScArrow :x1="720" :y1="120" :x2="495" :y2="75" color="#fb7185" :width="1.6" />
    <ScArrow :x1="800" :y1="120" :x2="500" :y2="70" color="#fb7185" :width="1.6" />
  </g>
</svg>

<div class="mt-1 grid grid-cols-3 gap-3">
  <div v-click class="sc-card bad" style="padding:0.65rem 0.85rem; font-size:0.88rem; color:#fda4af">Enormous bandwidth bills and infrastructure strain</div>
  <div v-click class="sc-card bad" style="padding:0.65rem 0.85rem; font-size:0.88rem; color:#fda4af">Every new user increases server load linearly</div>
  <div v-click class="sc-card" style="padding:0.65rem 0.85rem; font-size:0.88rem; color:#fde68a; border-color:rgba(244,193,74,0.4)">Idle client capacity: unused upload bandwidth &amp; disk</div>
</div>

<!--
<div dir="rtl" lang="fa">

فرض کنید می‌خواید یه توزیع لینوکس ۴ گیگابایتی رو روز اول منتشر کنید، و یه میلیون نفر هم‌زمان می‌خوان دانلودش کنن. توی معماری ⁨Client-Server⁩ سرورهات باید حدود ۴ پتابایت ترافیک خروجی بفرستن. یعنی حدود چهار میلیون گیگابایت. قبض پهنای باند وحشتناک می‌شه، زیرساخت تحت فشار می‌ره، و سرورها ممکنه داون بشن.

هر کاربر جدید فقط بار سرور رو خطی بالا می‌بره. جالب اینجاست که همون کاربر که داره دانلود می‌کنه، یه کم پهنای باند آپلود و یه کم دیسک خالی داره که توی مدل سنتی بیکار می‌مونه و هیچ ظرفیتی به شبکه اضافه نمی‌کنه.

</div>
-->

---
layout: default
class: sc
section: Definition
---

<div class="sc-kicker">Definition</div>

# What Is Peer-to-Peer Architecture?

<div class="sc-lead"><b>Core principle:</b> Participants (Peers) act as both clients and servers simultaneously</div>

<div class="grid grid-cols-2 gap-4 mt-2">
  <div class="sc-card bad" style="padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fda4af">Client-Server</div>
    <div class="sc-card-sub mt-1" style="font-size:0.85rem">More users = more server load &amp; degraded performance</div>
    <svg viewBox="0 0 360 150" class="sc-svg mt-2" style="height:130px">
      <circle cx="180" cy="40" r="22" fill="rgba(251,113,133,0.18)" stroke="#fb7185" stroke-width="2" />
      <text x="180" y="45" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">Server</text>
      <circle cx="80" cy="120" r="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
      <circle cx="180" cy="130" r="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
      <circle cx="280" cy="120" r="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
      <line x1="180" y1="62" x2="90" y2="108" stroke="#fb7185" stroke-width="1.5" opacity="0.7" />
      <line x1="180" y1="62" x2="180" y2="116" stroke="#fb7185" stroke-width="1.5" opacity="0.7" />
      <line x1="180" y1="62" x2="270" y2="108" stroke="#fb7185" stroke-width="1.5" opacity="0.7" />
    </svg>
  </div>
  <div class="sc-card good" style="padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Peer-to-Peer</div>
    <div class="sc-card-sub mt-1" style="font-size:0.85rem">More users = more total serving capacity</div>
    <svg viewBox="0 0 360 150" class="sc-svg mt-2" style="height:130px">
      <circle cx="100" cy="45" r="16" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
      <circle cx="260" cy="45" r="16" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
      <circle cx="70" cy="115" r="16" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
      <circle cx="180" cy="120" r="16" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
      <circle cx="290" cy="115" r="16" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
      <line x1="114" y1="52" x2="246" y2="52" stroke="#5eead4" stroke-width="1.4" opacity="0.7" />
      <line x1="95" y1="60" x2="80" y2="100" stroke="#5eead4" stroke-width="1.4" opacity="0.7" />
      <line x1="250" y1="60" x2="280" y2="100" stroke="#5eead4" stroke-width="1.4" opacity="0.7" />
      <line x1="110" y1="55" x2="168" y2="108" stroke="#5eead4" stroke-width="1.4" opacity="0.7" />
      <line x1="250" y1="55" x2="192" y2="108" stroke="#5eead4" stroke-width="1.4" opacity="0.7" />
      <line x1="86" y1="115" x2="164" y2="120" stroke="#5eead4" stroke-width="1.4" opacity="0.7" />
      <line x1="196" y1="120" x2="274" y2="115" stroke="#5eead4" stroke-width="1.4" opacity="0.7" />
    </svg>
  </div>
</div>

<div class="mt-3 sc-card" style="padding:0.75rem 1.1rem; text-align:center">
  <div style="font-size:0.95rem; color:#d5e0ee"><b style="color:#99f6e4">Resource sharing:</b> Bandwidth, storage, and computing power are distributed across peers</div>
</div>

<!--
<div dir="rtl" lang="fa">

توی ⁨Peer-to-Peer⁩ نقش‌ها عوض می‌شن. هر شرکت‌کننده، یا همون ⁨Peer⁩، هم‌زمان هم کلاینته هم سرور. پهنای باند، فضای ذخیره، و حتی توان پردازشی بین همین peerها پخش می‌شه.

برای همین توی ⁨Client-Server⁩ کاربر بیشتر یعنی بار بیشتر روی سرور و افت کیفیت. توی ⁨P2P⁩ کاربر بیشتر یعنی ظرفیت سرو کردن بیشتر برای کل شبکه. به این می‌گیم ⁨Scaling Inversion⁩. کاربر یه تکه از فایل رو که گرفت، همون لحظه می‌تونه برا بقیه ⁨share⁩ کنه.

</div>
-->

---
layout: default
class: sc
section: Comparison
---

<div class="sc-kicker">Comparison</div>

# Architectural Comparison

<table class="sc-table mt-2" style="font-size:0.84rem">
  <thead>
    <tr>
      <th>Dimension</th>
      <th>Client-Server</th>
      <th>Peer-to-Peer</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Roles</td>
      <td>Dedicated clients request, servers respond</td>
      <td>Every peer performs both roles</td>
    </tr>
    <tr>
      <td>Resource Provider</td>
      <td>The infrastructure operator</td>
      <td>All participating peers</td>
    </tr>
    <tr>
      <td>Adding Users</td>
      <td>Increases load on central servers</td>
      <td>Increases load, but simultaneously adds capacity</td>
    </tr>
    <tr>
      <td>Finding Data</td>
      <td>Direct query to a known server URL</td>
      <td>Distributed discovery across dynamic peers</td>
    </tr>
    <tr>
      <td>Operational Control</td>
      <td>Centralized governance and policy</td>
      <td>Fully distributed across untrusted nodes</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

بذارید این جدول رو با هم بخونیم، چون از اینجا به بعد کل طراحی رو شکل می‌ده.

نقش‌ها: توی ⁨Client-Server⁩ کلاینت فقط درخواست می‌ده و سرور جواب می‌ده. توی ⁨P2P⁩ هر peer هر دو کار رو می‌کنه.

کی منبع رو میاره؟ اون مدل، اپراتور زیرساخت. این مدل، همه‌ی peerهایی که توی شبکه‌ان.

کاربر جدید: اون‌ور فقط بار سرور مرکزی می‌ره بالا. این‌ور بار می‌ره بالا، ولی هم‌زمان ظرفیت هم اضافه می‌شه.

پیدا کردن داده: اون‌ور یه ⁨URL⁩ مشخص و پرس‌وجوی مستقیم. این‌ور اکتشاف توزیع‌شده بین peerهایی که مدام میان و می‌رن.

کنترل عملیاتی: اون‌ور سیاست و ⁨governance⁩ متمرکز. این‌ور کنترل پخشه روی گره‌هایی که بهشون اعتماد کامل ندارید.

</div>
-->

---
layout: default
class: sc
section: BitTorrent
---

<div class="sc-kicker">BitTorrent · Mechanics</div>

# How BitTorrent Works: Chunks &amp; Swarms

<div class="sc-lead"><b>Step-by-step distribution</b> from one file to a global swarm</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="20" y="20" width="200" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="1.8" />
    <text x="120" y="48" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">1 · File Chunking</text>
    <text x="120" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:11px">hundreds of KB → several MB</text>
    <rect x="30" y="110" width="36" height="28" rx="5" fill="rgba(125,211,252,0.15)" stroke="#7dd3fc" />
    <text x="48" y="129" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="700">1</text>
    <rect x="72" y="110" width="36" height="28" rx="5" fill="rgba(125,211,252,0.15)" stroke="#7dd3fc" />
    <text x="90" y="129" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="700">2</text>
    <rect x="114" y="110" width="36" height="28" rx="5" fill="rgba(125,211,252,0.15)" stroke="#7dd3fc" />
    <text x="132" y="129" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="700">3</text>
    <rect x="156" y="110" width="36" height="28" rx="5" fill="rgba(125,211,252,0.15)" stroke="#7dd3fc" />
    <text x="174" y="129" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="700">…</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="250" y="20" width="200" height="70" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.8" />
    <text x="350" y="48" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">2 · Metadata Hashing</text>
    <text x="350" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:11px">hash per chunk in .torrent</text>
    <text x="350" y="125" text-anchor="middle" fill="#a5b4fc" style="font-family:var(--slidev-font-mono); font-size:12px">SHA(chunk) → metadata</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="480" y="20" width="200" height="70" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="1.8" />
    <text x="580" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">3 · The Swarm</text>
    <text x="580" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:11px">peers sharing one file</text>
    <circle cx="530" cy="125" r="12" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
    <circle cx="580" cy="125" r="12" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
    <circle cx="630" cy="125" r="12" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="710" y="20" width="190" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.8" />
    <text x="805" y="48" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">4 · Parallel DL</text>
    <text x="805" y="70" text-anchor="middle" fill="#93a6bd" style="font-size:11px">piece 3 · DE · piece 40 · BR</text>
    <text x="805" y="125" text-anchor="middle" fill="#34d399" style="font-size:12px" font-weight="700">multi-geo peers</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="180" y="175" width="560" height="85" rx="14" fill="rgba(244,193,74,0.10)" stroke="#f4c14a" stroke-width="1.8" />
    <text x="460" y="210" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">5 · Immediate Relay</text>
    <text x="460" y="238" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Verified chunks are immediately made available to other peers</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨BitTorrent⁩ بهترین مثال عملی این معماریه. مسیر پخش فایل این‌جوریه.

اول فایل بزرگ ⁨chunk⁩ می‌شه؛ تکه‌هایی از چند صد کیلوبایت تا چند مگابایت. بعد متادیتا: توی فایل ⁨.torrent⁩ برای هر تکه یه هش رمزنگاری، مثلاً ⁨SHA⁩، ذخیره می‌شه.

بعد می‌رسیم به ⁨Swarm⁩: مجموعه‌ی peerهایی که دارن همون یک فایل رو با هم ⁨share⁩ می‌کنن. دانلود هم موازی و چندجغرافیاییه. کلاینت شما می‌تونه تکه‌ی سوم رو از آلمان بگیره و هم‌زمان تکه‌ی چهلم رو از برزیل.

و قدم آخر، ⁨immediate relay⁩: به محض اینکه صحت تکه تأیید شد، همون لحظه برای بقیه‌ی peerها در دسترس قرار می‌گیره.

</div>
-->

---
layout: default
class: sc
section: Swarm
---

<div class="sc-kicker">Swarm Dynamics</div>

# Swarm Dynamics &amp; Rarest-First

<div class="grid grid-cols-2 gap-4 mt-1">
  <div>
    <div class="sc-card good" style="padding:0.85rem 1rem; margin-bottom:0.7rem">
      <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Seeder</div>
      <div class="sc-card-sub mt-1" style="font-size:0.9rem">Possesses 100% of the file and continuously uploads</div>
    </div>
    <div class="sc-card" style="padding:0.85rem 1rem; border-color:rgba(125,211,252,0.45)">
      <div class="sc-card-title" style="font-size:1.05rem; color:#bae6fd">Leecher</div>
      <div class="sc-card-sub mt-1" style="font-size:0.9rem">Still downloading missing pieces while uploading acquired ones</div>
    </div>
  </div>
  <div class="sc-card" style="padding:0.85rem 1rem; border-color:rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fde68a">Rarest-First Heuristic</div>
    <ul class="mt-2" style="font-size:0.88rem; line-height:1.55; color:#d5e0ee; padding-left:1.1rem">
      <li>Prioritize pieces on the fewest peers</li>
      <li>Prevents rare-piece bottlenecks if that peer disconnects</li>
      <li>Rapidly spreads rare chunks across the swarm</li>
    </ul>
  </div>
</div>

<svg viewBox="0 0 920 145" class="sc-svg mt-3" style="height:130px">
  <g class="sc-in" style="--d:.08s">
    <text x="60" y="28" fill="#93a6bd" style="font-size:12px" font-weight="700">Piece availability</text>
    <rect x="60" y="50" width="140" height="50" rx="10" fill="rgba(52,211,153,0.18)" stroke="#34d399" stroke-width="2" />
    <text x="130" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Common</text>
    <text x="130" y="125" text-anchor="middle" fill="#93a6bd" style="font-size:11px">many copies</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="260" y="50" width="140" height="50" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.6" />
    <text x="330" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Common</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="460" y="50" width="140" height="50" rx="10" fill="rgba(251,113,133,0.18)" stroke="#fb7185" stroke-width="2.2" />
    <text x="530" y="80" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">RARE</text>
    <text x="530" y="125" text-anchor="middle" fill="#fb7185" style="font-size:11px" font-weight="700">priority target</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <ScArrow :x1="620" :y1="75" :x2="700" :y2="75" color="#f4c14a" :width="2.2" />
    <circle cx="740" cy="55" r="14" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" />
    <circle cx="780" cy="85" r="14" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" />
    <circle cx="820" cy="55" r="14" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" />
    <text x="780" y="125" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">many leechers race for it</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

توی دینامیک ⁨Swarm⁩ دو تا نقش پایه داریم. ⁨Seeder⁩ کسیه که صد درصد فایل رو داره و پیوسته آپلود می‌کنه. ⁨Leecher⁩ هنوز داره تکه‌های جاافتاده رو دانلود می‌کنه، ولی هم‌زمان تکه‌هایی که گرفته رو هم آپلود می‌کنه.

استراتژی باهوش بیت‌تورنت ⁨Rarest-First⁩ـه. کلاینت اول می‌ره سراغ تکه‌هایی که روی کمترین تعداد peer هستن. دو تا فایده داره. اگه تنها کسی که اون تکه‌ی کمیاب رو داره قطع بشه، فایل دست بقیه ناقص نمی‌مونه. و تکه‌های کمیاب خیلی سریع توی کل ⁨Swarm⁩ پخش می‌شن.

</div>
-->

---
layout: default
class: sc
section: Discovery
---

<div class="sc-kicker">Core Challenge</div>

# The Core Challenge: Locating Data

<div class="sc-lead"><b>The question:</b> How does a peer locate which other peers hold the requested file?</div>

<div class="grid grid-cols-3 gap-4 mt-3">
  <div class="sc-card" style="padding:1rem; text-align:center">
    <svg viewBox="0 0 200 100" class="sc-svg" style="height:90px">
      <circle cx="100" cy="35" r="18" fill="rgba(251,113,133,0.18)" stroke="#fb7185" stroke-width="2" />
      <text x="100" y="40" text-anchor="middle" fill="#fecaca" style="font-size:10px" font-weight="700">Index</text>
      <circle cx="45" cy="85" r="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
      <circle cx="100" cy="85" r="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
      <circle cx="155" cy="85" r="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
      <line x1="100" y1="53" x2="50" y2="76" stroke="#fb7185" stroke-width="1.3" opacity="0.7" />
      <line x1="100" y1="53" x2="100" y2="75" stroke="#fb7185" stroke-width="1.3" opacity="0.7" />
      <line x1="100" y1="53" x2="150" y2="76" stroke="#fb7185" stroke-width="1.3" opacity="0.7" />
    </svg>
    <div class="sc-card-title mt-1" style="font-size:1rem; color:#fda4af">1 · Centralized Index</div>
    <div class="sc-card-sub mt-1" style="font-size:0.82rem">Napster · central directory</div>
  </div>
  <div class="sc-card" style="padding:1rem; text-align:center">
    <svg viewBox="0 0 200 100" class="sc-svg" style="height:90px">
      <circle cx="100" cy="50" r="12" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" stroke-width="2" />
      <circle cx="40" cy="30" r="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
      <circle cx="160" cy="30" r="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
      <circle cx="40" cy="80" r="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
      <circle cx="160" cy="80" r="10" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
      <line x1="100" y1="50" x2="50" y2="35" stroke="#f4c14a" stroke-width="1.3" />
      <line x1="100" y1="50" x2="150" y2="35" stroke="#f4c14a" stroke-width="1.3" />
      <line x1="100" y1="50" x2="50" y2="75" stroke="#f4c14a" stroke-width="1.3" />
      <line x1="100" y1="50" x2="150" y2="75" stroke="#f4c14a" stroke-width="1.3" />
    </svg>
    <div class="sc-card-title mt-1" style="font-size:1rem; color:#fde68a">2 · Query Flooding</div>
    <div class="sc-card-sub mt-1" style="font-size:0.82rem">Early Gnutella · TTL broadcast</div>
  </div>
  <div class="sc-card good" style="padding:1rem; text-align:center">
    <svg viewBox="0 0 200 100" class="sc-svg" style="height:90px">
      <circle cx="100" cy="50" r="38" fill="none" stroke="#5eead4" stroke-width="1.6" stroke-dasharray="4 4" />
      <circle cx="100" cy="18" r="8" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
      <circle cx="140" cy="40" r="8" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
      <circle cx="130" cy="78" r="8" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
      <circle cx="70" cy="78" r="8" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
      <circle cx="60" cy="40" r="8" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
      <text x="100" y="54" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="800">DHT</text>
    </svg>
    <div class="sc-card-title mt-1" style="font-size:1rem; color:#99f6e4">3 · Distributed Hash Tables</div>
    <div class="sc-card-sub mt-1" style="font-size:0.82rem">Kademlia · structured routing</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

مهم‌ترین دردسر هر شبکه‌ی همتا‌به‌همتا این سواله: یه peer از کجا بفهمه کدوم peerهای دیگه فایل مورد نظرش رو دارن؟ توی ⁨Client-Server⁩ جواب ساده‌ست، می‌دونید فایل روی کدوم دامنه یا سروره. اینجا با میلیون‌ها کاربر که مدام وصل و قطع می‌شن طرفی.

توی تاریخ ⁨P2P⁩ سه تا راه اصلی در اومده و به ترتیب می‌ریم سراغشون. یک، ایندکس مرکزی، مثل ⁨Napster⁩. دو، ⁨Query Flooding⁩، مثل نسل‌های اولیه‌ی ⁨Gnutella⁩ با ⁨TTL⁩. سه، جدول درهم‌سازی توزیع‌شده، ⁨DHT⁩، با مسیریابی ساخت‌یافته مثل ⁨Kademlia⁩.

</div>
-->

---
layout: default
class: sc
section: Napster
---

<div class="sc-kicker">Discovery · Approach 1</div>

# Approach 1: Centralized Index (Napster)

<div class="sc-lead"><b>Fast lookups</b> · but discovery stays centralized</div>

<svg viewBox="0 0 920 220" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="user" :x="80" :y="110" :scale="0.7" label="Peer A" :labelSize="12" />
    <ScGlyph kind="app" :x="320" :y="60" :scale="0.75" label="Central Index" :labelSize="12" state="hot" />
    <ScGlyph kind="user" :x="560" :y="160" :scale="0.65" label="Peer B" :labelSize="12" />
    <ScGlyph kind="user" :x="720" :y="80" :scale="0.65" label="Peer D" :labelSize="12" />
    <ScArrow :x1="120" :y1="100" :x2="280" :y2="65" color="#7dd3fc" :width="2" flow label="1 · query" :ly="-14" :labelSize="11" />
    <ScArrow :x1="360" :y1="70" :x2="500" :y2="70" color="#f4c14a" :width="1.8" label="IPs" :ly="-12" :labelSize="11" />
    <text x="430" y="55" fill="#fde68a" style="font-size:11px">B, D</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="120" :y1="125" :x2="520" :y2="155" color="#5eead4" :width="2.2" flow label="2 · direct P2P transfer" :ly="16" :labelSize="12" />
  </g>
</svg>

<div class="grid grid-cols-2 gap-4 mt-2">
  <div class="sc-card" style="padding:0.75rem 1rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#bae6fd">Mechanism</div>
    <div class="sc-card-sub mt-1" style="font-size:0.85rem; line-height:1.45">Peers register files → client queries index → server returns peer IPs → transfer is direct P2P</div>
  </div>
  <div class="sc-card bad" style="padding:0.75rem 1rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fda4af">Critical Weakness · SPOF</div>
    <div class="sc-card-sub mt-1" style="font-size:0.85rem; line-height:1.45">Discovery is centralized · vulnerable to outages and legal shutdowns (Napster, 2001)</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

رویکرد اول رو ⁨Napster⁩ پیاده کرد: ایندکس مرکزی. فایل‌ها روی سیستم خود کاربرها می‌مونن. مکانیزمش اینه: peer فایل‌هاش رو توی ایندکس ثبت می‌کنه، کلاینت از ایندکس می‌پرسه، سرور ⁨IP⁩ همون peerها رو برمی‌گردونه، و خود انتقال فایل مستقیم و ⁨P2P⁩ انجام می‌شه. جستجو سریعه.

ولی کشف داده متمرکز می‌مونه. سرور مرکزی ⁨Single Point of Failure⁩ـه. هم با قطعی از کار می‌افته، هم با بستن حقوقی. ⁨Napster⁩ سال ۲۰۰۱ دقیقاً با همین تعطیلی حقوقی کل شبکه‌ش خوابید.

</div>
-->

---
layout: default
class: sc
section: Gnutella
---

<div class="sc-kicker">Discovery · Approach 2</div>

# Approach 2: Query Flooding (Early Gnutella)

<div class="sc-lead"><b>Pure decentralization</b> · neighbors forward queries with TTL limits</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <circle cx="100" cy="125" r="22" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" stroke-width="2.2" />
    <text x="100" y="130" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">You</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <circle cx="280" cy="55" r="18" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" />
    <circle cx="280" cy="125" r="18" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" />
    <circle cx="280" cy="195" r="18" fill="rgba(125,211,252,0.16)" stroke="#7dd3fc" />
    <line x1="122" y1="115" x2="262" y2="60" stroke="#f4c14a" stroke-width="1.8" />
    <line x1="122" y1="125" x2="262" y2="125" stroke="#f4c14a" stroke-width="1.8" />
    <line x1="122" y1="135" x2="262" y2="190" stroke="#f4c14a" stroke-width="1.8" />
    <text x="190" y="40" fill="#fde68a" style="font-size:12px" font-weight="700">TTL = 3</text>
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <circle cx="460" cy="30" r="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <circle cx="460" cy="70" r="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <circle cx="460" cy="105" r="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <circle cx="460" cy="145" r="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <circle cx="460" cy="180" r="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <circle cx="460" cy="220" r="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <line x1="298" y1="55" x2="446" y2="35" stroke="#7dd3fc" stroke-width="1.4" opacity="0.8" />
    <line x1="298" y1="55" x2="446" y2="70" stroke="#7dd3fc" stroke-width="1.4" opacity="0.8" />
    <line x1="298" y1="125" x2="446" y2="110" stroke="#7dd3fc" stroke-width="1.4" opacity="0.8" />
    <line x1="298" y1="125" x2="446" y2="145" stroke="#7dd3fc" stroke-width="1.4" opacity="0.8" />
    <line x1="298" y1="195" x2="446" y2="185" stroke="#7dd3fc" stroke-width="1.4" opacity="0.8" />
    <line x1="298" y1="195" x2="446" y2="215" stroke="#7dd3fc" stroke-width="1.4" opacity="0.8" />
    <text x="370" y="18" fill="#bae6fd" style="font-size:12px" font-weight="700">TTL = 2</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="560" y="70" width="320" height="110" rx="14" fill="rgba(251,113,133,0.10)" stroke="#fb7185" stroke-width="1.8" />
    <text x="720" y="105" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">Message storm</text>
    <text x="720" y="130" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">5 neighbors × TTL=7 → tens of thousands</text>
    <text x="720" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Rare files beyond TTL radius: never found</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

رویکرد دوم، غیرمتمرکز خالص، ⁨Query Flooding⁩ توی ⁨Gnutella⁩ اولیه بود. سرور مرکزی حذف شد. شما یه فایل رو سرچ می‌کردید، درخواست می‌رفت پیش چند تا همسایه‌ی مستقیم، و اونا هم پیام رو برای همسایه‌های خودشون ⁨forward⁩ می‌کردن.

برای اینکه لوپ بی‌نهایت نشه، یه ⁨TTL⁩ گذاشتن. هر پرش یک واحد کم می‌شه، به صفر که رسید پیام می‌میره. مشکلش طوفان پیام و هدررفت شدید پهنای بانده. و اگه فایل کمیاب بیرون از شعاع ⁨TTL⁩ باشه، هیچ‌وقت پیدا نمی‌شه.

</div>
-->

---
layout: default
class: sc
section: DHT
---

<div class="sc-kicker">Discovery · Approach 3</div>

# Approach 3: Distributed Hash Tables (DHT)

<div class="sc-lead"><b>Distributed key-value store</b> partitioned across participating peers</div>

<div class="grid grid-cols-2 gap-4 mt-2">
  <div class="sc-card" style="padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#bae6fd">Addressing Scheme</div>
    <ul class="mt-2" style="font-size:0.9rem; line-height:1.55; color:#d5e0ee; padding-left:1.1rem">
      <li>Every peer receives a unique Node ID</li>
      <li>Every file/resource gets a cryptographic hash ID</li>
    </ul>
    <div class="mt-3" style="font-family:var(--slidev-font-mono); font-size:0.82rem; color:#99f6e4; background:rgba(7,16,24,0.65); padding:0.7rem; border-radius:10px">
      File Hash → List of Peer IPs
    </div>
  </div>
  <div>
    <div class="sc-card good" style="padding:0.85rem 1rem; margin-bottom:0.7rem">
      <div class="sc-card-title" style="font-size:1rem; color:#a7f3d0">What is stored?</div>
      <div class="sc-card-sub mt-1" style="font-size:0.88rem">Pointer records — not the 4 GB file itself</div>
    </div>
    <div class="sc-card" style="padding:0.85rem 1rem; border-color:rgba(244,193,74,0.4)">
      <div class="sc-card-title" style="font-size:1rem; color:#fde68a">Lookup cost</div>
      <div class="sc-card-sub mt-1" style="font-size:0.88rem">Converges in $O(\log_2 n)$ steps</div>
    </div>
  </div>
</div>

<svg viewBox="0 0 920 120" class="sc-svg mt-3" style="height:105px">
  <g class="sc-in" style="--d:.1s">
    <circle cx="460" cy="60" r="48" fill="none" stroke="#5eead4" stroke-width="1.8" stroke-dasharray="5 4" />
    <circle cx="460" cy="20" r="10" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
    <circle cx="510" cy="45" r="10" fill="rgba(244,193,74,0.25)" stroke="#f4c14a" />
    <circle cx="500" cy="90" r="10" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
    <circle cx="420" cy="90" r="10" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
    <circle cx="410" cy="45" r="10" fill="rgba(94,234,212,0.2)" stroke="#5eead4" />
    <text x="560" y="50" fill="#fde68a" style="font-size:12px" font-weight="700">key owner</text>
    <text x="200" y="55" fill="#93a6bd" style="font-size:13px">Key space maps file hashes → responsible nodes</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

رویکرد سوم و مدرن‌ترینش ⁨DHT⁩ـه: یه ⁨key-value store⁩ توزیع‌شده که بین peerهای شرکت‌کننده پارتیشن شده. مثل یه ⁨Hash Map⁩ که داده‌هاش روی میلیون‌ها کامپیوتر پخشه.

آدرس‌دهی این‌جوریه. هر peer یه ⁨Node ID⁩ یکتا می‌گیره. هر فایل هم یه شناسه‌ی هش رمزنگاری داره. چیزی که ذخیره می‌شه خود فایل ۴ گیگابایتی نیست. یه رکورد اشاره‌گره: هش فایل می‌ره به لیست ⁨IP⁩ peerهایی که اون فایل رو دارن.

هزینه‌ی جستجو لگاریتمیه و توی حدود ⁨O(log₂ n)⁩ گام جمع می‌شه.

</div>
-->

---
layout: default
class: sc
section: Routing
---

<div class="sc-kicker">DHT Routing</div>

# DHT Routing Mechanics: Logarithmic Hops

<div class="sc-lead">Kademlia &amp; Chord · each hop halves remaining distance</div>

<svg viewBox="0 0 920 155" class="sc-svg mt-1" style="height:140px">
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="20" y="40" width="150" height="70" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="95" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">1 · Start</text>
    <text x="95" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">key 0x8F3A…</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="180" :y1="75" :x2="230" :y2="75" color="#f4c14a" :width="2" />
    <rect x="240" y="40" width="170" height="70" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" />
    <text x="325" y="70" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">2 · Ask peers</text>
    <text x="325" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">who is closest?</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="420" :y1="75" :x2="470" :y2="75" color="#f4c14a" :width="2" />
    <rect x="480" y="40" width="170" height="70" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="565" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">3 · Halve distance</text>
    <text x="565" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">like binary search</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="660" :y1="75" :x2="710" :y2="75" color="#f4c14a" :width="2" />
    <rect x="720" y="40" width="180" height="70" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="810" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">4 · Closest peers</text>
    <text x="810" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:11px">pointer list found</text>
  </g>
</svg>

<table class="sc-table mt-2" style="font-size:0.88rem">
  <thead>
    <tr>
      <th>Network size</th>
      <th>Approx. lookup steps</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>1,000 peers</td>
      <td>~10 steps</td>
    </tr>
    <tr>
      <td>1,000,000 peers</td>
      <td>~20 steps</td>
    </tr>
    <tr>
      <td>1,000,000,000 peers</td>
      <td>~30 steps</td>
    </tr>
  </tbody>
</table>

<div class="mt-2 text-center text-sm muted">Distance metric (Kademlia): bitwise XOR ⊕</div>

<!--
<div dir="rtl" lang="fa">

مسیریابی ⁨DHT⁩ خیلی کارآمد اجرا می‌شه. ⁨Kademlia⁩ و ⁨Chord⁩ هر پرش، فاصله‌ی باقی‌مونده تا هدف رو نصف می‌کنن. کلاینت هش فایل رو می‌دونه و از نزدیک‌ترین گره‌هایی که می‌شناسه می‌پرسه کدوم‌ها به این شناسه نزدیک‌ترن. مثل جستجوی دودویی.

توی ⁨Kademlia⁩ فاصله‌ی منطقی با عملگر بیتی ⁨XOR⁩ حساب می‌شه. جدول مقیاس عجیبیه. حدود هزار peer، نزدیک ۱۰ گام. یک میلیون peer، حدود ۲۰ گام. یک میلیارد peer، حدود ۳۰ گام. یعنی حتی شبکه‌ی خیلی بزرگ، با تعداد کمی پرش به منبع فایل می‌رسه.

</div>
-->

---
layout: default
class: sc
section: Bootstrap
---

<div class="sc-kicker">Joining the Network</div>

# Joining the Network: Bootstrapping

<div class="sc-lead"><b>Cold start:</b> a new peer cannot run DHT lookups without knowing at least one active peer</div>

<svg viewBox="0 0 920 220" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="user" :x="100" :y="110" :scale="0.75" label="New peer" :labelSize="13" />
    <ScGlyph kind="app" :x="380" :y="110" :scale="0.8" label="Bootstrap node" :labelSize="13" />
    <ScArrow :x1="145" :y1="110" :x2="335" :y2="110" color="#7dd3fc" :width="2.2" flow label="1 · greet" :ly="-14" :labelSize="12" />
    <ScArrow :x1="335" :y1="125" :x2="160" :y2="125" color="#f4c14a" :width="2" label="2 · peer list" :ly="16" :labelSize="12" />
  </g>
  <g class="sc-in" style="--d:.2s">
    <circle cx="620" cy="60" r="16" fill="rgba(94,234,212,0.18)" stroke="#5eead4" />
    <circle cx="700" cy="90" r="16" fill="rgba(94,234,212,0.18)" stroke="#5eead4" />
    <circle cx="640" cy="150" r="16" fill="rgba(94,234,212,0.18)" stroke="#5eead4" />
    <circle cx="750" cy="160" r="16" fill="rgba(94,234,212,0.18)" stroke="#5eead4" />
    <circle cx="780" cy="70" r="16" fill="rgba(94,234,212,0.18)" stroke="#5eead4" />
    <line x1="630" y1="70" x2="685" y2="85" stroke="#5eead4" stroke-width="1.3" opacity="0.7" />
    <line x1="700" y1="105" x2="650" y2="140" stroke="#5eead4" stroke-width="1.3" opacity="0.7" />
    <line x1="715" y1="100" x2="740" y2="150" stroke="#5eead4" stroke-width="1.3" opacity="0.7" />
    <line x1="710" y1="85" x2="765" y2="75" stroke="#5eead4" stroke-width="1.3" opacity="0.7" />
    <ScArrow :x1="430" :y1="100" :x2="590" :y2="90" color="#5eead4" :width="2" label="3 · join mesh" :ly="-12" :labelSize="12" />
    <text x="700" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Then disconnect from bootstrap · cache peers on disk</text>
  </g>
</svg>

<div class="mt-2 sc-card" style="padding:0.7rem 1.1rem; text-align:center">
  <div style="font-size:0.92rem; color:#d5e0ee">Hardcoded / well-known <b style="color:#99f6e4">Bootstrap Nodes</b> · used only for initial discovery</div>
</div>

<!--
<div dir="rtl" lang="fa">

یه دردسر عملیاتی موقع جوین شدن به شبکه، ⁨Bootstrapping⁩ـه. ⁨cold start⁩: گره‌ای که تازه روشن شده و هیچ peer فعالی رو نمی‌شناسه، اصلاً نمی‌تونه ⁨lookup⁩ داخل ⁨DHT⁩ رو شروع کنه. حداقل باید یک گره‌ی زنده رو بشناسه.

راه‌حل، گره‌های ⁨Bootstrap⁩ شناخته‌شده و معمولاً ⁨hardcode⁩ شده‌ست. تازه‌وارد فقط برای کشف اولیه بهشون وصل می‌شه، یه لیست از همسایه‌های فعال می‌گیره، و وارد شبکه می‌شه. دفعه‌های بعد این لیست رو روی دیسک ذخیره می‌کنه و دیگه لازم نیست بره سراغ همون گره‌ی bootstrap.

</div>
-->

---
layout: default
class: sc
section: Churn
---

<div class="sc-kicker">Resilience</div>

# Managing Churn: Peers Come and Go

<div class="sc-lead"><b>Churn:</b> rapid, continuous joining and leaving of uncommitted consumer devices</div>

<div class="grid grid-cols-3 gap-3 mt-2">
  <div class="sc-card" style="padding:0.85rem 1rem">
    <div class="sc-chip teal" style="font-size:0.68rem; padding:0.1rem 0.5rem">1</div>
    <div class="sc-card-title mt-2" style="font-size:1rem; color:#99f6e4">Multi-Node Replication</div>
    <div class="sc-card-sub mt-1" style="font-size:0.85rem">Store DHT records on $k$ closest nodes · typically $k \approx 20$ in Kademlia</div>
  </div>
  <div class="sc-card" style="padding:0.85rem 1rem">
    <div class="sc-chip gold" style="font-size:0.68rem; padding:0.1rem 0.5rem">2</div>
    <div class="sc-card-title mt-2" style="font-size:1rem; color:#fde68a">Active Health Checks</div>
    <div class="sc-card-sub mt-1" style="font-size:0.85rem">Ping contacts regularly · evict unresponsive nodes from routing tables</div>
  </div>
  <div class="sc-card" style="padding:0.85rem 1rem">
    <div class="sc-chip" style="font-size:0.68rem; padding:0.1rem 0.5rem; border-color:rgba(165,180,252,0.5); color:#c7d2fe">3</div>
    <div class="sc-card-title mt-2" style="font-size:1rem; color:#c7d2fe">Periodic Republishing</div>
    <div class="sc-card-sub mt-1" style="font-size:0.85rem">Refresh and re-replicate records to replace lost peers</div>
  </div>
</div>

<svg viewBox="0 0 920 160" class="sc-svg mt-3" style="height:140px">
  <g class="sc-in" style="--d:.08s">
    <text x="80" y="30" fill="#93a6bd" style="font-size:12px" font-weight="700">~20 replica nodes hold a record</text>
    <circle cx="60" cy="90" r="16" fill="rgba(94,234,212,0.18)" stroke="#5eead4" />
    <circle cx="110" cy="90" r="16" fill="rgba(94,234,212,0.18)" stroke="#5eead4" />
    <circle cx="160" cy="90" r="16" fill="rgba(94,234,212,0.18)" stroke="#5eead4" />
    <circle cx="210" cy="90" r="16" fill="rgba(251,113,133,0.2)" stroke="#fb7185" stroke-dasharray="4 3" />
    <text x="210" y="94" text-anchor="middle" fill="#fda4af" style="font-size:10px" font-weight="700">↓</text>
    <circle cx="260" cy="90" r="16" fill="rgba(94,234,212,0.18)" stroke="#5eead4" />
    <circle cx="310" cy="90" r="16" fill="rgba(94,234,212,0.18)" stroke="#5eead4" />
    <text x="210" y="130" text-anchor="middle" fill="#fb7185" style="font-size:11px">one drops off</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="360" :y1="90" :x2="480" :y2="90" color="#f4c14a" :width="2.2" />
    <rect x="500" y="50" width="360" height="80" rx="14" fill="rgba(244,193,74,0.10)" stroke="#f4c14a" />
    <text x="680" y="85" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Republish → fill replacement</text>
    <text x="680" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:12px">record stays reachable despite churn</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

یکی از فرق‌های بزرگ ⁨P2P⁩ با دیتاسنتر ابری ⁨Churn⁩ـه. دستگاه‌های مصرفی متعهد نیستن. لپ‌تاپ بسته می‌شه، اینترنت قطع می‌شه، برنامه بسته می‌شه. اگه یه رکورد فقط روی یک گره باشه، با رفتن اون کاربر داده موقتاً گم می‌شه.

برای همین سه تا کار با هم انجام می‌شه. رکوردهای ⁨DHT⁩ روی حدود k تا از نزدیک‌ترین گره‌ها replicate می‌شن. توی ⁨Kademlia⁩ معمولاً k حدود ۲۰ تاست. ⁨health check⁩ فعال هم هست: مخاطب‌ها مرتب ⁨ping⁩ می‌شن و گره‌ی بی‌پاسخ از جدول مسیریابی حذف می‌شه. و رکوردها دوره‌ای دوباره منتشر و replicate می‌شن تا جای peerهای از دست رفته پر بشه.

</div>
-->

---
layout: default
class: sc
section: Incentives
---

<div class="sc-kicker">Game Theory</div>

# Game Theory &amp; Incentives: Combating Free Riders

<div class="sc-lead"><b>Threat:</b> users who download aggressively but disable uploading</div>

<div class="grid grid-cols-3 gap-3 mt-2">
  <div class="sc-card" style="padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#bae6fd">Tit-for-Tat</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem; line-height:1.45">Prioritize uploading to peers that provide the highest download rates in return</div>
  </div>
  <div class="sc-card bad" style="padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fda4af">Choking</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem; line-height:1.45">Peers that refuse to upload are choked — throttled or halted</div>
  </div>
  <div class="sc-card good" style="padding:0.9rem 1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#a7f3d0">Optimistic Unchoking</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem; line-height:1.45">Periodically gift bandwidth to random newcomers so they can acquire first chunks and begin trading</div>
  </div>
</div>

<svg viewBox="0 0 920 150" class="sc-svg mt-3" style="height:135px">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="380" height="100" rx="14" fill="rgba(52,211,153,0.10)" stroke="#34d399" />
    <text x="230" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Cooperative peer</text>
    <text x="230" y="98" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">uploads ↔ downloads · rewarded</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="500" y="30" width="380" height="100" rx="14" fill="rgba(251,113,133,0.10)" stroke="#fb7185" />
    <text x="690" y="70" text-anchor="middle" fill="#fda4af" style="font-size:15px" font-weight="800">Free rider</text>
    <text x="690" y="98" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">download only · choked</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

توی شبکه‌ی اشتراکی یه تهدید داریم به اسم ⁨Free Riding⁩. آدمایی که پر دانلود می‌کنن و آپلود رو خاموش می‌کنن. اگه همه این کار رو بکنن، شبکه از پا درمیاد.

بیت‌تورنت این رو با نظریه‌ی بازی حل کرده. ⁨Tit-for-Tat⁩: کلاینت شما اولویت آپلودش رو می‌ده به peerهایی که در عوض بیشترین نرخ دانلود رو به شما می‌دن. کسی که آپلود نکنه ⁨choke⁩ می‌شه، یعنی آپلود بهش کم یا قطع می‌شه.

یه مکانیزم هم هست به اسم ⁨Optimistic Unchoking⁩. هر از گاهی به یه تازه‌وارد تصادفی پهنای باند هدیه می‌دی، تا اولین تکه‌هاش رو بگیره و بتونه وارد بازی تبادل بشه. بدون این، تازه‌وارد هیچ‌وقت چیزی برای معاوضه نداره.

</div>
-->

---
layout: default
class: sc
section: Security
---

<div class="sc-kicker">Security &amp; Trust</div>

# Security and Trust in Untrusted Networks

<div class="grid grid-cols-2 gap-3 mt-2">
  <div class="sc-card" style="padding:0.8rem 1rem">
    <div class="sc-card-title" style="font-size:0.98rem; color:#a7f3d0">Corrupted Data</div>
    <div class="sc-card-sub mt-1" style="font-size:0.85rem">Malicious peers deliver altered bytes → defended by strict cryptographic chunk hashes</div>
  </div>
  <div class="sc-card" style="padding:0.8rem 1rem; border-color:rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:0.98rem; color:#fde68a">Authenticity Gap</div>
    <div class="sc-card-sub mt-1" style="font-size:0.85rem">Hashes prove chunk matches torrent metadata — not that the author was genuine → need signatures</div>
  </div>
  <div class="sc-card bad" style="padding:0.8rem 1rem">
    <div class="sc-card-title" style="font-size:0.98rem; color:#fda4af">Sybil Attack</div>
    <div class="sc-card-sub mt-1" style="font-size:0.85rem">Thousands of fake identities surround DHT keys → IP limiting, PoW/stake, reputation</div>
  </div>
  <div class="sc-card" style="padding:0.8rem 1rem; border-color:rgba(165,180,252,0.45)">
    <div class="sc-card-title" style="font-size:0.98rem; color:#c7d2fe">Privacy Vulnerability</div>
    <div class="sc-card-sub mt-1" style="font-size:0.85rem">Public peer IPs exposed to the swarm → VPNs or overlay relays</div>
  </div>
</div>

<svg viewBox="0 0 920 130" class="sc-svg mt-3" style="height:115px">
  <g class="sc-in" style="--d:.1s">
    <circle cx="200" cy="65" r="22" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" stroke-width="2" />
    <text x="200" y="70" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="800">Key</text>
    <circle cx="140" cy="30" r="12" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
    <circle cx="260" cy="30" r="12" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
    <circle cx="130" cy="90" r="12" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
    <circle cx="270" cy="90" r="12" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
    <circle cx="160" cy="110" r="12" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
    <circle cx="240" cy="110" r="12" fill="rgba(251,113,133,0.2)" stroke="#fb7185" />
    <text x="200" y="20" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">Sybil flood around a key</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="400" y="25" width="200" height="80" rx="12" fill="rgba(52,211,153,0.10)" stroke="#34d399" />
    <text x="500" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Hash verify</text>
    <text x="500" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">integrity ✓ · authorship ✗</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="660" y="25" width="220" height="80" rx="12" fill="rgba(165,180,252,0.10)" stroke="#a5b4fc" />
    <text x="770" y="60" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">IP exposure</text>
    <text x="770" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:11px">visible to all swarm peers</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

امنیت وقتی با صدها گره‌ی غریبه حرف می‌زنی جدیه. چهار تا ریسک رو جدا ببینید.

داده‌ی خراب: peer مخرب بایت عوض‌شده می‌فرسته. دفاعش هش رمزنگاری سفت روی هر تکه‌ست. اگه با متادیتا نخونه، قبولش نمی‌کنید.

شکاف اصالت: هش فقط ثابت می‌کنه تکه با متادیتای تورنت یکیه، نه اینکه ناشر آدم واقعی و مشروعی بوده. برای اون به امضای دیجیتال نیاز دارید.

⁨Sybil Attack⁩: مهاجم هزاران هویت جعلی می‌سازه تا دور کلیدهای ⁨DHT⁩ جمع بشن و بخشی از فضای آدرس رو دست بگیرن. دفاع‌های رایج محدود کردن بر اساس ⁨IP⁩، ⁨proof of work⁩ یا ⁨stake⁩، و سیستم شهرتن.

حریم خصوصی: ⁨IP⁩ عمومی شما برای اعضای ⁨Swarm⁩ دیده‌می‌شه. برای پوشوندنش معمولاً ⁨VPN⁩ یا رله‌ی ⁨overlay⁩ استفاده می‌شه.

</div>
-->

---
layout: default
class: sc
section: WebRTC
---

<div class="sc-kicker">Hybrid · Real-Time</div>

# Hybrid P2P in Practice: WebRTC &amp; NAT Traversal

<div class="sc-lead"><b>NAT/Firewall hurdle:</b> home routers block unprompted incoming connections</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="user" :x="80" :y="80" :scale="0.65" label="Alice" :labelSize="12" />
    <ScGlyph kind="user" :x="80" :y="200" :scale="0.65" label="Bob" :labelSize="12" />
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="250" y="55" width="140" height="50" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="320" y="85" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Signaling</text>
    <ScArrow :x1="120" :y1="80" :x2="245" :y2="80" color="#f4c14a" :width="1.8" />
    <ScArrow :x1="120" :y1="190" :x2="245" :y2="95" color="#f4c14a" :width="1.8" />
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="250" y="145" width="140" height="50" rx="12" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" />
    <text x="320" y="175" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">STUN</text>
    <text x="420" y="175" fill="#93a6bd" style="font-size:11px">public IP:port</text>
    <ScArrow :x1="120" :y1="95" :x2="245" :y2="160" color="#7dd3fc" :width="1.6" />
  </g>
  <g v-click class="sc-in" style="--d:.06s">
    <rect x="520" y="100" width="160" height="70" rx="14" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2" />
    <text x="600" y="130" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">ICE</text>
    <text x="600" y="152" text-anchor="middle" fill="#93a6bd" style="font-size:11px">best direct path</text>
    <ScArrow :x1="100" :y1="120" :x2="100" :y2="170" color="#5eead4" :width="2.4" flow />
    <text x="145" y="148" fill="#5eead4" style="font-size:11px" font-weight="700">P2P media</text>
  </g>
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="740" y="100" width="150" height="70" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="815" y="130" text-anchor="middle" fill="#fda4af" style="font-size:14px" font-weight="800">TURN</text>
    <text x="815" y="152" text-anchor="middle" fill="#93a6bd" style="font-size:11px">relay fallback</text>
    <ScArrow :x1="680" :y1="135" :x2="735" :y2="135" color="#fb7185" :width="1.8" />
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

توی دنیای واقعی بیشتر سیستم‌ها هیبریدی‌ان. یه نمونه‌ی عالی تماس صوتی و تصویری با ⁨WebRTC⁩ـه. وصل شدن مستقیم کلاینت‌ها سخته، چون ⁨NAT⁩ و فایروال روتر خونگی، اتصال ورودی بی‌مقدمه رو بلاک می‌کنن.

برای همین چند تا قطعه‌ی متمرکز کنار انتقال ⁨P2P⁩ می‌شینن. سرور ⁨signaling⁩ اطلاعات اولیه‌ی جلسه، یعنی ⁨SDP⁩، رو رد و بدل می‌کنه. سرور ⁨STUN⁩ به دستگاه شما می‌گه ⁨IP⁩ و پورت عمومیتون چیه. پروتکل ⁨ICE⁩ کاندیداهای اتصال رو امتحان می‌کنه. و اگه مسیر مستقیم ممکن نشد، سرور رله‌ی ⁨TURN⁩ به‌عنوان ⁨backup⁩ کل ترافیک رو ⁨relay⁩ می‌کنه. صدا و تصویر، اگه بشه، مستقیم بین دو peer می‌ره.

</div>
-->

---
layout: default
class: sc
section: Cases
---

<div class="sc-kicker">Case Studies</div>

# Real-World Case Studies

<div class="grid grid-cols-2 gap-3 mt-2">
  <div class="sc-card" style="padding:0.9rem 1rem">
    <div class="sc-chip gold" style="font-size:0.68rem; padding:0.1rem 0.5rem">Data Centers</div>
    <div class="sc-card-title mt-2" style="font-size:1.1rem; color:#fde68a">Twitter Murder</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem; line-height:1.45">Internal BitTorrent to blast multi-gigabyte software builds across tens of thousands of production servers in seconds</div>
  </div>
  <div class="sc-card" style="padding:0.9rem 1rem">
    <div class="sc-chip teal" style="font-size:0.68rem; padding:0.1rem 0.5rem">Blockchain</div>
    <div class="sc-card-title mt-2" style="font-size:1.1rem; color:#99f6e4">Bitcoin &amp; Ethereum</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem; line-height:1.45">Fully decentralized validation mesh · peers broadcast transactions and blocks with no central bank</div>
  </div>
  <div class="sc-card" style="padding:0.9rem 1rem">
    <div class="sc-chip" style="font-size:0.68rem; padding:0.1rem 0.5rem; border-color:rgba(125,211,252,0.5); color:#bae6fd">Communications</div>
    <div class="sc-card-title mt-2" style="font-size:1.1rem; color:#bae6fd">Early Skype</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem; line-height:1.45">Utilized supernodes for routing peer traffic</div>
  </div>
  <div class="sc-card" style="padding:0.9rem 1rem">
    <div class="sc-chip good" style="font-size:0.68rem; padding:0.1rem 0.5rem">Media</div>
    <div class="sc-card-title mt-2" style="font-size:1.1rem; color:#a7f3d0">Early Spotify</div>
    <div class="sc-card-sub mt-1" style="font-size:0.88rem; line-height:1.45">Client P2P caching to minimize CDN streaming bills — before migrating to server CDNs</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨P2P⁩ فقط مال تورنت نیست. توی دیتاسنتر، توییتر ابزار متن‌باز ⁨Murder⁩ رو ساخت. با بیت‌تورنت داخلی، بیلد و پکیج‌های چند گیگابایتی رو توی چند ثانیه روی ده‌ها هزار سرور پروداکشن پخش می‌کرد.

توی بلاک‌چین، ⁨Bitcoin⁩ و ⁨Ethereum⁩ یه مش اعتبارسنجی غیرمتمرکزن. peerها تراکنش و بلاک رو پخش می‌کنن، بدون بانک مرکزی.

توی ارتباطات، نسخه‌های اولیه‌ی ⁨Skype⁩ از ⁨supernode⁩ برای مسیریابی ترافیک peerها استفاده می‌کردن. توی مدیا، ⁨Spotify⁩ اوایل کش ⁨P2P⁩ کلاینت‌ها رو گذاشت جلوی قبض سنگین ⁨CDN⁩، و بعداً رفت سمت ⁨CDN⁩ سروری.

</div>
-->

---
layout: default
class: sc
section: Hybrid Summary
---

<div class="sc-kicker">Hybrid Archetypes</div>

# Centralized vs. Decentralized Components in Practice

<table class="sc-table mt-2" style="font-size:0.82rem">
  <thead>
    <tr>
      <th>System</th>
      <th>Centralized Component</th>
      <th>Peer-to-Peer Component</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Napster</td>
      <td>Centralized search index server</td>
      <td>Direct audio file transfer between peers</td>
    </tr>
    <tr>
      <td>BitTorrent (with Trackers)</td>
      <td>Central tracker coordinating peer list</td>
      <td>Piece exchange and rarest-first swarm</td>
    </tr>
    <tr>
      <td>WebRTC Video Calls</td>
      <td>Central Signaling, STUN, &amp; TURN relay</td>
      <td>Direct peer-to-peer audio and video streaming</td>
    </tr>
    <tr>
      <td>Bitcoin Network</td>
      <td>Static DNS seed addresses for bootstrapping</td>
      <td>Peer-to-peer transaction broadcast and ledger validation</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

اگه به سیستم‌های واقعی نگاه کنید، خط‌کشی صفر و یکی وجود نداره. برنده‌ها هیبریدی‌ان. این جدول دقیقاً می‌گه هر کدوم چی رو متمرکز نگه داشتن و چی رو دادن به ⁨P2P⁩.

⁨Napster⁩: ایندکس جستجو متمرکز، انتقال فایل صوتی مستقیم بین peerها.

بیت‌تورنت با ⁨tracker⁩: ترکر مرکزی لیست peerها رو هماهنگ می‌کنه، تبادل تکه و ⁨rarest-first⁩ توی ⁨swarm⁩ انجام می‌شه.

تماس ویدیویی ⁨WebRTC⁩: ⁨signaling⁩، ⁨STUN⁩ و رله‌ی ⁨TURN⁩ متمرکزن، استریم صدا و تصویر مستقیم بین peerهاست.

شبکه‌ی ⁨Bitcoin⁩: آدرس‌های ⁨DNS seed⁩ ثابت فقط برای ⁨bootstrap⁩ متمرکزن، پخش تراکنش و اعتبارسنجی دفترکل ⁨P2P⁩ـه.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Decision</div>

# Architectural Decision: When to Adopt P2P

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="20" width="420" height="260" rx="16" fill="rgba(52,211,153,0.10)" stroke="#34d399" stroke-width="1.8" />
    <text x="240" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:16px" font-weight="800">Ideal Use Cases</text>
    <text x="240" y="105" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Mass distribution of identical massive files</text>
    <text x="240" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:12px">OS images · game patches · big data artifacts</text>
    <text x="240" y="175" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Direct real-time streaming (latency &amp; relay cost)</text>
    <text x="240" y="215" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Censorship resistance · zero SPOF</text>
    <text x="240" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:12px">P2P sweet spots</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="480" y="20" width="410" height="260" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="1.8" />
    <text x="685" y="55" text-anchor="middle" fill="#fda4af" style="font-size:16px" font-weight="800">Poor Fit</text>
    <text x="685" y="105" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Banking · E-commerce · ERP</text>
    <text x="685" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Strict ACID transactions</text>
    <text x="685" y="180" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Centralized access control required</text>
    <text x="685" y="215" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Guaranteed deletion / moderation</text>
    <text x="685" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Client-server domains</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

کی بریم سراغ ⁨P2P⁩؟ سه تا جای شیرین داره. پخش انبوه فایل‌های حجیم یکسان، مثل ایمیج سیستم‌عامل، پچ بازی، و آرتیفکت ⁨big data⁩. استریم ⁨realtime⁩ مستقیم، جایی که تأخیر و هزینه‌ی رله مهمه. و جایی که مقاومت در برابر سانسور و نداشتن ⁨single point of failure⁩ براتون ارزشه.

کجا به درد نمی‌خوره؟ بانک، فروشگاه آنلاین، ⁨ERP⁩. هر جا تراکنش ⁨ACID⁩ سفت می‌خواید، کنترل دسترسی متمرکز لازمه، یا باید حذف و نظارت محتوا رو تضمین کنید. اونجا ⁨Client-Server⁩ انتخاب ساده‌تر و عاقلانه‌تریه.

</div>
-->

---
layout: default
class: sc
section: Takeaways
---

<div class="sc-kicker">Summary Checklist</div>

# Key Takeaways: P2P Architecture

<div class="grid grid-cols-2 gap-4 mt-2">
  <div>
    <div class="sc-card" style="padding:0.7rem 0.9rem; margin-bottom:0.55rem">
      <div style="font-size:0.9rem; color:#d5e0ee"><span style="color:#fde68a; font-weight:700">1 ·</span> Inversion of Scale — every peer is consumer and producer</div>
    </div>
    <div class="sc-card" style="padding:0.7rem 0.9rem; margin-bottom:0.55rem">
      <div style="font-size:0.9rem; color:#d5e0ee"><span style="color:#fde68a; font-weight:700">2 ·</span> Rarest-First &amp; Chunking — parallel verified distribution</div>
    </div>
    <div class="sc-card" style="padding:0.7rem 0.9rem; margin-bottom:0.55rem">
      <div style="font-size:0.9rem; color:#d5e0ee"><span style="color:#fde68a; font-weight:700">3 ·</span> Scalable Discovery — DHT $O(\log_2 n)$ hops via XOR</div>
    </div>
    <div class="sc-card" style="padding:0.7rem 0.9rem; margin-bottom:0.55rem">
      <div style="font-size:0.9rem; color:#d5e0ee"><span style="color:#fde68a; font-weight:700">4 ·</span> Game-Theoretic Health — Tit-for-Tat + optimistic unchoking</div>
    </div>
    <div class="sc-card" style="padding:0.7rem 0.9rem">
      <div style="font-size:0.9rem; color:#d5e0ee"><span style="color:#fde68a; font-weight:700">5 ·</span> Practical Reality — hybrids win (Signaling, STUN/TURN, Bootstrap)</div>
    </div>
  </div>
  <div class="sc-card good" style="padding:1rem; height:100%">
    <div class="sc-card-title" style="font-size:1rem; color:#a7f3d0">Engineering lesson</div>
    <svg viewBox="0 0 360 200" class="sc-svg mt-3" style="height:180px">
      <rect x="20" y="20" width="140" height="55" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
      <text x="90" y="45" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">Central coord</text>
      <text x="90" y="62" text-anchor="middle" fill="#93a6bd" style="font-size:10px">discover · signal</text>
      <rect x="200" y="20" width="140" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
      <text x="270" y="45" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">P2P transfer</text>
      <text x="270" y="62" text-anchor="middle" fill="#93a6bd" style="font-size:10px">bandwidth scales</text>
      <rect x="60" y="110" width="240" height="60" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
      <text x="180" y="138" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Hybrid architecture</text>
      <text x="180" y="158" text-anchor="middle" fill="#93a6bd" style="font-size:11px">speed + coordination</text>
    </svg>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

پنج تا چیزی که از این جلسه باید با خودتون ببرید.

یک، ⁨inversion of scale⁩: هر peer هم مصرف‌کننده‌ست هم تولیدکننده، و محدودیت مقیاس سرور برعکس می‌شه.

دو، ⁨chunking⁩ و ⁨Rarest-First⁩: توزیع موازی، و هر تکه قبل از پخش شدن تأیید می‌شه.

سه، کشف مقیاس‌پذیر: ⁨DHT⁩ با حدود ⁨O(log₂ n)⁩ پرش، و فاصله با ⁨XOR⁩.

چهار، سلامت شبکه با نظریه‌ی بازی: ⁨Tit-for-Tat⁩ به‌علاوه‌ی ⁨optimistic unchoking⁩.

پنج، واقعیت عملی: هیبرید برنده می‌شه. هماهنگی متمرکز برای کشف و ⁨signaling⁩، مثل ⁨STUN⁩ و ⁨TURN⁩ و ⁨bootstrap⁩. انتقال سنگین ⁨P2P⁩، جایی که پهنای باند با کاربرها scale می‌شه. سرعت این‌ور، هماهنگی اون‌ور.

مرسی که تا آخر موندید.

</div>
-->
