---
theme: default
title: Merkle Trees
info: |
  Merkle Trees — System Design Fundamentals, Session 126.
  A Persian-narrated educational video on hierarchical hashing for
  distributed sync and verification: replica divergence, tree
  construction, odd-node rules, mutation propagation, O(log n)
  comparison, Dynamo/Cassandra anti-entropy, leaf granularity,
  Merkle proofs, TypeScript construction/verification, Bitcoin SPV,
  Git DAGs, Certificate Transparency, ZFS, IPFS/BitTorrent v2,
  limitations, and comparison with hash lists and Bloom filters.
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
  ogTitle: Merkle Trees
  ogDescription: Hierarchical hashing for distributed sync and verification
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 52%">
<div class="sc-kicker">System Design Fundamentals · Session 126</div>
<h1 style="font-size: 2.55rem; line-height: 1.05">Merkle Trees</h1>
<div class="mt-3 text-lg muted leading-snug">Hierarchical Hashing for Distributed Sync &amp; Verification</div>
<div class="mt-4 text-sm" style="color:#d5e0ee; line-height:1.45; max-width:26rem">
How distributed systems detect and isolate differences in gigabytes of data by transferring mere kilobytes
</div>
<div class="mt-5 flex flex-col gap-2 text-sm">
<div class="flex items-center gap-2.5">
<span class="sc-chip teal" style="font-size: 0.68rem; padding: 0.14rem 0.55rem">O(log n) localization</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip gold" style="font-size: 0.68rem; padding: 0.14rem 0.55rem">Anti-entropy &amp; light clients</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip good" style="font-size: 0.68rem; padding: 0.14rem 0.55rem">~1.3 KB to find a delta in 100 GB</span>
</div>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 420 320" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <rect x="160" y="18" width="100" height="36" rx="8" fill="rgba(52,211,153,0.16)" stroke="#34d399" stroke-width="1.8"/>
    <text x="210" y="42" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Root</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <line x1="210" y1="54" x2="110" y2="88" stroke="#2a3f5c" stroke-width="1.6"/>
    <line x1="210" y1="54" x2="310" y2="88" stroke="#2a3f5c" stroke-width="1.6"/>
    <rect x="60" y="88" width="100" height="34" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="110" y="110" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">H(AB)</text>
    <rect x="260" y="88" width="100" height="34" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="310" y="110" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">H(CD)</text>
  </g>
  <g class="sc-in" style="--d:.35s">
    <line x1="110" y1="122" x2="55" y2="158" stroke="#2a3f5c" stroke-width="1.4"/>
    <line x1="110" y1="122" x2="165" y2="158" stroke="#2a3f5c" stroke-width="1.4"/>
    <line x1="310" y1="122" x2="255" y2="158" stroke="#2a3f5c" stroke-width="1.4"/>
    <line x1="310" y1="122" x2="365" y2="158" stroke="#2a3f5c" stroke-width="1.4"/>
    <rect x="20" y="158" width="70" height="32" rx="7" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
    <text x="55" y="179" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">H(A)</text>
    <rect x="130" y="158" width="70" height="32" rx="7" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
    <text x="165" y="179" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">H(B)</text>
    <rect x="220" y="158" width="70" height="32" rx="7" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
    <text x="255" y="179" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">H(C)</text>
    <rect x="330" y="158" width="70" height="32" rx="7" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
    <text x="365" y="179" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">H(D)</text>
  </g>
  <g class="sc-in" style="--d:.5s">
    <text x="55" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:11px">A</text>
    <text x="165" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:11px">B</text>
    <text x="255" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:11px">C</text>
    <text x="365" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:11px">D</text>
    <rect x="40" y="250" width="340" height="48" rx="10" fill="rgba(94,234,212,0.08)" stroke="#5eead4"/>
    <text x="210" y="280" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">One root · entire dataset state</text>
  </g>
</svg>
</div>
</div>
<!--
<div dir="rtl">

سلام؛ خوش اومدید به جلسه‌ی <bdi dir="ltr">Merkle Trees</bdi>. امروز می‌خواهیم سراغ یکی از زیباترین ایده‌های سیستم‌های توزیع‌شده برویم: هش‌گذاری سلسله‌مراتبی.

سؤال مرکزی خیلی ساده و خیلی سخت است. وقتی دو یا چند <bdi dir="ltr">Replica</bdi> دارید و دیتاست‌تان به گیگابایت یا ترابایت می‌رسد، چطور بفهمید کدام بخش‌ها از هم خارج شده‌اند—بدون این‌که کل شبکه را با انتقال داده اشباع کنید؟

اگر فقط «همه‌چیز را بفرست» را انتخاب کنید، مقیاس‌پذیر نیست. اگر فقط یک هش واحد بفرستید، می‌فهمید فرق دارند ولی نمی‌فهمید کجا. <bdi dir="ltr">Merkle Tree</bdi> همان راه‌حلی است که تشخیص و محلی‌سازی را با هم می‌دهد. در ادامه از مشکل شروع می‌کنیم و قدم‌به‌قدم تا اثبات‌ها و کاربردهای واقعی پیش می‌رویم.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">The Core Problem</div>
<h1 style="font-size:1.45rem">Replicas Falling Out of Sync</h1>
<div class="sc-lead">Divergence accumulates — even with quorum writes and background replication</div>

<div class="sc-grid-3 mt-2" style="gap:0.55rem">
  <div class="sc-card bad sc-in" style="--d:.08s; padding:0.7rem">
    <div class="sc-chip bad" style="font-size:0.65rem">Downtime</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Node offline → missed writes while peers accept updates</div>
  </div>
  <div class="sc-card gold sc-in" style="--d:.18s; padding:0.7rem">
    <div class="sc-chip gold" style="font-size:0.65rem">Partition</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Write ack on 2 of 3 replicas → third lags behind</div>
  </div>
  <div class="sc-card sc-in" style="--d:.28s; padding:0.7rem">
    <div class="sc-chip" style="font-size:0.65rem">Silent corruption</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Disk block flips with no crash — bytes disagree quietly</div>
  </div>
</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.38s">
    <text x="210" y="22" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700" letter-spacing="1">REPLICA 1</text>
    <rect x="40" y="40" width="85" height="70" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
    <text x="82" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:18px" font-weight="800">A</text>
    <rect x="140" y="40" width="85" height="70" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
    <text x="182" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:18px" font-weight="800">B</text>
    <rect x="240" y="40" width="85" height="70" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
    <text x="282" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:18px" font-weight="800">C</text>
    <rect x="340" y="40" width="85" height="70" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
    <text x="382" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:18px" font-weight="800">D</text>
    <text x="210" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:11px">current blocks</text>
  </g>
  <g class="sc-in" style="--d:.5s">
    <text x="710" y="22" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700" letter-spacing="1">REPLICA 2</text>
    <rect x="540" y="40" width="85" height="70" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
    <text x="582" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:18px" font-weight="800">A</text>
    <rect x="640" y="40" width="85" height="70" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
    <text x="682" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:18px" font-weight="800">B</text>
    <rect x="740" y="40" width="85" height="70" rx="10" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-width="2"/>
    <text x="782" y="72" text-anchor="middle" fill="#fecaca" style="font-size:18px" font-weight="800">C′</text>
    <text x="782" y="94" text-anchor="middle" fill="#fb7185" style="font-size:10px" font-weight="700">outdated</text>
    <rect x="840" y="40" width="60" height="70" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
    <text x="870" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:18px" font-weight="800">D</text>
    <text x="710" y="145" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">only block C diverged</text>
  </g>
  <g class="sc-in" style="--d:.58s">
    <ScArrow :x1="440" :y1="75" :x2="520" :y2="75" color="#f4c14a" :width="2" label="compare?" :ly="-12" />
  </g>
</svg>
<!--
<div dir="rtl">

واقعیت دیتابیس‌های توزیع‌شده این است که حتی با نوشتن کورم و حتی با رپلیکیشن پس‌زمینه، اختلاف به‌تدریج جمع می‌شود. سه حالت خیلی رایج را روی اسلاید ببینید.

اول: یک نود موقتاً پایین است و چند نوشتن را از دست می‌دهد. دوم: پارتیشن شبکه؛ نوشتن روی دو تا از سه <bdi dir="ltr">Replica</bdi> تأیید می‌شود و سومی عقب می‌ماند. سوم: فساد خاموش دیسک—یک بلوک بدون کرش عوض می‌شود.

روی شکل چهار بلوک منطقی داریم: <bdi dir="ltr">A, B, C, D</bdi>. رپلیکای دوم فقط در <bdi dir="ltr">C</bdi> قدیمی است. حالا سؤال سخت را بپرسید: فرض کنید صد میلیون ردیف دارید—حدود صد گیگابایت. دو رپلیکا چطور ردیف‌های متفاوت را <b>کارآمد</b> پیدا کنند؟ این سؤال، موتور کل این جلسه است.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Naive Approaches</div>
<h1 style="font-size:1.4rem">Why Full Transfer and Single Hash Both Fail</h1>
<div class="sc-lead">Bandwidth waste · or detection without localization</div>

<div class="sc-grid-2 mt-3" style="gap:0.8rem">
  <div class="sc-card bad sc-in" style="--d:.1s; padding:0.95rem">
    <div class="sc-chip bad" style="font-size:0.68rem">Approach 1 · Full transfer</div>
    <div class="sc-card-title mt-3" style="font-size:1.15rem">Ship everything</div>
    <div class="sc-card-sub mt-2">Even if 1 row changed → ~100 GB on the wire</div>
    <div class="mt-4 text-sm" style="color:#fecaca; font-weight:700">Wasteful · unscalable</div>
  </div>
  <div class="sc-card gold sc-in" style="--d:.25s; padding:0.95rem">
    <div class="sc-chip gold" style="font-size:0.68rem">Approach 2 · Single dataset hash</div>
    <div class="sc-card-title mt-3" style="font-size:1.15rem">Transfer 32 bytes</div>
    <div class="sc-card-sub mt-2">$O(1)$ check: match ⇒ identical · mismatch ⇒ <b>somewhere</b> differs</div>
    <div class="mt-4 text-sm" style="color:#fde68a; font-weight:700">Zero spatial info → full transfer anyway</div>
  </div>
</div>

<div class="sc-card mt-3 sc-in" style="--d:.4s; padding:0.7rem 1rem; text-align:center">
  <div style="font-size:0.92rem; color:#eaf0f8; font-weight:600">
    Avalanche effect: one flipped bit → entirely new 256-bit SHA digest · no “which region” signal
  </div>
</div>
<!--
<div dir="rtl">

دو راه‌حل ساده‌لوحانه را کنار هم بگذاریم تا بفهمیم چرا ناکافی‌اند.

رویکرد اول: همه‌ی داده را بفرست. حتی اگر فقط یک ردیف عوض شده باشد، حدود صد گیگابایت روی شبکه می‌ریزد. برای کلاسترهای بزرگ این هم پرهزینه است هم غیرمقیاس‌پذیر.

رویکرد دوم: یک هش واحد از کل دیتاست. فقط سی‌ودو بایت جابه‌جا می‌کنید—چک $O(1)$. اگر هش‌ها یکی بودند، داده‌ها یکی‌اند. اگر فرق داشتند، می‌دانید <b>که</b> فرق هست—ولی هیچ اشاره‌ای ندارید <b>کجا</b>. نتیجه‌ی عملی اغلب همان انتقال کامل است.

دلیلش اثر بهمن است: یک بیت عوض شود، خلاصه‌ی دویست‌وپنجاه‌وشش‌بیتیِ <bdi dir="ltr">SHA</bdi> کاملاً عوض می‌شود و هیچ اطلاعات مکانی از محل جهش نمی‌دهد. چک‌سام تخت برای تعمیر موضعی شکست می‌خورد.

</div>
-->

---
layout: default
class: sc
section: Idea
---

<div class="sc-kicker">The Breakthrough</div>
<h1 style="font-size:1.4rem">Organizing Hashes into a Hierarchy</h1>
<div class="sc-lead">Ralph Merkle · late 1970s — layer digests so diffs can be walked like a search tree</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="360" y="16" width="200" height="48" rx="12" fill="rgba(52,211,153,0.16)" stroke="#34d399" stroke-width="2"/>
    <text x="460" y="36" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">MERKLE ROOT</text>
    <text x="460" y="54" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">entire dataset state</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <line x1="460" y1="64" x2="250" y2="110" stroke="#2a3f5c" stroke-width="1.8"/>
    <line x1="460" y1="64" x2="670" y2="110" stroke="#2a3f5c" stroke-width="1.8"/>
    <rect x="160" y="110" width="180" height="52" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="250" y="132" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">INTERNAL / PARENT</text>
    <text x="250" y="152" text-anchor="middle" fill="#93a6bd" style="font-size:11px">hash(left ‖ right)</text>
    <rect x="580" y="110" width="180" height="52" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="670" y="132" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">INTERNAL / PARENT</text>
    <text x="670" y="152" text-anchor="middle" fill="#93a6bd" style="font-size:11px">hash(left ‖ right)</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <line x1="250" y1="162" x2="120" y2="210" stroke="#2a3f5c" stroke-width="1.5"/>
    <line x1="250" y1="162" x2="300" y2="210" stroke="#2a3f5c" stroke-width="1.5"/>
    <line x1="670" y1="162" x2="620" y2="210" stroke="#2a3f5c" stroke-width="1.5"/>
    <line x1="670" y1="162" x2="800" y2="210" stroke="#2a3f5c" stroke-width="1.5"/>
    <rect x="40" y="210" width="160" height="52" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
    <text x="120" y="232" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">LEAF</text>
    <text x="120" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:11px">hash(raw block)</text>
    <rect x="220" y="210" width="160" height="52" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
    <text x="300" y="232" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">LEAF</text>
    <text x="300" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:11px">hash(raw block)</text>
    <rect x="540" y="210" width="160" height="52" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
    <text x="620" y="232" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">LEAF</text>
    <text x="620" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:11px">hash(raw block)</text>
    <rect x="720" y="210" width="160" height="52" rx="10" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
    <text x="800" y="232" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">LEAF</text>
    <text x="800" y="250" text-anchor="middle" fill="#93a6bd" style="font-size:11px">hash(raw block)</text>
  </g>
  <g class="sc-in" style="--d:.52s">
    <text x="460" y="290" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Layer digests → discrepancy paths become traversable</text>
  </g>
</svg>
<!--
<div dir="rtl">

پرش مفهومی رالف مرکل در اواخر دهه‌ی هفتاد همین بود: هش‌ها را تخت نگذار؛ لایه‌بندی کن.

برگ‌ها هشِ بلوک‌های خام داده هستند. هر گره داخلی هشِ الحاقِ هش‌های فرزندانش است. ریشه—همان <bdi dir="ltr">Merkle Root</bdi>—یک خلاصه‌ی بالای درخت است که کل وضعیت دیتاست را نمایندگی می‌کند.

زیبایی‌اش این است که مسیر اختلاف مثل جست‌وجوی دودویی قابل پیمایش می‌شود: از ریشه پایین می‌آیید، شاخه‌ی سالم را دور می‌زنید، شاخه‌ی خراب را دنبال می‌کنید. در اسلاید بعد ساخت درخت را با چهار بلوک قدم‌به‌قدم می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Construction
---

<div class="sc-kicker">Construction</div>
<h1 style="font-size:1.35rem">Step-by-Step: Leaves to Root</h1>
<div class="sc-lead">Four blocks $A,B,C,D$ · every parent cryptographically binds its subtree</div>

<div class="sc-grid-3 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.7rem">
    <div class="sc-chip teal" style="font-size:0.65rem">Step 1 · Leaves</div>
    <div class="sc-mono mt-3" style="font-size:0.78rem; color:#bae6fd; line-height:1.55">
      H(A)<br>H(B)<br>H(C)<br>H(D)
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.7rem">
    <div class="sc-chip gold" style="font-size:0.65rem">Step 2 · Pair</div>
    <div class="sc-mono mt-3" style="font-size:0.72rem; color:#fde68a; line-height:1.5">
      H(AB)=H(H(A)‖H(B))<br>
      H(CD)=H(H(C)‖H(D))
    </div>
  </div>
  <div class="sc-card good sc-in" style="--d:.32s; padding:0.7rem">
    <div class="sc-chip good" style="font-size:0.65rem">Step 3 · Root</div>
    <div class="sc-mono mt-3" style="font-size:0.72rem; color:#a7f3d0; line-height:1.5">
      Root =<br>H(H(AB)‖H(CD))
    </div>
  </div>
</div>

<svg viewBox="0 0 920 175" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.42s">
    <rect x="400" y="8" width="120" height="34" rx="8" fill="rgba(52,211,153,0.18)" stroke="#34d399"/>
    <text x="460" y="30" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Root</text>
    <line x1="460" y1="42" x2="280" y2="70" stroke="#2a3f5c" stroke-width="1.5"/>
    <line x1="460" y1="42" x2="640" y2="70" stroke="#2a3f5c" stroke-width="1.5"/>
    <rect x="220" y="70" width="120" height="32" rx="7" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
    <text x="280" y="91" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">H(AB)</text>
    <rect x="580" y="70" width="120" height="32" rx="7" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
    <text x="640" y="91" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">H(CD)</text>
    <line x1="280" y1="102" x2="160" y2="130" stroke="#2a3f5c"/>
    <line x1="280" y1="102" x2="320" y2="130" stroke="#2a3f5c"/>
    <line x1="640" y1="102" x2="560" y2="130" stroke="#2a3f5c"/>
    <line x1="640" y1="102" x2="720" y2="130" stroke="#2a3f5c"/>
    <rect x="120" y="130" width="80" height="30" rx="6" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
    <text x="160" y="150" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">H(A)</text>
    <rect x="280" y="130" width="80" height="30" rx="6" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
    <text x="320" y="150" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">H(B)</text>
    <rect x="520" y="130" width="80" height="30" rx="6" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
    <text x="560" y="150" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">H(C)</text>
    <rect x="680" y="130" width="80" height="30" rx="6" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
    <text x="720" y="150" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">H(D)</text>
  </g>
</svg>
<!--
<div dir="rtl">

ریاضی را دقیق قدم بزنیم. چهار بلوک داریم.

قدم یک: هش برگ‌ها—$H(A)$، $H(B)$، $H(C)$، $H(D)$.

قدم دو: جفت‌ها را ترکیب کنید. $H(AB)$ یعنی هشِ الحاقِ $H(A)$ و $H(B)$؛ همین‌طور $H(CD)$ از $H(C)$ و $H(D)$. ترتیب الحاق مهم است—چون هش جابه‌جایی‌پذیر نیست.

قدم سه: ریشه از الحاق $H(AB)$ و $H(CD)$ ساخته می‌شود. هر والد، زیردرختش را رمزنگاری‌وار قفل می‌کند؛ اگر یک برگ عوض شود، همه‌ی اجدادش تا ریشه عوض می‌شوند. اسلاید بعد حالت فرد بودن تعداد گره‌ها را می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Construction
---

<div class="sc-kicker">Edge Case</div>
<h1 style="font-size:1.35rem">Odd Numbers of Nodes</h1>
<div class="sc-lead">Three blocks $A,B,C$ · both sides must share one deterministic rule</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card gold sc-in" style="--d:.1s; padding:0.85rem">
    <div class="sc-chip gold" style="font-size:0.65rem">Bitcoin · duplicate last</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Pair dangling $H(C)$ with a copy of itself → $H(C+C)$</div>
    <svg viewBox="0 0 400 110" class="sc-svg mt-2">
      <rect x="20" y="60" width="70" height="28" rx="6" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
      <text x="55" y="79" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">H(A)</text>
      <rect x="110" y="60" width="70" height="28" rx="6" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
      <text x="145" y="79" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">H(B)</text>
      <rect x="220" y="60" width="70" height="28" rx="6" fill="rgba(251,113,133,0.14)" stroke="#fb7185"/>
      <text x="255" y="79" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">H(C)</text>
      <rect x="310" y="60" width="70" height="28" rx="6" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-dasharray="4 3"/>
      <text x="345" y="79" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">H(C)</text>
      <text x="200" y="30" text-anchor="middle" fill="#93a6bd" style="font-size:11px">duplicate last child</text>
    </svg>
  </div>
  <div class="sc-card teal sc-in" style="--d:.25s; padding:0.85rem">
    <div class="sc-chip teal" style="font-size:0.65rem">Alternate · promote</div>
    <div class="sc-card-sub mt-2" style="font-size:0.88rem">Carry unmatched hash straight up to the next level</div>
    <div class="sc-card mt-3" style="padding:0.65rem; background:rgba(21,35,56,0.6)">
      <div style="font-size:0.86rem; color:#fde68a; font-weight:700">Golden rule</div>
      <div class="sc-card-sub mt-1" style="font-size:0.82rem">Both verifying systems must use the <b>exact same</b> odd-node rule</div>
    </div>
  </div>
</div>
<!--
<div dir="rtl">

اگر تعداد برگ‌ها فرد باشد، یکی بدون جفت می‌ماند. اینجا قانون تعادل لازم است—و مهم‌تر از انتخاب خاص، <b>یکسان بودن قانون در دو طرف</b> است.

بیت‌کوین آخرین هش را تکرار می‌کند: $H(C)$ با کپی خودش جفت می‌شود و $H(C+C)$ ساخته می‌شود. رویکرد دیگر این است که هش بدون جفت را مستقیم به سطح بالاتر ببرید.

قانون طلایی: هر دو سیستم تأیید باید دقیقاً همان قاعده‌ی قطعی را دنبال کنند. اگر یکی تکرار کند و دیگری ارتقا بدهد، حتی با داده‌ی یکسان ریشه‌ها فرق می‌کنند و همگام‌سازی غلط هشدار می‌دهد. ثبات بین رپلیکاها تنها الزام سخت است.

</div>
-->

---
layout: default
class: sc
section: Propagation
---

<div class="sc-kicker">Avalanche Along a Path</div>
<h1 style="font-size:1.35rem">Propagation of a Mutation</h1>
<div class="sc-lead">One byte change in block $C$ · untouched branches stay intact</div>

<svg viewBox="0 0 920 310" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <rect x="400" y="16" width="120" height="36" rx="8" fill="rgba(251,113,133,0.18)" stroke="#fb7185" stroke-width="2"/>
    <text x="460" y="39" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Root ✗</text>
    <line x1="460" y1="52" x2="250" y2="95" stroke="#2a3f5c" stroke-width="1.6"/>
    <line x1="460" y1="52" x2="670" y2="95" stroke="#fb7185" stroke-width="2.2"/>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="190" y="95" width="120" height="34" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
    <text x="250" y="117" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">H(AB) ✓</text>
    <rect x="610" y="95" width="120" height="34" rx="8" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-width="2"/>
    <text x="670" y="117" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">H(CD) ✗</text>
  </g>
  <g class="sc-in" style="--d:.35s">
    <line x1="250" y1="129" x2="140" y2="175" stroke="#2a3f5c"/>
    <line x1="250" y1="129" x2="300" y2="175" stroke="#2a3f5c"/>
    <line x1="670" y1="129" x2="560" y2="175" stroke="#fb7185" stroke-width="2"/>
    <line x1="670" y1="129" x2="780" y2="175" stroke="#2a3f5c"/>
    <rect x="100" y="175" width="80" height="32" rx="7" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
    <text x="140" y="196" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">H(A)</text>
    <rect x="260" y="175" width="80" height="32" rx="7" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
    <text x="300" y="196" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">H(B)</text>
    <rect x="520" y="175" width="80" height="32" rx="7" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-width="2"/>
    <text x="560" y="196" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">H(C) ✗</text>
    <rect x="740" y="175" width="80" height="32" rx="7" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
    <text x="780" y="196" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">H(D)</text>
  </g>
  <g class="sc-in" style="--d:.5s">
    <rect x="80" y="230" width="760" height="60" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c"/>
    <text x="460" y="255" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Flipped: H(C) → H(CD) → Root</text>
    <text x="460" y="276" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Unchanged: H(A), H(B), H(AB), H(D)</text>
  </g>
</svg>
<!--
<div dir="rtl">

زیبایی انتشار درختی همین‌جاست. یک بایت در بلوک <bdi dir="ltr">C</bdi> عوض می‌شود.

$H(C)$ کاملاً عوض می‌شود—اثر بهمن. والدش $H(CD)$ عوض می‌شود. ریشه عوض می‌شود. اما گره‌های دست‌نخورده—$H(A)$، $H(B)$، $H(AB)$، $H(D)$—کاملاً ثابت می‌مانند.

پس ریشه فوراً ویرایش را منعکس می‌کند، و همزمان یک ردپای رمزنگاری شفاف از ریشه تا برگِ جهش‌یافته باقی می‌ماند. همین ردپا، مقایسه‌ی رپلیکاها را ارزان می‌کند—اسلاید بعد دقیقاً همان پیمایش را نشان می‌دهد.

</div>
-->

---
layout: default
class: sc
section: Comparison
---

<div class="sc-kicker">Replica Comparison</div>
<h1 style="font-size:1.3rem">Step-by-Step Traversal</h1>
<div class="sc-lead">Match → prune half · mismatch → descend · isolate block $C$</div>

<div class="sc-grid-3 mt-1" style="gap:0.5rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.55rem 0.65rem">
    <div class="sc-chip" style="font-size:0.6rem">1 · Roots</div>
    <div class="sc-mono mt-2" style="font-size:0.72rem; color:#fecaca">03da… ≠ 9e41…</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Mismatch → descend</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.55rem 0.65rem">
    <div class="sc-chip gold" style="font-size:0.6rem">2 · Level 1</div>
    <div class="sc-mono mt-2" style="font-size:0.7rem; color:#99f6e4">H(AB) 52c7… = 52c7…</div>
    <div class="sc-mono" style="font-size:0.7rem; color:#fecaca">H(CD) 7a19… ≠ b80f…</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Skip left half · go right</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.32s; padding:0.55rem 0.65rem">
    <div class="sc-chip good" style="font-size:0.6rem">3 · Level 2</div>
    <div class="sc-mono mt-2" style="font-size:0.7rem; color:#99f6e4">H(D) 5f4a… match</div>
    <div class="sc-mono" style="font-size:0.7rem; color:#fecaca">H(C) e602… ≠ 1e8b…</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Block $C$ isolated</div>
  </div>
</div>

<svg viewBox="0 0 920 195" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.42s">
    <text x="200" y="18" text-anchor="middle" fill="#93a6bd" style="font-size:11px" font-weight="700">REPLICA 1</text>
    <rect x="150" y="28" width="100" height="28" rx="6" fill="rgba(251,113,133,0.14)" stroke="#fb7185"/>
    <text x="200" y="47" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">03da…</text>
    <rect x="70" y="75" width="90" height="26" rx="6" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
    <text x="115" y="93" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="700">52c7…</text>
    <rect x="210" y="75" width="90" height="26" rx="6" fill="rgba(251,113,133,0.14)" stroke="#fb7185"/>
    <text x="255" y="93" text-anchor="middle" fill="#fecaca" style="font-size:10px" font-weight="700">7a19…</text>
    <rect x="40" y="125" width="70" height="24" rx="5" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
    <text x="75" y="141" text-anchor="middle" fill="#99f6e4" style="font-size:10px">H(A)</text>
    <rect x="120" y="125" width="70" height="24" rx="5" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
    <text x="155" y="141" text-anchor="middle" fill="#99f6e4" style="font-size:10px">H(B)</text>
    <rect x="210" y="125" width="70" height="24" rx="5" fill="rgba(251,113,133,0.14)" stroke="#fb7185"/>
    <text x="245" y="141" text-anchor="middle" fill="#fecaca" style="font-size:10px">e602…</text>
    <rect x="290" y="125" width="70" height="24" rx="5" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
    <text x="325" y="141" text-anchor="middle" fill="#99f6e4" style="font-size:10px">5f4a…</text>
    <text x="200" y="175" text-anchor="middle" fill="#93a6bd" style="font-size:10px">A · B · C · D</text>
  </g>
  <g class="sc-in" style="--d:.55s">
    <text x="720" y="18" text-anchor="middle" fill="#93a6bd" style="font-size:11px" font-weight="700">REPLICA 2</text>
    <rect x="670" y="28" width="100" height="28" rx="6" fill="rgba(251,113,133,0.14)" stroke="#fb7185"/>
    <text x="720" y="47" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">9e41…</text>
    <rect x="590" y="75" width="90" height="26" rx="6" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
    <text x="635" y="93" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="700">52c7…</text>
    <rect x="730" y="75" width="90" height="26" rx="6" fill="rgba(251,113,133,0.14)" stroke="#fb7185"/>
    <text x="775" y="93" text-anchor="middle" fill="#fecaca" style="font-size:10px" font-weight="700">b80f…</text>
    <rect x="560" y="125" width="70" height="24" rx="5" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
    <text x="595" y="141" text-anchor="middle" fill="#99f6e4" style="font-size:10px">H(A)</text>
    <rect x="640" y="125" width="70" height="24" rx="5" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
    <text x="675" y="141" text-anchor="middle" fill="#99f6e4" style="font-size:10px">H(B)</text>
    <rect x="730" y="125" width="70" height="24" rx="5" fill="rgba(251,113,133,0.14)" stroke="#fb7185"/>
    <text x="765" y="141" text-anchor="middle" fill="#fecaca" style="font-size:10px">1e8b…</text>
    <rect x="810" y="125" width="70" height="24" rx="5" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
    <text x="845" y="141" text-anchor="middle" fill="#99f6e4" style="font-size:10px">5f4a…</text>
    <text x="720" y="175" text-anchor="middle" fill="#fecaca" style="font-size:10px" font-weight="700">C diverged</text>
  </g>
  <g class="sc-in" style="--d:.48s">
    <ScArrow :x1="400" :y1="42" :x2="650" :y2="42" color="#f4c14a" :width="1.8" />
  </g>
</svg>
<!--
<div dir="rtl">

حالا مقایسه‌ی دو رپلیکا را روایت کنیم—دقیقاً مثل حذف نیمه‌به‌نیمه.

اول ریشه‌ها: <bdi dir="ltr">03da…</bdi> در برابر <bdi dir="ltr">9e41…</bdi>. فرق دارند، پس پایین می‌رویم.

سطح یک: فرزندان چپ—$H(AB)$—یکی‌اند: <bdi dir="ltr">52c7…</bdi>. کل نیمه‌ی چپ را دور می‌زنید! فرزندان راست—$H(CD)$—فرق دارند؛ فقط راست را پیمایش می‌کنید.

سطح دو: $H(D)$ یکی است؛ $H(C)$ فرق دارد—بلوک <bdi dir="ltr">C</bdi> ایزوله شد. این همان سود عظیم است: هر بار که یک گره‌ی داخلی یکی باشد، نصف دیتاست از جست‌وجو حذف می‌شود.

</div>
-->

---
layout: default
class: sc
section: Scale
---

<div class="sc-kicker">Bandwidth Economics</div>
<h1 style="font-size:1.3rem">100 GB Benchmark · 1M Blocks · ~20 Levels</h1>
<div class="sc-lead">~$O(\log n)$ depth turns a 100 GB nightmare into kilobytes + one block</div>

<table class="w-full mt-3 text-sm" style="border-collapse:collapse">
  <thead>
    <tr style="border-bottom:1px solid #2a3f5c">
      <th style="text-align:left; padding:0.45rem 0.5rem; color:#93a6bd; font-weight:700">Approach</th>
      <th style="text-align:left; padding:0.45rem 0.5rem; color:#93a6bd; font-weight:700">Network cost</th>
      <th style="text-align:left; padding:0.45rem 0.5rem; color:#93a6bd; font-weight:700">Localize delta?</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.08s; border-bottom:1px solid rgba(42,63,92,0.6)">
      <td style="padding:0.5rem; color:#eaf0f8; font-weight:600">Send everything</td>
      <td style="padding:0.5rem; color:#fecaca">~100 GB</td>
      <td style="padding:0.5rem; color:#93a6bd">N/A (blind copy)</td>
    </tr>
    <tr class="sc-in" style="--d:.18s; border-bottom:1px solid rgba(42,63,92,0.6)">
      <td style="padding:0.5rem; color:#eaf0f8; font-weight:600">Single hash</td>
      <td style="padding:0.5rem; color:#fde68a">32 bytes</td>
      <td style="padding:0.5rem; color:#fecaca">No → full transfer anyway</td>
    </tr>
    <tr class="sc-in" style="--d:.28s">
      <td style="padding:0.5rem; color:#eaf0f8; font-weight:600">Merkle tree</td>
      <td style="padding:0.5rem; color:#99f6e4">≈40 hashes ≈ 1.3 KB, then ~100 KB block</td>
      <td style="padding:0.5rem; color:#a7f3d0; font-weight:700">Yes · $O(\log n)$</td>
    </tr>
  </tbody>
</table>

<div class="sc-card mt-3 sc-in" style="--d:.4s; padding:0.7rem 1rem">
  <div class="sc-card-sub" style="font-size:0.88rem; text-align:center">
    1M blocks · ~100 rows/block · binary depth ≈ 20 · compare 2 hashes/level → ~40 hashes
  </div>
</div>
<!--
<div dir="rtl">

اعداد را ملموس کنیم. دیتاست صد گیگابایتی، یک میلیون بلوک، حدود صد ردیف در هر بلوک، عمق درخت دودویی حدود بیست سطح.

«همه‌چیز را بفرست» یعنی حدود صد گیگابایت. «یک هش» سی‌ودو بایت است ولی دلتا را ایزوله نمی‌کند. با درخت مرکل، در هر سطح دو هش مقایسه می‌کنید؛ بیست سطح تقریباً چهل هش می‌شود—حدود یک‌نقطه‌سه‌کیلوبایت—بعد دقیقاً همان یک بلوکِ حدود صدکیلوبایتی را استریم می‌کنید.

$O(\log n)$ عمق درخت، کابوس صدگیگابایتی را به تبادل کیلوبایتی به‌علاوه‌ی یک بلوک تبدیل می‌کند. این اقتصاد پهنای باند، دلیل حضور مرکل در دیتابیس‌های توزیع‌شده است.

</div>
-->

---
layout: default
class: sc
section: Maintenance
---

<div class="sc-kicker">Incremental Maintenance</div>
<h1 style="font-size:1.35rem">Update Overhead · Recompute One Path</h1>
<div class="sc-lead">1 leaf among 1,000,000 → recompute ≈20 hashes · $O(\log n)$</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.1s">
    <rect x="400" y="12" width="120" height="32" rx="7" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="1.8"/>
    <text x="460" y="33" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Root</text>
    <line x1="460" y1="44" x2="280" y2="80" stroke="#f4c14a" stroke-width="2"/>
    <line x1="460" y1="44" x2="640" y2="80" stroke="#2a3f5c" stroke-width="1.4" opacity="0.5"/>
    <rect x="220" y="80" width="120" height="30" rx="6" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
    <text x="280" y="100" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">rehash</text>
    <rect x="580" y="80" width="120" height="30" rx="6" fill="rgba(42,63,92,0.55)" stroke="#2a3f5c"/>
    <text x="640" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:11px">unchanged</text>
    <line x1="280" y1="110" x2="160" y2="150" stroke="#f4c14a" stroke-width="2"/>
    <line x1="280" y1="110" x2="320" y2="150" stroke="#2a3f5c" opacity="0.45"/>
    <rect x="120" y="150" width="80" height="28" rx="6" fill="rgba(244,193,74,0.16)" stroke="#f4c14a"/>
    <text x="160" y="169" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">leaf*</text>
    <rect x="280" y="150" width="80" height="28" rx="6" fill="rgba(42,63,92,0.5)" stroke="#2a3f5c"/>
    <text x="320" y="169" text-anchor="middle" fill="#93a6bd" style="font-size:11px">sib</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="80" y="200" width="360" height="40" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
    <text x="260" y="225" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Continuous recompute on write</text>
    <rect x="480" y="200" width="360" height="40" rx="10" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc"/>
    <text x="660" y="225" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="700">Periodic batch before maintenance</text>
  </g>
</svg>
<!--
<div dir="rtl">

نگهداری درخت هم گران به نظر می‌رسد، ولی نیست. اگر یک برگ از یک میلیون برگ عوض شود، فقط حدود بیست هش روی مسیر تا ریشه را دوباره حساب می‌کنید—همان $O(\log n)$. نیازی نیست کل دیتاست را از نو هش کنید.

از نظر معماری دو انتخاب رایج دارید: محاسبه‌ی پیوسته روی هر نوشتن، یا بازسازی دسته‌ای دوره‌ای—مثلاً درست قبل از پنجره‌ی نگهداری. سبک اول تازگی ریشه را بالا نگه می‌دارد؛ سبک دوم هزینه‌ی نوشتن را به بازه‌های خلوت منتقل می‌کند. مبادله‌ی محاسباتی واضح است، اما در هر دو حالت به‌روزرسانی محلی می‌ماند.

</div>
-->

---
layout: default
class: sc
section: Databases
---

<div class="sc-kicker">Anti-Entropy</div>
<h1 style="font-size:1.3rem">Distributed Databases · Dynamo &amp; Cassandra</h1>
<div class="sc-lead">Background repair · leaves = key token ranges · <span class="sc-mono">nodetool repair</span></div>

<svg viewBox="0 0 920 285" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <circle cx="200" cy="140" r="110" fill="none" stroke="#2a3f5c" stroke-width="3"/>
    <circle cx="200" cy="140" r="6" fill="#f4c14a"/>
    <circle cx="200" cy="40" r="16" fill="rgba(94,234,212,0.2)" stroke="#5eead4" stroke-width="2"/>
    <text x="200" y="44" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="700">N1</text>
    <circle cx="295" cy="95" r="16" fill="rgba(94,234,212,0.2)" stroke="#5eead4" stroke-width="2"/>
    <text x="295" y="99" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="700">N2</text>
    <circle cx="295" cy="185" r="16" fill="rgba(125,211,252,0.2)" stroke="#7dd3fc" stroke-width="2"/>
    <text x="295" y="189" text-anchor="middle" fill="#bae6fd" style="font-size:10px" font-weight="700">N3</text>
    <circle cx="200" cy="240" r="16" fill="rgba(94,234,212,0.2)" stroke="#5eead4" stroke-width="2"/>
    <text x="200" y="244" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="700">N4</text>
    <circle cx="105" cy="185" r="16" fill="rgba(94,234,212,0.2)" stroke="#5eead4" stroke-width="2"/>
    <text x="105" y="189" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="700">N5</text>
    <circle cx="105" cy="95" r="16" fill="rgba(94,234,212,0.2)" stroke="#5eead4" stroke-width="2"/>
    <text x="105" y="99" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="700">N6</text>
    <text x="200" y="280" text-anchor="middle" fill="#93a6bd" style="font-size:11px" font-weight="700">token ring</text>
  </g>
  <g class="sc-in" style="--d:.25s">
    <rect x="400" y="30" width="480" height="220" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c"/>
    <text x="640" y="60" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Anti-entropy repair</text>
    <text x="640" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Leaves map to key token ranges</text>
    <text x="640" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">not fixed file chunks</text>
    <rect x="460" y="145" width="360" height="40" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="640" y="170" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700" class="sc-mono">nodetool repair</text>
    <text x="640" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Exchange trees over matching ranges → sync partitions</text>
  </g>
</svg>
<!--
<div dir="rtl">

اینجا واژه‌ی <bdi dir="ltr">Anti-Entropy</bdi> را معرفی کنیم: یعنی حذف آنتروپی یا آشوب بین رپلیکاهای توزیع‌شده—فرایند پس‌زمینه‌ای که به‌تدریج همگرایی را برمی‌گرداند.

در معماری حلقه‌ی <bdi dir="ltr">Dynamo</bdi> و <bdi dir="ltr">Cassandra</bdi>، برگ‌های درخت معمولاً تکه‌های ثابت فایل نیستند؛ بازه‌های توکن کلید را نمایندگی می‌کنند. وقتی <bdi dir="ltr">nodetool repair</bdi> را اجرا می‌کنید، نودها درخت‌ها را روی بازه‌های توکنِ منطبق مبادله می‌کنند و فقط پارتیشن‌های واگرا را همگام می‌کنند.

پس مرکل فقط یک ساختار درسی نیست؛ قلب تعمیر ضدآنتروپی در دیتابیس‌های واقعی است. در اسلاید بعد می‌بینیم دانه‌بندی برگ چقدر روی هزینه اثر می‌گذارد.

</div>
-->

---
layout: default
class: sc
section: Trade-offs
---

<div class="sc-kicker">Architectural Trade-Offs</div>
<h1 style="font-size:1.3rem">Leaf Granularity vs Build Cost</h1>
<div class="sc-lead">Coarse vs fine ranges · plus cold-storage scan cost for the first build</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card gold sc-in" style="--d:.1s; padding:0.9rem">
    <div class="sc-chip gold" style="font-size:0.65rem">Coarse / large leaves</div>
    <div class="sc-list pros mt-3" style="gap:0.35rem">
      <div class="item" style="font-size:0.85rem; padding:0.4rem 0.7rem 0.4rem 2rem !important">Smaller memory footprint</div>
      <div class="item" style="font-size:0.85rem; padding:0.4rem 0.7rem 0.4rem 2rem !important">Fewer hashes to exchange</div>
    </div>
    <div class="sc-list cons mt-2" style="gap:0.35rem">
      <div class="item" style="font-size:0.85rem; padding:0.4rem 0.7rem 0.4rem 2rem !important">One row diff → stream whole large range</div>
    </div>
  </div>
  <div class="sc-card teal sc-in" style="--d:.25s; padding:0.9rem">
    <div class="sc-chip teal" style="font-size:0.65rem">Fine / small leaves</div>
    <div class="sc-list pros mt-3" style="gap:0.35rem">
      <div class="item" style="font-size:0.85rem; padding:0.4rem 0.7rem 0.4rem 2rem !important">Pinpoint repair accuracy</div>
      <div class="item" style="font-size:0.85rem; padding:0.4rem 0.7rem 0.4rem 2rem !important">Minimal bytes on the wire</div>
    </div>
    <div class="sc-list cons mt-2" style="gap:0.35rem">
      <div class="item" style="font-size:0.85rem; padding:0.4rem 0.7rem 0.4rem 2rem !important">Larger tree RAM + longer build time</div>
    </div>
  </div>
</div>

<div class="sc-card bad mt-2 sc-in" style="--d:.4s; padding:0.65rem 1rem; text-align:center">
  <div style="font-size:0.9rem; color:#fecaca; font-weight:700">Disk read penalty: initial tree generation scans cold storage sequentially</div>
</div>
<!--
<div dir="rtl">

اینجا مصالحه‌ی مهندسی واقعی است. اگر برگ‌ها خیلی درشت باشند، حافظه و تعداد هش‌های مبادله‌شده کم می‌شود، ولی یک ردیفِ متفاوت شما را مجبور می‌کند کل بازه‌ی بزرگ را استریم کنید.

اگر برگ‌ها خیلی ریز باشند، تعمیر دقیق و انتقال کم می‌شود، اما حافظه‌ی درخت و زمان ساخت بالا می‌رود. به‌علاوه ساخت اولیه‌ی درخت معمولاً یک عبور خواندن کامل از ذخیره‌ی سرد می‌خواهد—هزینه‌ی <bdi dir="ltr">I/O</bdi> جدی.

پس انتخاب دانه‌بندی برگ بخشی از طراحی سیستم است، نه جزئیات پیاده‌سازی. حالا از همگام‌سازی رپلیکا به دنیای اثبات‌ها و کلاینت‌های سبک می‌رویم.

</div>
-->

---
layout: default
class: sc
section: Proofs
---

<div class="sc-kicker">Merkle Proofs</div>
<h1 style="font-size:1.3rem">Inclusion Without Extraneous Data</h1>
<div class="sc-lead">Prove block $C$ is in a dataset committed to a trusted Root — without $A$, $B$, or $D$</div>

<div class="sc-grid-3 mt-3" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.1s; padding:0.9rem; text-align:center">
    <div class="sc-chip teal" style="font-size:0.65rem">1</div>
    <div class="sc-card-title mt-3" style="font-size:1rem">Target data</div>
    <div class="sc-card-sub mt-2">Block $C$</div>
  </div>
  <div class="sc-card sc-in" style="--d:.22s; padding:0.9rem; text-align:center">
    <div class="sc-chip gold" style="font-size:0.65rem">2</div>
    <div class="sc-card-title mt-3" style="font-size:1rem">Trusted root</div>
    <div class="sc-card-sub mt-2">32-byte Root hash</div>
  </div>
  <div class="sc-card good sc-in" style="--d:.34s; padding:0.9rem; text-align:center">
    <div class="sc-chip good" style="font-size:0.65rem">3</div>
    <div class="sc-card-title mt-3" style="font-size:1rem">Audit path</div>
    <div class="sc-card-sub mt-2">Sibling hashes + L/R flags</div>
  </div>
</div>

<div class="sc-card mt-4 sc-in" style="--d:.48s; padding:0.75rem 1rem; text-align:center">
  <div style="font-size:0.92rem; color:#eaf0f8; font-weight:600">
    Light clients verify membership on untrusted networks without downloading the full dataset
  </div>
</div>
<!--
<div dir="rtl">

از همگام‌سازی رپلیکا به تأیید رمزنگاری و کلاینت‌های سبک جابه‌جا می‌شویم. سؤال این است: چطور یک کلاینت مطمئن شود بلوک <bdi dir="ltr">C</bdi> بخشی از دیتاستی است که به یک ریشه‌ی مورد اعتماد متعهد شده—بدون داشتن یا دانلود <bdi dir="ltr">A</bdi> و <bdi dir="ltr">B</bdi> و <bdi dir="ltr">D</bdi>؟

سه عنصر لازم است: خودِ داده‌ی هدف، ریشه‌ی مورد اعتماد، و یک مسیر ممیزی کمینه شامل هش خواهر/برادرها به‌همراه پرچم چپ یا راست. به این‌ها می‌گوییم <bdi dir="ltr">Merkle Proof</bdi> یا اثبات شمول. در شبکه‌های غیرقابل‌اعتماد، این ابزار فوق‌العاده قدرتمند است. اسلاید بعد آناتومی دقیق مسیر ممیزی را باز می‌کند.

</div>
-->

---
layout: default
class: sc
section: Proofs
---

<div class="sc-kicker">Anatomy of a Proof</div>
<h1 style="font-size:1.25rem">Inclusion Proof for Block $C$</h1>
<div class="sc-lead">Siblings: $H(D)$ (right) · $H(AB)$ (left) · concatenation order is non-commutative</div>

<div class="sc-grid-2 mt-1" style="gap:0.6rem">
  <div>
    <div class="sc-card sc-in" style="--d:.08s; padding:0.55rem 0.7rem">
      <div class="sc-mono" style="font-size:0.78rem; color:#bae6fd; line-height:1.55">
        1. H(C) = hash(C)<br>
        2. H(CD) = hash(H(C) ‖ H(D))<br>
        3. Root′ = hash(H(AB) ‖ H(CD))<br>
        4. assert Root′ == trusted Root
      </div>
    </div>
    <div class="sc-card gold mt-2 sc-in" style="--d:.22s; padding:0.55rem 0.7rem">
      <div style="font-size:0.82rem; color:#fde68a; font-weight:700">$H(x‖y) \neq H(y‖x)$ → direction flags required</div>
    </div>
  </div>
  <svg viewBox="0 0 440 240" class="sc-svg sc-in" style="--d:.3s">
    <rect x="170" y="10" width="100" height="30" rx="6" fill="rgba(52,211,153,0.16)" stroke="#34d399"/>
    <text x="220" y="30" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="800">Root</text>
    <line x1="220" y1="40" x2="110" y2="75" stroke="#7dd3fc" stroke-width="2"/>
    <line x1="220" y1="40" x2="330" y2="75" stroke="#f4c14a" stroke-width="2"/>
    <rect x="60" y="75" width="100" height="28" rx="6" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
    <text x="110" y="94" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="700">H(AB) sib</text>
    <rect x="280" y="75" width="100" height="28" rx="6" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
    <text x="330" y="94" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">H(CD)</text>
    <line x1="330" y1="103" x2="270" y2="140" stroke="#fb7185" stroke-width="2"/>
    <line x1="330" y1="103" x2="390" y2="140" stroke="#7dd3fc" stroke-width="2"/>
    <rect x="230" y="140" width="80" height="28" rx="6" fill="rgba(251,113,133,0.16)" stroke="#fb7185"/>
    <text x="270" y="159" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">H(C)</text>
    <rect x="350" y="140" width="80" height="28" rx="6" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc"/>
    <text x="390" y="159" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="700">H(D) sib</text>
    <text x="220" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Provided: C + H(D) + H(AB)</text>
  </svg>
</div>
<!--
<div dir="rtl">

مسیر ممیزی را دقیق حساب کنیم. به تأییدکننده می‌دهید: داده‌ی <bdi dir="ltr">C</bdi>، خواهر راست $H(D)$، و خواهر چپ $H(AB)$.

قدم یک: $H(C)$ را از خودِ <bdi dir="ltr">C</bdi> بسازید. قدم دو: با $H(D)$ در راست ترکیب کنید تا $H(CD)$ ساخته شود. قدم سه: $H(AB)$ را در چپ بگذارید و ریشه‌ی محاسبه‌شده را بگیرید. قدم چهار: با ریشه‌ی مورد اعتماد مقایسه کنید.

پرچم جهت اجباری است چون الحاق هش جابه‌جایی‌پذیر نیست: $H(x+y)$ با $H(y+x)$ یکی نیست. اگر چپ و راست را جابه‌جا کنید، ریشه غلط درمی‌آید حتی با داده‌ی درست.

</div>
-->

---
layout: default
class: sc
section: Code
---

<div class="sc-kicker">TypeScript · Construction</div>
<h1 style="font-size:1.25rem">Tree Build &amp; Proof Generation</h1>
<div class="sc-lead">SHA-256 · pair loop · odd-node handling · sibling directions</div>

```ts
class MerkleTree {
  leaves: string[] // SHA-256 hex digests of raw blocks
  layers: string[][] // [leaves, ..., [root]]

  _build_tree() {
    let level = this.leaves
    this.layers = [level]
    while (level.length > 1) {
      if (level.length % 2 === 1) level = [...level, level.at(-1)!] // duplicate last
      const next: string[] = []
      for (let i = 0; i < level.length; i += 2)
        next.push(sha256(level[i] + level[i + 1]))
      this.layers.push(next)
      level = next
    }
  }

  get_proof(index: number) {
    const proof: { hash: string; direction: 'left' | 'right' }[] = []
    for (const layer of this.layers.slice(0, -1)) {
      const sibling = index % 2 === 0 ? index + 1 : index - 1
      proof.push({
        hash: layer[sibling],
        direction: index % 2 === 0 ? 'right' : 'left',
      })
      index = Math.floor(index / 2)
    }
    return proof
  }
}
```
<!--
<div dir="rtl">

منطق کد را راهنمایی کنیم. کلاس درخت را در حافظه نگه می‌دارد؛ هش استاندارد <bdi dir="ltr">SHA-256</bdi>.

در <bdi dir="ltr">_build_tree</bdi> حلقه‌ی جفت‌سازی را ببینید: تا وقتی بیش از یک گره داریم، اگر تعداد فرد بود آخرین را تکرار می‌کنیم—قانون بیت‌کوین—بعد هر دو همسایه را الحاق و هش می‌کنیم و لایه‌ی بعدی را می‌سازیم.

در <bdi dir="ltr">get_proof</bdi> از پایین به بالا می‌رویم: برای هر لایه، هش خواهر و جهت چپ یا راست را جمع می‌کنیم و ایندکس را نصف می‌کنیم. خروجی همان مسیر ممیزی کمینه برای تأیید کلاینت است. اسلاید بعد خودِ تأیید را می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Code
---

<div class="sc-kicker">TypeScript · Verification</div>
<h1 style="font-size:1.25rem">Proof Verification</h1>
<div class="sc-lead">Hash leaf · fold siblings with direction · compare to trusted root</div>

```ts
function verify_proof(
  leaf: string, // raw block bytes / payload
  proof: { hash: string; direction: 'left' | 'right' }[],
  root: string, // trusted Merkle root
): boolean {
  let hash = sha256(leaf)
  for (const step of proof) {
    hash = step.direction === 'left'
      ? sha256(step.hash + hash)   // sibling on the left
      : sha256(hash + step.hash)   // sibling on the right
  }
  return hash === root
}
```

<div class="sc-card mt-3 sc-in" style="--d:.2s; padding:0.65rem 1rem; text-align:center">
  <div style="font-size:0.9rem; color:#eaf0f8; font-weight:600">
    Client needs: target block + tiny proof array + 32-byte root · nothing else
  </div>
</div>
<!--
<div dir="rtl">

تأیید چقدر تمیز و سبک است را تأکید کنید. کلاینت هش برگ خام را می‌سازد، روی آرایه‌ی اثبات راه می‌رود، و بسته به <bdi dir="ltr">direction === 'left'</bdi> یا <bdi dir="ltr">'right'</bdi> ترتیب الحاق را رعایت می‌کند. در پایان با ریشه‌ی مورد اعتماد مقایسه می‌کند و یک بولین برمی‌گرداند.

کلاینت هیچ دانشی از بقیه‌ی پایگاه‌داده لازم ندارد—فقط بلوک هدف، یک آرایه‌ی کوچک اثبات، و ریشه‌ی سی‌ودو بایتی. همین سبک‌وزنی، پایه‌ی کیف‌پول‌های سبک بیت‌کوین و خیلی از لاگ‌های شفافیت است. برویم سراغ کاربردهای واقعی.

</div>
-->

---
layout: default
class: sc
section: Applications
---

<div class="sc-kicker">Application · Bitcoin</div>
<h1 style="font-size:1.25rem">Bitcoin &amp; SPV Light Wallets</h1>
<div class="sc-lead">80-byte headers · ~20-hash proofs · no multi-hundred-GB chain download</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="30" y="20" width="360" height="240" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c"/>
    <text x="210" y="50" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Block header · 80 bytes</text>
    <rect x="55" y="70" width="310" height="36" rx="8" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
    <text x="210" y="93" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Merkle Root (32 bytes)</text>
    <rect x="55" y="120" width="310" height="36" rx="8" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc"/>
    <text x="210" y="143" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">prev hash · nonce · …</text>
    <text x="210" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:12px">SPV client stores headers only</text>
    <text x="210" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Simplified Payment Verification</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="430" y="20" width="460" height="240" rx="14" fill="rgba(244,193,74,0.08)" stroke="#f4c14a"/>
    <text x="660" y="50" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Block body · Tx 1 … Tx N</text>
    <rect x="460" y="75" width="100" height="40" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
    <text x="510" y="100" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Tx1</text>
    <rect x="580" y="75" width="100" height="40" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
    <text x="630" y="100" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">Tx2</text>
    <rect x="700" y="75" width="100" height="40" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
    <text x="750" y="100" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">…</text>
    <rect x="820" y="75" width="50" height="40" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
    <text x="845" y="100" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">TxN</text>
    <text x="660" y="160" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Full nodes hold all txs</text>
    <text x="660" y="200" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Light wallet asks ~20-hash proof</text>
    <text x="660" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Validate inclusion vs header root</text>
  </g>
</svg>
<!--
<div dir="rtl">

مکانیزم مقیاس‌پذیری بیت‌کوین برای گوشی و نودهای سبک همین است. هر هدر بلوک حدود هشتاد بایت است و یک <bdi dir="ltr">Merkle Root</bdi> سی‌ودو بایتی دارد. بدنه‌ی بلوک هزاران تراکنش را نگه می‌دارد.

کلاینت <bdi dir="ltr">SPV</bdi>—تأیید پرداخت ساده‌شده—فقط زنجیره‌ی هدرها را دانلود می‌کند، نه بلاک‌چین چندصدگیگابایتی. برای اطمینان از شمول یک تراکنش، از نود کامل یک اثبات حدوداً بیست‌هشی می‌گیرد و با ریشه‌ی داخل هدر چک می‌کند. کیف‌پول سبک بدون کل تاریخچه، شمول را تأیید می‌کند.

</div>
-->

---
layout: default
class: sc
section: Applications
---

<div class="sc-kicker">Application · Git</div>
<h1 style="font-size:1.3rem">Git Directed Acyclic Graphs</h1>
<div class="sc-lead">Blob → Tree → Commit · content-addressed Merkle structure every day</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="100" width="160" height="70" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a"/>
    <text x="120" y="130" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Blob</text>
    <text x="120" y="152" text-anchor="middle" fill="#93a6bd" style="font-size:11px">file content hash</text>
    <ScArrow :x1="210" :y1="135" :x2="280" :y2="135" color="#3a4d68" :width="2" flow />
    <rect x="290" y="100" width="180" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="380" y="130" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Tree</text>
    <text x="380" y="152" text-anchor="middle" fill="#93a6bd" style="font-size:11px">dir list of hashes</text>
    <ScArrow :x1="480" :y1="135" :x2="550" :y2="135" color="#3a4d68" :width="2" flow />
    <rect x="560" y="100" width="200" height="70" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399"/>
    <text x="660" y="130" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Commit</text>
    <text x="660" y="152" text-anchor="middle" fill="#93a6bd" style="font-size:11px">root tree + parent</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="80" y="210" width="340" height="48" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4"/>
    <text x="250" y="240" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">1 · Instant diffing via matching subtree hashes</text>
    <rect x="460" y="210" width="400" height="48" rx="10" fill="rgba(244,193,74,0.1)" stroke="#f4c14a"/>
    <text x="660" y="240" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">2 · Tamper-evidence across commit history</text>
  </g>
</svg>
<!--
<div dir="rtl">

مرکل را به ابزار روزمره‌ی توسعه‌دهنده وصل کنیم. در مدل اشیای گیت، <bdi dir="ltr">Blob</bdi> هش محتوای فایل است؛ <bdi dir="ltr">Tree</bdi> فهرست هش‌های یک پوشه؛ <bdi dir="ltr">Commit</bdi> به درخت ریشه و کامیت والد اشاره می‌کند.

دو خاصیت کلیدی دارید. اول: دیف آنی—اگر هش یک زیردایرکتوری یکی باشد، <bdi dir="ltr">git diff</bdi> کل آن زیردرخت را دور می‌زند. دوم: ضددستکاری—بازنویسی یک کامیت قدیمی، هش همه‌ی کامیت‌های پایین‌دست را در تاریخچه می‌شکند.

هر بار که گیت کامیت یا دیف می‌گیرد، از درخت‌های مرکلِ محتواآدرس‌شده استفاده می‌کند—حتی اگر هر روز بدون فکر به اسم «مرکل» ازش استفاده کنید.

</div>
-->

---
layout: default
class: sc
section: Applications
---

<div class="sc-kicker">More Ecosystems</div>
<h1 style="font-size:1.25rem">CT Logs · ZFS · IPFS &amp; BitTorrent v2</h1>
<div class="sc-lead">Tamper-evident logs · self-healing storage · content-addressed P2P chunks</div>

<div class="sc-grid-3 mt-3" style="gap:0.6rem">
  <div class="sc-card sc-in" style="--d:.1s; padding:0.85rem">
    <div class="sc-chip gold" style="font-size:0.65rem">Certificate Transparency</div>
    <div class="sc-card-title mt-3" style="font-size:1rem">Append-only CT logs</div>
    <div class="sc-card-sub mt-2" style="font-size:0.84rem">
      Rogue CAs cannot issue fraudulent TLS certs undetected
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.22s; padding:0.85rem">
    <div class="sc-chip teal" style="font-size:0.65rem">ZFS</div>
    <div class="sc-card-title mt-3" style="font-size:1rem">Checksum trees</div>
    <div class="sc-card-sub mt-2" style="font-size:0.84rem">
      Self-healing from root to data blocks · detect silent bit rot on read
    </div>
  </div>
  <div class="sc-card good sc-in" style="--d:.34s; padding:0.85rem">
    <div class="sc-chip good" style="font-size:0.65rem">IPFS · BitTorrent v2</div>
    <div class="sc-card-title mt-3" style="font-size:1rem">P2P chunk verify</div>
    <div class="sc-card-sub mt-2" style="font-size:0.84rem">
      Content-addressed verification of chunks from untrusted peers
    </div>
  </div>
</div>
<!--
<div dir="rtl">

سه اکوسیستم دیگر را سریع ولی دقیق بگوییم.

در <bdi dir="ltr">Certificate Transparency</bdi>، لاگ‌های فقط‌افزودنیِ درخت مرکل جلوی صدور بی‌سروصدای گواهی جعلی توسط یک مرجع صدور سرکش را می‌گیرند—ستون فقرات اعتماد جهانی <bdi dir="ltr">HTTPS</bdi>.

در <bdi dir="ltr">ZFS</bdi>، درخت چک‌سام از ریشه تا بلوک داده، فساد خاموش یا بیت‌رات را موقع خواندن تشخیص می‌دهد و مسیر خودترمیم را باز می‌کند—نگهبان ذخیره‌ی سازمانی.

در <bdi dir="ltr">IPFS</bdi> و <bdi dir="ltr">BitTorrent v2</bdi>، تکه‌های فایل محتواآدرس‌شده‌اند؛ از همتایان غیرقابل‌اعتماد می‌گیرید و با درخت تأیید می‌کنید. مرکل اینجا زبان مشترک یکپارچگی در شبکه‌ی همتا‌به‌همتا است.

</div>
-->

---
layout: default
class: sc
section: Limits
---

<div class="sc-kicker">Engineering Constraints</div>
<h1 style="font-size:1.3rem">Fundamental Limitations</h1>
<div class="sc-lead">Merkle trees find divergence — they do not replace consensus</div>

<div class="sc-grid-2 mt-2" style="gap:0.55rem">
  <div class="sc-card bad sc-in" style="--d:.08s; padding:0.75rem">
    <div class="sc-chip bad" style="font-size:0.65rem">1 · Build cost</div>
    <div class="sc-card-sub mt-2" style="font-size:0.84rem">Full read pass over all raw data blocks for the initial tree</div>
  </div>
  <div class="sc-card gold sc-in" style="--d:.16s; padding:0.75rem">
    <div class="sc-chip gold" style="font-size:0.65rem">2 · Symmetric partitioning</div>
    <div class="sc-card-sub mt-2" style="font-size:0.84rem">Replicas must partition rows/blocks identically or digests diverge</div>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:0.75rem">
    <div class="sc-chip" style="font-size:0.65rem">3 · Blind to “correct”</div>
    <div class="sc-card-sub mt-2" style="font-size:0.84rem">Detects divergence only — truth needs clocks, timestamps, or consensus</div>
  </div>
  <div class="sc-card teal sc-in" style="--d:.32s; padding:0.75rem">
    <div class="sc-chip teal" style="font-size:0.65rem">4 · Crypto dependency</div>
    <div class="sc-card-sub mt-2" style="font-size:0.84rem">Needs collision-resistant hashes (e.g. SHA-256); broken hashes break integrity</div>
  </div>
</div>
<!--
<div dir="rtl">

واقعیت‌های مهندسی را یادآوری کنید. اول: ساخت اولیه پرهزینه است—یک عبور خواندن کامل روی بلوک‌های خام.

دوم: افراز باید متقارن باشد؛ اگر دو رپلیکا ردیف‌ها را جور دیگری قطعه‌بندی کنند، حتی با داده‌ی یکسان هضم‌ها فرق می‌کنند.

سوم: درخت می‌فهمد اختلاف هست، اما نمی‌گوید کدام نسخه «درست» است. برای حقیقت به ساعت برداری، برچسب زمانی، یا پروتکل اجماع نیاز دارید.

چهارم: وابستگی رمزنگاری—اگر تابع هش مقاومت برخورد نداشته باشد، یکپارچگی فرو می‌ریزد. مرکل اختلاف را پیدا می‌کند؛ حل تعارض و اجماع را جایگزین نمی‌کند.

</div>
-->

---
layout: default
class: sc
section: Comparison
---

<div class="sc-kicker">Data Structure Showdown</div>
<h1 style="font-size:1.25rem">Hash List vs Merkle Tree vs Bloom Filter</h1>
<div class="sc-lead">Pick by verify cost · localization · space · primary job</div>

<table class="w-full mt-2 text-sm" style="border-collapse:collapse">
  <thead>
    <tr style="border-bottom:1px solid #2a3f5c">
      <th style="text-align:left; padding:0.4rem 0.45rem; color:#93a6bd; font-weight:700">Feature</th>
      <th style="text-align:left; padding:0.4rem 0.45rem; color:#fecaca; font-weight:700">Hash List</th>
      <th style="text-align:left; padding:0.4rem 0.45rem; color:#99f6e4; font-weight:700">Merkle Tree</th>
      <th style="text-align:left; padding:0.4rem 0.45rem; color:#fde68a; font-weight:700">Bloom Filter</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.06s; border-bottom:1px solid rgba(42,63,92,0.55)">
      <td style="padding:0.4rem; color:#eaf0f8; font-weight:600">Verify one item</td>
      <td style="padding:0.4rem; color:#fecaca">$O(n)$</td>
      <td style="padding:0.4rem; color:#99f6e4; font-weight:700">$O(\log n)$</td>
      <td style="padding:0.4rem; color:#fde68a">$O(k)$</td>
    </tr>
    <tr class="sc-in" style="--d:.14s; border-bottom:1px solid rgba(42,63,92,0.55)">
      <td style="padding:0.4rem; color:#eaf0f8; font-weight:600">Detect changed data</td>
      <td style="padding:0.4rem; color:#eaf0f8">Yes</td>
      <td style="padding:0.4rem; color:#99f6e4; font-weight:700">Yes</td>
      <td style="padding:0.4rem; color:#fecaca">No</td>
    </tr>
    <tr class="sc-in" style="--d:.22s; border-bottom:1px solid rgba(42,63,92,0.55)">
      <td style="padding:0.4rem; color:#eaf0f8; font-weight:600">Locate changed data</td>
      <td style="padding:0.4rem; color:#fecaca">$O(n)$</td>
      <td style="padding:0.4rem; color:#99f6e4; font-weight:700">$O(\log n)$</td>
      <td style="padding:0.4rem; color:#93a6bd">N/A</td>
    </tr>
    <tr class="sc-in" style="--d:.3s; border-bottom:1px solid rgba(42,63,92,0.55)">
      <td style="padding:0.4rem; color:#eaf0f8; font-weight:600">Space overhead</td>
      <td style="padding:0.4rem; color:#eaf0f8">$O(n)$</td>
      <td style="padding:0.4rem; color:#99f6e4; font-weight:700">$O(n)$</td>
      <td style="padding:0.4rem; color:#fde68a">$O(m)$ compact</td>
    </tr>
    <tr class="sc-in" style="--d:.38s">
      <td style="padding:0.4rem; color:#eaf0f8; font-weight:600">Primary use</td>
      <td style="padding:0.4rem; color:#93a6bd; font-size:0.78rem">Simple file integrity</td>
      <td style="padding:0.4rem; color:#99f6e4; font-size:0.78rem; font-weight:700">Sync · anti-entropy · proofs</td>
      <td style="padding:0.4rem; color:#fde68a; font-size:0.78rem">Set membership</td>
    </tr>
  </tbody>
</table>
<!--
<div dir="rtl">

ماتریس تصمیم را ساخت‌یافته بدهید. اگر فقط یکپارچگی ساده‌ی فایل می‌خواهید و $n$ کوچک است، فهرست هش کافی است—ولی تأیید یک آیتم و پیدا کردن تغییر هر دو $O(n)$‌اند.

اگر عضویت مجموعه با خطای مثبت کاذب قابل قبول است و فشردگی مهم است، <bdi dir="ltr">Bloom Filter</bdi> را بردارید—نه برای تشخیص و محلی‌سازی تغییر.

وقتی همگام‌سازی، ضدآنتروپی، یا اثبات شمول سبک می‌خواهید، درخت مرکل برنده‌ی جدول است: تأیید و محلی‌سازی هر دو $O(\log n)$. فضای درخت همچنان خطی است، ولی اقتصاد شبکه و قدرت اثبات همان چیزی است که سیستم‌های توزیع‌شده لازم دارند.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">Summary &amp; Takeaways</div>
<h1 style="font-size:1.3rem">Hierarchical Hashing as a System Primitive</h1>
<div class="sc-lead">Detect · localize · prove — in $O(\log n)$ network cost</div>

<div class="sc-grid-2 mt-2" style="gap:0.6rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:0.75rem 0.9rem">
    <div class="sc-chip teal" style="font-size:0.68rem">Sync</div>
    <div class="sc-card-sub mt-2">Hierarchical hashing balances detection and localization in $O(\log n)$ network cost</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:0.75rem 0.9rem">
    <div class="sc-chip gold" style="font-size:0.68rem">Proofs</div>
    <div class="sc-card-sub mt-2">Merkle proofs unlock ultra-lightweight client verification</div>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:0.75rem 0.9rem">
    <div class="sc-chip good" style="font-size:0.68rem">Everywhere</div>
    <div class="sc-card-sub mt-2">Essential for distributed DBs, source control, blockchains, tamper-evident logs</div>
  </div>
  <div class="sc-card sc-in" style="--d:.32s; padding:0.75rem 0.9rem">
    <div class="sc-chip" style="font-size:0.68rem">Mind the limits</div>
    <div class="sc-card-sub mt-2">Build cost · identical partitioning · no conflict resolution · hash strength</div>
  </div>
</div>

<div class="flex flex-col items-center mt-3 sc-in" style="--d:.42s">
  <div class="sc-card" style="padding:0.85rem 1.2rem; max-width:40rem; text-align:center">
    <div style="font-size:1rem; color:#eaf0f8; font-weight:700; line-height:1.4">
      Where in your stack would a Merkle tree turn a full resync into a kilobyte conversation?
    </div>
  </div>
  <div class="mt-3 flex gap-2 flex-wrap justify-center">
    <span class="sc-chip teal" style="font-size:0.7rem">~$O(\log n)$</span>
    <span class="sc-chip gold" style="font-size:0.7rem">~1.3 KB / 100 GB</span>
    <span class="sc-chip good" style="font-size:0.7rem">Proofs · repair · Git · SPV</span>
  </div>
</div>
<!--
<div dir="rtl">

جمع‌بندی الهام‌بخش را ببندید. هش‌گذاری سلسله‌مراتبی تشخیص و محلی‌سازی را با هزینه‌ی شبکه‌ی لگاریتمی متعادل می‌کند. اثبات‌های مرکل تأیید فوق‌سبک کلاینت را ممکن می‌کنند. و این ساختار آجر بنیادی دیتابیس‌های توزیع‌شده، کنترل نسخه، زنجیره‌بلوک‌ها و لاگ‌های ضددستکاری است.

سؤال بحث را با مکث بپرسید: در پشته‌ی خودتان کجا یک درخت مرکل می‌تواند همگام‌سازی کامل را به یک گفت‌وگوی کیلوبایتی تبدیل کند؟ تعمیر رپلیکا، تأیید فایل، یا کلاینت سبک؟

از همراهی‌تان ممنونم. اگر این جلسه مفید بود، در نظرات سؤال‌ها و سناریوهای سیستم‌های توزیع‌شده‌تان را بنویسید—و جلسه‌ی بعد را از دست ندهید.

</div>
-->
