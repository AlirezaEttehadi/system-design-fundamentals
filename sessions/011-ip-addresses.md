---
theme: default
title: IP Addresses
info: |
  IP Addresses — System Design Fundamentals, Session 11.
  A Persian-narrated educational video covering IP addresses in distributed systems: network location vs identity, IP vs MAC, IPv4 & exhaustion, CIDR & longest prefix match, subnets & cloud VPCs, RFC 1918 public/private IPs, NAT, static vs dynamic IPs, DNS & service discovery, IPv6 & dual-stack, common pitfalls, and special IP addresses.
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
duration: 15min
timer: countdown
defaults:
  layout: default
seoMeta:
  ogTitle: IP Addresses in Distributed Systems
  ogDescription: Routing, Addressing, and Network Location vs. Identity
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 47%">
<div class="sc-kicker">System Design Fundamentals · Session 11</div>
<h1 style="font-size: 3.35rem; line-height: 1.03">IP Addresses in Distributed Systems</h1>
<div class="mt-3 text-xl muted leading-snug">Routing, Addressing, and Network Location vs. Identity</div>
<div class="mt-5 flex flex-col gap-2.5 text-sm">
<div class="flex items-center gap-2.5">
<span class="sc-chip teal" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">Destination</span>
<span style="color: #d5e0ee">Every network request needs a routable address</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip gold" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">Packet fields</span>
<span style="color: #d5e0ee">Source IP &amp; Destination IP guide packet delivery</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip good" style="font-size: 0.78rem; padding: 0.16rem 0.65rem">Core shift</span>
<span style="color: #d5e0ee">IP is a network location, not a permanent identity</span>
</div>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 480 340" class="sc-svg">
<g class="sc-in" style="--d:.1s">
<rect x="14" y="42" width="114" height="122" rx="16" fill="rgba(16,27,43,0.92)" stroke="#7dd3fc" stroke-width="2" />
<ScGlyph kind="user" :x="71" :y="90" :scale="0.76" label="Client" :labelSize="12.5" />
<text x="71" y="150" text-anchor="middle" fill="#7dd3fc" style="font-size: 10.5px" font-weight="700" class="sc-mono">198.51.100.14</text>
</g>

<g class="sc-in" style="--d:.2s">
<ScArrow :x1="132" :y1="103" :x2="176" :y2="103" color="#5eead4" :width="2.4" flow />
<rect x="180" y="42" width="120" height="122" rx="16" fill="rgba(16,27,43,0.92)" stroke="#5eead4" stroke-width="2" />
<ScGlyph kind="lb" :x="240" :y="90" :scale="0.76" label="Router Hops" :labelSize="12.5" />
<text x="240" y="150" text-anchor="middle" fill="#99f6e4" style="font-size: 10.5px" font-weight="700">Next-Hop Routing</text>
</g>

<g class="sc-in" style="--d:.3s">
<ScArrow :x1="304" :y1="103" :x2="348" :y2="103" color="#f4c14a" :width="2.4" flow />
<rect x="352" y="42" width="114" height="122" rx="16" fill="rgba(16,27,43,0.92)" stroke="#a5b4fc" stroke-width="2" />
<ScGlyph kind="app" :x="409" :y="90" :scale="0.76" label="Server" :labelSize="12.5" />
<text x="409" y="150" text-anchor="middle" fill="#c7d2fe" style="font-size: 10.5px" font-weight="700" class="sc-mono">203.0.113.20</text>
</g>

<!-- Packet header pill -->
<g class="sc-in" style="--d:.45s">
<rect x="36" y="194" width="408" height="44" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="240" y="213" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="800" letter-spacing="1.2">IP PACKET HEADER</text>
<text x="240" y="230" text-anchor="middle" fill="#eaf0f8" style="font-size: 11.5px" font-weight="700" class="sc-mono">Src: 198.51.100.14   →   Dst: 203.0.113.20</text>
</g>

<!-- Topics strip -->
<g class="sc-in" style="--d:.6s">
<rect x="14" y="256" width="452" height="66" rx="14" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="240" y="277" text-anchor="middle" fill="#93a6bd" style="font-size: 10px" font-weight="700" letter-spacing="1.4">WHAT WE WILL COVER</text>
<text x="240" y="302" text-anchor="middle" fill="#d5e0ee" style="font-size: 11.5px" font-weight="600">IPv4 · CIDR · Subnets · VPCs · NAT · DNS · IPv6 · Pitfalls</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام و خوش اومدید به جلسه‌ی یازدهم از مجموعه‌ی System Design Fundamentals. توی جلسه‌ی قبل OSI Model رو بررسی کردیم و دیدیم که ارتباط شبکه‌ای از لایه‌های مختلف تشکیل شده. حالا توی این جلسه می‌خوایم عمیق بشیم توی یکی از مهم‌ترین مفاهیم لایه‌ی شبکه، یعنی IP Addresses در سیستم‌های توزیع‌شده.

هر وقت یک کلاینت، چه مرورگر باشه، چه موبایل، چه یک میکروسرویس، بخواد درخواستی بفرسته، شبکه باید بدونه این بسته دقیقاً قراره به کجا برسه و جوابش رو باید به کجا برگردونه. اینجاست که Source IP و Destination IP وارد بازی می‌شن و به Router ها کمک می‌کنن Packet ها رو در طول شبکه‌های مختلف هدایت کنن.

اما توی System Design، شناخت IP Address فقط به دونستن چهار تا عدد کنار هم ختم نمی‌شه. باید بفهمیم که IP یک موقعیت شبکه‌ای یا network location هست، نه هویت دائمی یک ماشین. توی این ویدیو قراره قدم‌به‌قدم ساختار IPv4، مفهوم CIDR Notation و Subnetting، معماری VPC ها، آدرس‌های عمومی و خصوصی، NAT، تفاوت Static و Dynamic IP، نقش DNS و Service Discovery، مهاجرت به IPv6 و Dual-Stack و در نهایت اشتباهات رایج و آدرس‌های خاص رو بررسی کنیم.

</div>
-->

---
layout: default
class: sc
section: Foundations
---

<div class="sc-kicker">Definition &amp; Role</div>

# What an IP Address Represents

<div class="sc-lead">A numerical identifier assigned to a <b>network interface</b> — representing location, not permanent identity.</div>

<svg viewBox="0 0 920 218" class="sc-svg mt-1">
<!-- Client -->
<rect x="14" y="22" width="176" height="126" rx="16" fill="rgba(16,27,43,0.92)" stroke="#7dd3fc" stroke-width="2" />
<ScGlyph kind="user" :x="102" :y="74" :scale="0.78" label="Client Interface" :labelSize="12.5" />
<text x="102" y="135" text-anchor="middle" fill="#7dd3fc" style="font-size: 11.5px" font-weight="700" class="sc-mono">Src: 198.51.100.14</text>

<!-- Router 1 -->
<ScGlyph kind="lb" :x="342" :y="85" :scale="0.8" label="Router A" sub="Next-Hop Lookup" :labelSize="12.5" />

<!-- Router 2 -->
<ScGlyph kind="lb" :x="578" :y="85" :scale="0.8" label="Router B" sub="Next-Hop Lookup" :labelSize="12.5" />

<!-- Server -->
<rect x="730" y="22" width="176" height="126" rx="16" fill="rgba(16,27,43,0.92)" stroke="#a5b4fc" stroke-width="2" />
<ScGlyph kind="app" :x="818" :y="74" :scale="0.78" label="Server Interface" :labelSize="12.5" />
<text x="818" y="135" text-anchor="middle" fill="#c7d2fe" style="font-size: 11.5px" font-weight="700" class="sc-mono">Dst: 203.0.113.20</text>

<!-- Arrows -->
<ScArrow :x1="194" :y1="85" :x2="306" :y2="85" color="#5eead4" :width="2.5" flow label="Packet" :ly="-12" :labelSize="12" />
<ScArrow :x1="378" :y1="85" :x2="542" :y2="85" color="#5eead4" :width="2.5" flow label="Forward" :ly="-12" :labelSize="12" />
<ScArrow :x1="614" :y1="85" :x2="726" :y2="85" color="#5eead4" :width="2.5" flow label="Deliver" :ly="-12" :labelSize="12" />

<!-- Packet anatomy bar -->
<rect x="130" y="166" width="660" height="40" rx="12" fill="rgba(21,35,56,0.94)" stroke="#f4c14a" stroke-width="1.6" />
<text x="275" y="191" text-anchor="middle" fill="#7dd3fc" style="font-size: 12.5px" font-weight="700" class="sc-mono">Source IP (where to reply)</text>
<line x1="460" y1="174" x2="460" y2="198" stroke="#2a3f5c" stroke-width="1.5" />
<text x="645" y="191" text-anchor="middle" fill="#fde68a" style="font-size: 12.5px" font-weight="700" class="sc-mono">Destination IP (where to deliver)</text>
</svg>

<div class="sc-grid-3 mt-2">
<div class="sc-card" style="padding: 0.72rem 1rem">
<div class="sc-card-title" style="font-size: 1.02rem; color: #5eead4">Assigned to Interfaces</div>
<div class="sc-card-sub" style="font-size: 0.88rem">Given to a server NIC, Wi-Fi adapter, VM, or container — not baked into a machine forever.</div>
</div>
<div class="sc-card" style="padding: 0.72rem 1rem">
<div class="sc-card-title" style="font-size: 1.02rem; color: #f4c14a">Next-Hop Forwarding</div>
<div class="sc-card-sub" style="font-size: 0.88rem">Each router reads the Destination IP and forwards the packet one hop closer to its target.</div>
</div>
<div class="sc-card" style="padding: 0.72rem 1rem">
<div class="sc-card-title" style="font-size: 1.02rem; color: #fb7185">Location ≠ Identity</div>
<div class="sc-card-sub" style="font-size: 0.88rem">Move to another network, restart a container, or scale VMs — the IP address changes.</div>
</div>
</div>

<!--
<div dir="rtl">

اول از همه بیایید تعریف دقیق IP Address رو روشن کنیم. یک IP Address در واقع یک شناسه‌ی عددی هست که به یک رابط شبکه یا network interface اختصاص داده می‌شه؛ مثل کارت شبکه‌ی سرور یا NIC، آداپتور Wi-Fi لپ‌تاپ، یک ماشین مجازی یا VM، یا حتی یک Container.

هر Packet ای که روی شبکه ارسال می‌شه دو فیلد کلیدی داره: Destination IP که مشخص می‌کنه بسته باید به کجا تحویل داده بشه، و Source IP که مشخص می‌کنه گیرنده پاسخ رو باید به کجا برگردونه. در طول مسیر، هر Router به Destination IP نگاه می‌کنه و تصمیم می‌گیره قدم بعدی یا همون next-hop برای نزدیک‌تر کردن بسته به مقصد کدوم Router هست.

نکته‌ی طلایی این اسلاید اینه: IP Address نشان‌دهنده‌ی موقعیت شما توی شبکه هست، نه هویت دائمی یک ماشین فیزیکی. اگه یک سرور چند تا رابط شبکه داشته باشه می‌تونه چند تا IP داشته باشه، و اگه لپ‌تاپ‌تون رو از خونه ببرید کافه یا یک Container ری‌استارت بشه، آدرس IP عوض می‌شه. این تفکیک بین موقعیت و هویت رو توی کل طراحی سیستم باید یادتون نگه دارید.

</div>
-->

---
layout: default
class: sc
section: Foundations
---

<div class="sc-kicker">Layer 2 vs Layer 3</div>

# IP Addresses vs. MAC Addresses

<div class="sc-lead"><b>MAC addresses</b> deliver frames within a local link; <b>IP addresses</b> route packets across networks.</div>

<svg viewBox="0 0 920 226" class="sc-svg mt-1">
<!-- Nodes -->
<ScGlyph kind="user" :x="60" :y="64" :scale="0.72" label="Laptop" :labelSize="12" />
<ScGlyph kind="lb" :x="325" :y="64" :scale="0.72" label="Home Router" :labelSize="12" />
<ScGlyph kind="lb" :x="595" :y="64" :scale="0.72" label="ISP Router" :labelSize="12" />
<ScGlyph kind="app" :x="860" :y="64" :scale="0.72" label="Target Server" :labelSize="12" />

<!-- Hop arrows -->
<ScArrow :x1="94" :y1="64" :x2="291" :y2="64" color="#7dd3fc" :width="2.5" flow label="Hop 1 Frame" :ly="-12" :labelSize="11.5" />
<ScArrow :x1="359" :y1="64" :x2="561" :y2="64" color="#f4c14a" :width="2.5" flow label="Hop 2 Frame" :ly="-12" :labelSize="11.5" />
<ScArrow :x1="629" :y1="64" :x2="826" :y2="64" color="#a5b4fc" :width="2.5" flow label="Hop 3 Frame" :ly="-12" :labelSize="11.5" />

<!-- MAC change boxes -->
<rect x="114" y="116" width="160" height="40" rx="9" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.4" />
<text x="194" y="133" text-anchor="middle" fill="#bae6fd" style="font-size: 10.5px" font-weight="800">MAC REPLACED (L2)</text>
<text x="194" y="149" text-anchor="middle" fill="#93a6bd" style="font-size: 10px" class="sc-mono">Laptop → Home Router</text>

<rect x="380" y="116" width="160" height="40" rx="9" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.4" />
<text x="460" y="133" text-anchor="middle" fill="#fde68a" style="font-size: 10.5px" font-weight="800">MAC REPLACED (L2)</text>
<text x="460" y="149" text-anchor="middle" fill="#93a6bd" style="font-size: 10px" class="sc-mono">Home → ISP Router</text>

<rect x="646" y="116" width="160" height="40" rx="9" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.4" />
<text x="726" y="133" text-anchor="middle" fill="#c7d2fe" style="font-size: 10.5px" font-weight="800">MAC REPLACED (L2)</text>
<text x="726" y="149" text-anchor="middle" fill="#93a6bd" style="font-size: 10px" class="sc-mono">ISP → Target Server</text>

<!-- Invariant IP bar -->
<rect x="60" y="176" width="800" height="38" rx="11" fill="rgba(94,234,212,0.13)" stroke="#5eead4" stroke-width="1.8" />
<text x="460" y="200" text-anchor="middle" fill="#ccfbf1" style="font-size: 13px" font-weight="700" class="sc-mono">IP Address Stays Constant Across Hops (unless rewritten by NAT or a Proxy)</text>
</svg>

<div class="sc-grid-2 mt-2">
<div class="sc-card" style="padding: 0.72rem 1rem; border-color: rgba(125,211,252,0.4)">
<div class="sc-card-title" style="font-size: 1.05rem; color: #7dd3fc">MAC Address (Local Delivery)</div>
<div class="sc-card-sub" style="font-size: 0.9rem">Delivers frames inside a single local network (e.g., laptop to home router). Rewritten at every router hop.</div>
</div>
<div class="sc-card" style="padding: 0.72rem 1rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-card-title" style="font-size: 1.05rem; color: #5eead4">IP Address (Inter-Network Routing)</div>
<div class="sc-card-sub" style="font-size: 0.9rem">Routes packets end-to-end across separate networks. Remains constant from client to target unless altered by NAT or proxies.</div>
</div>
</div>

<!--
<div dir="rtl">

خیلی وقت‌ها این سؤال پیش میاد که وقتی هر کارت شبکه یک MAC Address داره، چرا اصلاً به IP Address نیاز داریم؟ تفاوت این دو تا دقیقاً توی محدوده‌ی عملکردشونه.

MAC Address مسئول تحویل Frame ها داخل یک شبکه‌ی محلی هست؛ مثلاً از لپ‌تاپ شما تا Home Router. اما هر بار که Packet به یک Router می‌رسه و قراره به شبکه‌ی بعدی فرستاده بشه، Frame قبلی باز می‌شه و یک Frame جدید با MAC Address های جدید ساخته می‌شه؛ یعنی MAC Address توی هر Hop عوض می‌شه.

در مقابل، IP Address مسئول مسیریابی Packet ها در سطح شبکه‌های مختلف یا همون Inter-network Routing هست. آدرس IP مبدا و مقصد از لحظه‌ای که بسته از کلاینت خارج می‌شه تا وقتی به سرور مقصد برسه ثابت می‌مونه — مگر اینکه وسط راه دستگاهی مثل NAT یا یک Proxy اون رو بازنویسی کنه که جلوتر دقیق بررسیش می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: IPv4 Architecture
---

<div class="sc-kicker">IPv4 Fundamentals</div>

# IPv4 Addresses &amp; Exhaustion

<div class="sc-lead">32 bits written as four decimal octets (0–255) — yielding <b>2<sup>32</sup> (~4.3 billion)</b> total addresses.</div>

<svg viewBox="0 0 920 218" class="sc-svg mt-1">
<!-- Dotted decimal boxes -->
<rect x="34" y="16" width="186" height="96" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
<text x="127" y="58" text-anchor="middle" fill="#eaf0f8" style="font-size: 32px" font-weight="800" class="sc-mono">192</text>
<text x="127" y="84" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700" class="sc-mono">11000000</text>
<text x="127" y="102" text-anchor="middle" fill="#93a6bd" style="font-size: 10.5px">8 bits (0–255)</text>

<text x="236" y="68" text-anchor="middle" fill="#f4c14a" style="font-size: 34px" font-weight="800">.</text>

<rect x="252" y="16" width="186" height="96" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
<text x="345" y="58" text-anchor="middle" fill="#eaf0f8" style="font-size: 32px" font-weight="800" class="sc-mono">168</text>
<text x="345" y="84" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700" class="sc-mono">10101000</text>
<text x="345" y="102" text-anchor="middle" fill="#93a6bd" style="font-size: 10.5px">8 bits (0–255)</text>

<text x="454" y="68" text-anchor="middle" fill="#f4c14a" style="font-size: 34px" font-weight="800">.</text>

<rect x="470" y="16" width="186" height="96" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
<text x="563" y="58" text-anchor="middle" fill="#eaf0f8" style="font-size: 32px" font-weight="800" class="sc-mono">1</text>
<text x="563" y="84" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700" class="sc-mono">00000001</text>
<text x="563" y="102" text-anchor="middle" fill="#93a6bd" style="font-size: 10.5px">8 bits (0–255)</text>

<text x="672" y="68" text-anchor="middle" fill="#f4c14a" style="font-size: 34px" font-weight="800">.</text>

<rect x="688" y="16" width="186" height="96" rx="14" fill="rgba(244,193,74,0.13)" stroke="#f4c14a" stroke-width="2" />
<text x="781" y="58" text-anchor="middle" fill="#eaf0f8" style="font-size: 32px" font-weight="800" class="sc-mono">10</text>
<text x="781" y="84" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700" class="sc-mono">00001010</text>
<text x="781" y="102" text-anchor="middle" fill="#93a6bd" style="font-size: 10.5px">8 bits (0–255)</text>

<!-- Total bracket -->
<path d="M34 124 V136 H874 V124" fill="none" stroke="#2a3f5c" stroke-width="2" />
<rect x="278" y="146" width="364" height="54" rx="12" fill="rgba(248,113,113,0.12)" stroke="#f87171" stroke-width="1.8" />
<text x="460" y="170" text-anchor="middle" fill="#fecaca" style="font-size: 15px" font-weight="800" class="sc-mono">32 Bits Total → 2³² ≈ 4.3 Billion IPs</text>
<text x="460" y="189" text-anchor="middle" fill="#d5e0ee" style="font-size: 11.5px">Far fewer than global phones, servers, containers, and IoT devices</text>
</svg>

<div class="sc-grid-3 mt-2">
<div class="sc-card" style="padding: 0.7rem 1rem">
<div class="sc-card-title" style="font-size: 1rem; color: #5eead4">Private Addressing</div>
<div class="sc-card-sub" style="font-size: 0.87rem">Reusable internal ranges inside homes, enterprises, and cloud VPCs.</div>
</div>
<div class="sc-card" style="padding: 0.7rem 1rem">
<div class="sc-card-title" style="font-size: 1rem; color: #f4c14a">NAT</div>
<div class="sc-card-sub" style="font-size: 0.87rem">Many private devices share a single public IPv4 address for internet access.</div>
</div>
<div class="sc-card" style="padding: 0.7rem 1rem">
<div class="sc-card-title" style="font-size: 1rem; color: #a5b4fc">IPv6 Adoption</div>
<div class="sc-card-sub" style="font-size: 0.87rem">Long-term architectural solution with a vastly larger 128-bit address space.</div>
</div>
</div>

<!--
<div dir="rtl">

حالا بیایید ساختار IPv4 رو ببینیم که هنوز ستون فقرات بخش بزرگی از اینترنته. یک آدرس IPv4 دقیقاً ۳۲ بیت طول داره. برای اینکه خوندنش برای انسان راحت‌تر باشه، این ۳۲ بیت رو به چهار بخش ۸ بیتی تقسیم می‌کنیم و هر بخش رو به صورت یک عدد ده‌دهی بین ۰ تا ۲۵۵ می‌نویسیم و با نقطه از هم جدا می‌کنیم؛ مثلاً `192.168.1.10`.

وقتی فقط ۳۲ بیت داشته باشیم، کل آدرس‌های ممکن می‌شه ۲ به توان ۳۲، یعنی حدود ۴.۳ میلیارد آدرس. اوایل شکل‌گیری اینترنت ۴.۳ میلیارد عدد خیلی بزرگی به نظر می‌رسید؛ اما با رشد انفجاری گوشی‌های هوشمند، لپ‌تاپ‌ها، سرورها، Container ها و دستگاه‌های متصل به اینترنت، فضای آدرس عمومی IPv4 به پایان رسید که بهش می‌گیم Address Exhaustion.

همین کمبود آدرس باعث شد سه راهکار کلیدی شکل بگیره: اول استفاده از آدرس‌های خصوصی یا Private IPs، دوم فناوری NAT تا چندین دستگاه بتونن یک IP عمومی رو شریک بشن، و سوم طراحی IPv6 به عنوان راه‌حل بلندمدت.

</div>
-->

---
layout: default
class: sc
section: CIDR & Routing
---

<div class="sc-kicker">CIDR &amp; Forwarding</div>

# Network &amp; Host Portions &amp; Routing

<div class="sc-lead">Routers match <b>prefix blocks</b> rather than individual IPs — picking the <b>longest prefix match</b>.</div>

<div class="flex items-stretch gap-5 mt-1">
<!-- Left: Bit split -->
<div style="flex: 1" class="sc-card flex flex-col justify-between">
<div>
<div class="sc-card-title" style="font-size: 1.1rem; color: #fde68a">CIDR Notation: <span class="sc-mono">192.168.1.10/24</span></div>
<div class="sc-card-sub" style="font-size: 0.88rem">Prefix length <span class="sc-mono" style="color: #5eead4">/24</span> marks the first 24 bits as the network portion.</div>
</div>

<svg viewBox="0 0 400 132" class="sc-svg my-2">
<rect x="6" y="18" width="276" height="54" rx="10" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
<text x="144" y="42" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="800" letter-spacing="1">NETWORK PORTION (24 BITS)</text>
<text x="144" y="62" text-anchor="middle" fill="#eaf0f8" style="font-size: 18px" font-weight="800" class="sc-mono">192 . 168 . 1</text>

<rect x="292" y="18" width="102" height="54" rx="10" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2" />
<text x="343" y="42" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="800" letter-spacing="1">HOST (8 BITS)</text>
<text x="343" y="62" text-anchor="middle" fill="#eaf0f8" style="font-size: 18px" font-weight="800" class="sc-mono">. 10</text>

<text x="144" y="96" text-anchor="middle" fill="#93a6bd" style="font-size: 11.5px">Identifies which network</text>
<text x="343" y="96" text-anchor="middle" fill="#93a6bd" style="font-size: 11.5px">Specific device</text>
</svg>

<div class="tiny muted">Grouping devices into prefix blocks keeps global routing tables compact and fast to search.</div>
</div>

<!-- Right: Routing table & LPM -->
<div style="flex: 1.15" class="sc-card flex flex-col justify-between">
<div>
<div class="sc-card-title" style="font-size: 1.1rem; color: #5eead4">Longest Prefix Match Lookup</div>
<div class="sc-card-sub" style="font-size: 0.88rem">Incoming destination: <span class="sc-mono" style="color: #eaf0f8; font-weight: 700">10.0.2.45</span></div>
</div>

<table class="sc-table mt-2" style="font-size: 0.92rem">
<thead>
<tr>
<th style="width: 34%">Prefix</th>
<th style="width: 34%">Next Hop</th>
<th>Match?</th>
</tr>
</thead>
<tbody>
<tr>
<td class="sc-mono" style="color: #d5e0ee">10.0.0.0/16</td>
<td>VPC Local</td>
<td><span style="color: #93a6bd">Matches (16 bits)</span></td>
</tr>
<tr style="background: rgba(52,211,153,0.12)">
<td class="sc-mono" style="color: #34d399">10.0.2.0/24</td>
<td style="color: #a7f3d0; font-weight: 700">App Subnet</td>
<td><span class="sc-chip good" style="font-size: 0.72rem; padding: 0.12rem 0.5rem">Winner (/24)</span></td>
</tr>
<tr>
<td class="sc-mono" style="color: #fde68a">0.0.0.0/0</td>
<td>Default Gateway</td>
<td><span style="color: #93a6bd">Fallback route</span></td>
</tr>
</tbody>
</table>

<div class="tiny muted mt-2">When multiple routes match, the router always selects the <b>most specific prefix</b>. <code class="sc-mono">0.0.0.0/0</code> catches everything else.</div>
</div>
</div>

<!--
<div dir="rtl">

برای اینکه Router ها بتونن میلیون‌ها دستگاه رو بدون ذخیره کردن تک‌تک IP ها مسیریابی کنن، هر آدرس IP به دو بخش منطقی تقسیم می‌شه: Network Portion که مشخص می‌کنه کدوم شبکه، و Host Portion که مشخص می‌کنه کدوم دستگاه داخل اون شبکه.

این تقسیم‌بندی رو با CIDR Notation نشون می‌دیم؛ مثلاً `192.168.1.10/24`. اون `/24` که بهش می‌گیم Prefix Length، نشون می‌ده ۲۴ بیت اول آدرس متعلق به بخش شبکه هست و ۸ بیت باقی‌مونده متعلق به دستگاه‌ها یا Host ها.

حالا وقتی یک Packet به Router می‌رسه و مقصدش مثلاً `10.0.2.45` هست، ممکنه چند تا ردیف توی جدول مسیریابی یا Routing Table باهاش هم‌خوانی داشته باشن: هم `10.0.0.0/16`، هم `10.0.2.0/24` و هم `0.0.0.0/0`. اینجا قانون Longest Prefix Match اجرا می‌شه: Router همیشه خاص‌ترین مسیر یعنی بلندترین Prefix رو انتخاب می‌کنه که توی این مثال `/24` هست. و ردیف `0.0.0.0/0` هم به عنوان Default Route یا مسیر پیش‌فرض عمل می‌کنه برای هر آدرسی که هیچ مسیر خاص‌تری براش پیدا نشه.

</div>
-->

---
layout: default
class: sc
section: CIDR & Routing
---

<div class="sc-kicker">Subnet Sizing</div>

# CIDR Notation &amp; Address Blocks

<div class="sc-lead">Shorter prefix = larger block. Every extra prefix bit <b>halves</b> the number of addresses.</div>

<table class="sc-table mt-1" style="font-size: 0.98rem">
<thead>
<tr>
<th style="width: 15%">Prefix</th>
<th style="width: 22%">Total Addresses</th>
<th style="width: 18%">Host Bits</th>
<th>Typical Use Case</th>
</tr>
</thead>
<tbody>
<tr>
<td class="sc-mono" style="color: #5eead4">/16</td>
<td class="sc-mono" style="color: #eaf0f8">65,536</td>
<td class="sc-mono">16 bits (2<sup>16</sup>)</td>
<td>Cloud VPCs and large enterprise networks</td>
</tr>
<tr>
<td class="sc-mono" style="color: #5eead4">/20</td>
<td class="sc-mono" style="color: #eaf0f8">4,096</td>
<td class="sc-mono">12 bits (2<sup>12</sup>)</td>
<td>Medium subnets for growing service tiers</td>
</tr>
<tr>
<td class="sc-mono" style="color: #fde68a">/24</td>
<td class="sc-mono" style="color: #eaf0f8">256</td>
<td class="sc-mono">8 bits (2<sup>8</sup>)</td>
<td>Most common subnet size</td>
</tr>
<tr>
<td class="sc-mono" style="color: #a5b4fc">/28</td>
<td class="sc-mono" style="color: #eaf0f8">16</td>
<td class="sc-mono">4 bits (2<sup>4</sup>)</td>
<td>Small network segments</td>
</tr>
<tr>
<td class="sc-mono" style="color: #fb7185">/32</td>
<td class="sc-mono" style="color: #eaf0f8">1</td>
<td class="sc-mono">0 bits (2<sup>0</sup>)</td>
<td>Single exact IP address (e.g., firewall rules)</td>
</tr>
</tbody>
</table>

<div class="sc-grid-2 mt-3">
<div class="sc-card" style="padding: 0.7rem 1rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-card-title" style="font-size: 1rem; color: #fde68a">Network &amp; Broadcast Reservations</div>
<div class="sc-card-sub" style="font-size: 0.87rem">In standard subnets, the first IP (network address) and last IP (broadcast address) cannot be assigned to hosts.</div>
</div>
<div class="sc-card" style="padding: 0.7rem 1rem; border-color: rgba(251,113,133,0.4)">
<div class="sc-card-title" style="font-size: 1rem; color: #fecdd3">Cloud Provider Reserves</div>
<div class="sc-card-sub" style="font-size: 0.87rem">Cloud platforms reserve extra IPs per subnet — e.g., <b>AWS reserves 5 IPs</b> (leaving 251 usable in a <span class="sc-mono">/24</span>, or 11 in a <span class="sc-mono">/28</span>).</div>
</div>
</div>

<!--
<div dir="rtl">

وقتی داریم شبکه و زیرساخت کلود طراحی می‌کنیم، خیلی مهمه که اندازه‌ی بلوک‌های CIDR رو سریع بتونیم تخمین بزنیم. قانونش خیلی ساده‌ست: هر چی Prefix کوتاه‌تر باشه، بلوک بزرگ‌تره؛ و هر یک بیتی که به Prefix اضافه می‌کنیم، تعداد آدرس‌ها نصف می‌شه.

توی این جدول پرکاربردترین اندازه‌ها رو می‌بینیم:
- `/16` یعنی ۶۵,۵۳۶ آدرس، که معمولاً برای کل یک VPC یا شبکه‌های بزرگ سازمانی استفاده می‌شه.
- `/20` یعنی ۴,۰۹۶ آدرس، مناسب Subnet های متوسط.
- `/24` یعنی ۲۵۶ آدرس، رایج‌ترین اندازه‌ی Subnet توی اکثر شبکه‌ها.
- `/28` فقط ۱۶ آدرس داره، برای بخش‌های خیلی کوچیک.
- و `/32` یعنی دقیقاً ۱ آدرس تک، که معمولاً توی قوانین Firewall وقتی می‌خوایم به یک IP مشخص اشاره کنیم به کار می‌ره.

فقط یک نکته‌ی خیلی مهم توی محاسبه‌ی آدرس‌های قابل استفاده یا Usable Addresses یادتون باشه: توی شبکه‌های استاندارد، اولین آدرس برای Network و آخرین آدرس برای Broadcast رزرو می‌شه. توی محیط‌های کلود حتی بیشتر از این هم رزرو می‌شه؛ مثلاً AWS توی هر Subnet دقیقاً ۵ تا آدرس IP رو برای خودش رزرو می‌کنه. یعنی توی یک `/24` به جای ۲۵۶ تا، ۲۵۱ آدرس قابل استفاده دارید و توی یک `/28` فقط ۱۱ تا!

</div>
-->

---
layout: default
class: sc
section: Subnets & VPCs
---

<div class="sc-kicker">Network Segmentation</div>

# Subnets: Organizing Traffic

<div class="sc-lead">Carving a VPC range (<span class="sc-mono" style="color: #5eead4">10.0.0.0/16</span>) into isolated tiers for security and traffic control.</div>

<svg viewBox="0 0 920 258" class="sc-svg mt-1">
<!-- Internet user -->
<ScGlyph kind="user" :x="44" :y="128" :scale="0.78" label="Internet" sub="Users" :labelSize="12" />

<!-- VPC outer container -->
<rect x="128" y="10" width="778" height="238" rx="18" fill="rgba(16,27,43,0.82)" stroke="#2a3f5c" stroke-width="2" stroke-dasharray="6 4" />
<text x="150" y="34" fill="#93a6bd" style="font-size: 11.5px" font-weight="800" letter-spacing="1.4">VPC ADDRESS RANGE · <tspan fill="#5eead4" class="sc-mono">10.0.0.0/16</tspan></text>

<!-- Public Subnet -->
<rect x="150" y="50" width="218" height="178" rx="14" fill="rgba(94,234,212,0.09)" stroke="#5eead4" stroke-width="1.8" />
<text x="259" y="72" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">PUBLIC SUBNET</text>
<text x="259" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px" font-weight="700" class="sc-mono">10.0.1.0/24</text>
<ScGlyph kind="lb" :x="259" :y="144" :scale="0.82" label="Load Balancer" sub="Internet-facing" :labelSize="12" />

<!-- Private App Subnet -->
<rect x="408" y="50" width="218" height="178" rx="14" fill="rgba(165,180,252,0.09)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="517" y="72" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="800">PRIVATE APP SUBNET</text>
<text x="517" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px" font-weight="700" class="sc-mono">10.0.2.0/24</text>
<ScGlyph kind="app" :x="517" :y="144" :scale="0.82" label="App Servers" sub="No direct internet" :labelSize="12" />

<!-- Private DB Subnet -->
<rect x="666" y="50" width="218" height="178" rx="14" fill="rgba(244,193,74,0.09)" stroke="#f4c14a" stroke-width="1.8" />
<text x="775" y="72" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">PRIVATE DB SUBNET</text>
<text x="775" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px" font-weight="700" class="sc-mono">10.0.3.0/24</text>
<ScGlyph kind="db" :x="775" :y="144" :scale="0.82" label="Databases" sub="App subnet only" :labelSize="12" />

<!-- Arrows -->
<ScArrow :x1="78" :y1="144" :x2="222" :y2="144" color="#5eead4" :width="2.4" flow />
<ScArrow :x1="296" :y1="144" :x2="480" :y2="144" color="#a5b4fc" :width="2.4" flow />
<ScArrow :x1="554" :y1="144" :x2="738" :y2="144" color="#f4c14a" :width="2.4" flow />
</svg>

<div class="sc-chips mt-2" style="justify-content: center">
<span class="sc-chip teal" style="font-size: 0.92rem">Separation of concerns by tier</span>
<span class="sc-chip gold" style="font-size: 0.92rem">Strict isolation: DB accepts traffic only from 10.0.2.0/24</span>
</div>

<!--
<div dir="rtl">

حالا که CIDR رو شناختیم، می‌تونیم ببینیم Subnet ها چطور ترافیک شبکه رو سازمان‌دهی می‌کنن. یک Subnet در واقع شبکه‌ی کوچیک‌تری هست که از دل یک بازه‌ی بزرگ‌تر مثل `10.0.0.0/16` برش خورده.

چرا همه‌ی سرورها رو توی یک شبکه‌ی بزرگ نمی‌ذاریم؟ برای جداسازی مسئولیت‌ها و امنیت. توی این معماری استاندارد کلود ببینید چطور یک VPC رو تقسیم کردیم:
- یک Public Subnet با بازه‌ی `10.0.1.0/24` که فقط Load Balancer های رو به اینترنت داخلش قرار می‌گیرن.
- یک Private Subnet با بازه‌ی `10.0.2.0/24` برای Application Server ها که هیچ دسترسی مستقیم از اینترنت ندارن.
- و یک Private Subnet دیگه با بازه‌ی `10.0.3.0/24` مخصوص Database ها.

با این تقسیم‌بندی، خیلی تمیز می‌تونیم قوانین امنیتی بذاریم که دیتابیس‌ها فقط و فقط ترافیکی رو بپذیرن که از Subnet سرورهای اپلیکیشن یعنی `10.0.2.0/24` میاد. به این ترتیب سطح حمله یا Attack Surface سیستم به شدت کم می‌شه.

</div>
-->

---
layout: default
class: sc
section: Subnets & VPCs
---

<div class="sc-kicker">Cloud Architecture</div>

# Virtual Networks &amp; CIDR Planning

<div class="sc-lead">AWS VPC, Azure VNet, and GCP VPC isolate cloud workloads — but poor CIDR planning is painful to fix later.</div>

<div class="sc-grid-2 mt-1">
<!-- Left: Public vs Private route tables -->
<div class="sc-card">
<div class="sc-card-title" style="font-size: 1.08rem; color: #5eead4">Public vs. Private Subnets</div>
<div class="sc-card-sub" style="font-size: 0.86rem; margin-bottom: 0.55rem">The difference is defined by the subnet's <b>route table</b>.</div>

<div class="panel panel-teal mb-2" style="padding: 0.6rem 0.85rem">
<div style="font-size: 0.85rem; font-weight: 700; color: #99f6e4">Public Subnet Route Table</div>
<div class="sc-mono mt-1" style="font-size: 0.78rem; color: #eaf0f8">10.0.0.0/16 → Local<br/>0.0.0.0/0 &nbsp;&nbsp;→ Internet Gateway (IGW)</div>
</div>

<div class="panel" style="padding: 0.6rem 0.85rem">
<div style="font-size: 0.85rem; font-weight: 700; color: #c7d2fe">Private Subnet Route Table</div>
<div class="sc-mono mt-1" style="font-size: 0.78rem; color: #eaf0f8">10.0.0.0/16 → Local<br/><span style="color: #93a6bd">No direct route to Internet Gateway</span></div>
</div>

<div class="tiny muted mt-2"><b>Best Practices:</b> Avoid default CIDR ranges, plan across regions &amp; corporate networks, and size generously for scale.</div>
</div>

<!-- Right: Two costly mistakes -->
<div class="flex flex-col gap-3">
<div class="sc-card bad" style="padding: 0.8rem 1rem">
<div class="flex items-center justify-between">
<div class="sc-card-title" style="font-size: 1.05rem; color: #fecaca">Mistake 1: Overlapping CIDRs</div>
<span class="sc-chip bad" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Breaks Peering</span>
</div>
<div class="sc-card-sub" style="font-size: 0.86rem; color: #e2e8f0">
If VPC-A and VPC-B both use <span class="sc-mono" style="color: #fecaca">10.0.0.0/16</span>, connecting them via <b>VPC Peering</b> or <b>VPN</b> fails because routers cannot distinguish ambiguous destinations.
</div>
</div>

<div class="sc-card bad" style="padding: 0.8rem 1rem">
<div class="flex items-center justify-between">
<div class="sc-card-title" style="font-size: 1.05rem; color: #fecaca">Mistake 2: Subnets Too Small</div>
<span class="sc-chip bad" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">IP Exhaustion</span>
</div>
<div class="sc-card-sub" style="font-size: 0.86rem; color: #e2e8f0">
Undersized subnets run out of IPs under growth — especially in <b>Kubernetes</b>, where every pod can consume a VPC IP during scaling.
</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

توی ارائه‌دهنده‌های کلود مثل AWS VPC، Azure VNet و GCP VPC، کل این ساختار به صورت شبکه‌های مجازی یا Virtual Networks پیاده‌سازی می‌شه. یک نکته‌ی فنی مهم اینه که چی باعث می‌شه یک Subnet به اسم Public یا Private شناخته بشه؟ صرفاً جدول مسیر یا Route Table اون! یک Public Subnet مسیری برای `0.0.0.0/0` به سمت Internet Gateway داره، ولی یک Private Subnet چنین مسیر مستقیمی به اینترنت نداره.

اما توی برنامه‌ریزی CIDR برای VPC ها، دو اشتباه خیلی پرهزینه هست که بعداً اصلاح کردنشون واقعاً دردسر داره:
اشتباه اول: Overlapping CIDR Ranges. اگه مثلاً دو تا VPC یا یک VPC و شبکه‌ی شرکت هر دو از بازه‌ی یکسان `10.0.0.0/16` استفاده کنن، وقتی بخواید این دو تا شبکه رو با VPC Peering یا VPN به هم وصل کنید، کار نمی‌کنه چون Router ها نمی‌فهمن بسته باید به کدوم سمت بره.

اشتباه دوم: انتخاب Subnet های خیلی کوچیک. وقتی سیستم رشد می‌کنه، به‌خصوص توی کلاسترهای Kubernetes که هر Pod می‌تونه یک آدرس IP اختصاصی بگیره، خیلی سریع با IP Exhaustion مواجه می‌شید و دیگه نمی‌تونید Scale کنید. پس از همون اول از بازه‌های پیش‌فرض دوری کنید و با دید رشد آینده و چندریجنه برنامه‌ریزی کنید.

</div>
-->

---
layout: default
class: sc
section: Public vs Private
---

<div class="sc-kicker">RFC 1918 &amp; Internet Routing</div>

# Public vs. Private IP Addresses

<div class="sc-lead">Public IPs are globally routable; <b>RFC 1918</b> private IPs are reserved for internal networks.</div>

<svg viewBox="0 0 920 182" class="sc-svg mt-1">
<!-- Public Internet -->
<rect x="10" y="16" width="234" height="150" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="1.6" stroke-dasharray="5 4" />
<text x="127" y="38" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="800" letter-spacing="1.2">PUBLIC INTERNET</text>
<ScGlyph kind="user" :x="127" :y="96" :scale="0.82" label="External User" :labelSize="12.5" />
<text x="127" y="154" text-anchor="middle" fill="#7dd3fc" style="font-size: 11px" font-weight="700" class="sc-mono">Public IP</text>

<!-- Public LB -->
<rect x="304" y="24" width="180" height="134" rx="16" fill="rgba(16,27,43,0.94)" stroke="#5eead4" stroke-width="2" />
<ScGlyph kind="lb" :x="394" :y="78" :scale="0.8" label="Load Balancer" :labelSize="12.5" />
<text x="394" y="138" text-anchor="middle" fill="#5eead4" style="font-size: 12px" font-weight="800" class="sc-mono">203.0.113.20</text>
<text x="394" y="151" text-anchor="middle" fill="#93a6bd" style="font-size: 9.5px">Globally Routable</text>

<!-- Private Internal Network -->
<rect x="542" y="16" width="368" height="150" rx="16" fill="rgba(165,180,252,0.08)" stroke="#a5b4fc" stroke-width="1.6" stroke-dasharray="5 4" />
<text x="726" y="38" text-anchor="middle" fill="#c7d2fe" style="font-size: 11px" font-weight="800" letter-spacing="1.2">PRIVATE INTERNAL NETWORK (RFC 1918)</text>

<ScGlyph kind="app" :x="634" :y="92" :scale="0.78" label="App Server" :labelSize="12" />
<text x="634" y="152" text-anchor="middle" fill="#c7d2fe" style="font-size: 11.5px" font-weight="700" class="sc-mono">10.0.2.11</text>

<ScGlyph kind="db" :x="818" :y="92" :scale="0.78" label="Database" :labelSize="12" />
<text x="818" y="152" text-anchor="middle" fill="#fde68a" style="font-size: 11.5px" font-weight="700" class="sc-mono">10.0.3.5</text>

<!-- Arrows -->
<ScArrow :x1="164" :y1="92" :x2="300" :y2="92" color="#5eead4" :width="2.4" flow />
<ScArrow :x1="488" :y1="92" :x2="598" :y2="92" color="#a5b4fc" :width="2.4" flow />
<ScArrow :x1="670" :y1="92" :x2="782" :y2="92" color="#f4c14a" :width="2.4" flow />
</svg>

<div class="sc-grid-3 mt-2">
<div class="sc-card" style="padding: 0.65rem 0.95rem">
<div class="sc-card-title sc-mono" style="font-size: 1.05rem; color: #5eead4">10.0.0.0/8</div>
<div class="sc-card-sub" style="font-size: 0.84rem"><b>~16.7M</b> addresses · Cloud VPCs &amp; large internal networks</div>
</div>
<div class="sc-card" style="padding: 0.65rem 0.95rem">
<div class="sc-card-title sc-mono" style="font-size: 1.05rem; color: #f4c14a">172.16.0.0/12</div>
<div class="sc-card-sub" style="font-size: 0.84rem"><b>~1M</b> addresses · Enterprise networks &amp; containers</div>
</div>
<div class="sc-card" style="padding: 0.65rem 0.95rem">
<div class="sc-card-title sc-mono" style="font-size: 1.05rem; color: #a5b4fc">192.168.0.0/16</div>
<div class="sc-card-sub" style="font-size: 0.84rem"><b>~65k</b> addresses · Home &amp; small office networks</div>
</div>
</div>

<!--
<div dir="rtl">

توی دنیای IPv4 همه‌ی آدرس‌ها به اینترنت عمومی متصل نیستن؛ ما دو دسته‌ی اصلی داریم: Public IP ها که در کل اینترنت یکتا و قابل مسیریابی هستن، و Private IP ها که طبق استاندارد RFC 1918 برای شبکه‌های داخلی رزرو شدن و مستقیماً روی اینترنت عمومی Route نمی‌شن.

سه بازه‌ی معروف RFC 1918 که هر مهندس سیستمی باید از حفظ باشه این‌ها هستن:
- `10.0.0.0/8` با حدود ۱۶.۷ میلیون آدرس، که انتخاب اصلی برای Cloud VPC ها و شبکه‌های بزرگ داخلیه.
- `172.16.0.0/12` با حدود ۱ میلیون آدرس، که زیاد توی شبکه‌های سازمانی و محیط‌های Container می‌بینیم.
- و `192.168.0.0/16` با حدود ۶۵ هزار آدرس، که توی شبکه‌های خونگی و دفاتر کوچیک رایجه.

توی معماری واقعی، کاربر از اینترنت عمومی به یک Load Balancer با آدرس عمومی مثلاً `203.0.113.20` وصل می‌شه. بعد خود Load Balancer ترافیک رو داخل شبکه‌ی خصوصی می‌فرسته به سرور اپلیکیشن با آدرس `10.0.2.11` و اون هم با دیتابیس روی آدرس خصوصی `10.0.3.5` صحبت می‌کنه. اما یک سؤال مهم: اگه همین سرور خصوصی بخواد یک API بیرونی رو صدا بزنه یا آپدیت نرم‌افزاری دانلود کنه چیکار می‌کنه؟ جواب توی اسلاید بعدیه.

</div>
-->

---
layout: default
class: sc
section: NAT
---

<div class="sc-kicker">Outbound Connectivity</div>

# Network Address Translation (NAT)

<div class="sc-lead">Translates private source IPs and ports into a shared public IP so private servers can reach the internet.</div>

<svg viewBox="0 0 920 228" class="sc-svg mt-1">
<!-- Private servers -->
<rect x="12" y="16" width="188" height="78" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="106" y="44" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="700">App Server 1</text>
<text x="106" y="68" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700" class="sc-mono">10.0.2.11:51001</text>

<rect x="12" y="128" width="188" height="78" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="106" y="156" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="700">App Server 2</text>
<text x="106" y="180" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700" class="sc-mono">10.0.2.12:51002</text>

<!-- NAT Gateway with Translation Table -->
<rect x="278" y="14" width="364" height="196" rx="16" fill="rgba(21,35,56,0.95)" stroke="#f4c14a" stroke-width="2" />
<text x="460" y="40" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800" letter-spacing="1.2">NAT GATEWAY · STATE TABLE</text>
<text x="460" y="59" text-anchor="middle" fill="#93a6bd" style="font-size: 11px" class="sc-mono">Public IP: 198.51.100.50</text>

<rect x="296" y="72" width="328" height="122" rx="10" fill="rgba(7,16,24,0.68)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="312" y="96" fill="#93a6bd" style="font-size: 10.5px" font-weight="800">PRIVATE SRC</text>
<text x="476" y="96" fill="#93a6bd" style="font-size: 10.5px" font-weight="800">TRANSLATED PUBLIC</text>
<line x1="308" y1="106" x2="612" y2="106" stroke="#2a3f5c" stroke-width="1" />
<text x="312" y="132" fill="#c7d2fe" style="font-size: 11.5px" font-weight="700" class="sc-mono">10.0.2.11:51001</text>
<text x="454" y="132" fill="#f4c14a" style="font-size: 12px" font-weight="800">→</text>
<text x="476" y="132" fill="#5eead4" style="font-size: 11.5px" font-weight="700" class="sc-mono">198.51.100.50:40001</text>

<text x="312" y="168" fill="#c7d2fe" style="font-size: 11.5px" font-weight="700" class="sc-mono">10.0.2.12:51002</text>
<text x="454" y="168" fill="#f4c14a" style="font-size: 12px" font-weight="800">→</text>
<text x="476" y="168" fill="#5eead4" style="font-size: 11.5px" font-weight="700" class="sc-mono">198.51.100.50:40002</text>

<!-- External API -->
<rect x="720" y="64" width="188" height="96" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
<ScGlyph kind="app" :x="764" :y="112" :scale="0.68" labelPos="none" />
<text x="844" y="106" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="700">External API</text>
<text x="844" y="126" text-anchor="middle" fill="#99f6e4" style="font-size: 11px">Sees NAT IP only</text>

<!-- Arrows -->
<ScArrow :x1="204" :y1="56" :x2="274" :y2="86" color="#a5b4fc" :width="2.2" flow />
<ScArrow :x1="204" :y1="166" :x2="274" :y2="140" color="#a5b4fc" :width="2.2" flow />
<ScArrow :x1="646" :y1="112" :x2="716" :y2="112" color="#5eead4" :width="2.5" flow both />
</svg>

<div class="sc-chips mt-2" style="justify-content: center">
<span class="sc-chip bad" style="font-size: 0.84rem">State table saturation</span>
<span class="sc-chip bad" style="font-size: 0.84rem">Port exhaustion under heavy load</span>
<span class="sc-chip bad" style="font-size: 0.84rem">Idle timeout drops</span>
<span class="sc-chip bad" style="font-size: 0.84rem">Shared public IP rate-limiting</span>
</div>

<!--
<div dir="rtl">

راهکار دسترسی سرورهای خصوصی به اینترنت عمومی بدون اینکه به هر کدوم یک IP عمومی بدیم، NAT یا Network Address Translation هست.

NAT Gateway چطور کار می‌کنه؟ وقتی سرور خصوصی `10.0.2.11` از پورت `51001` درخواستی به یک API بیرونی می‌فرسته، NAT Gateway آدرس مبدا و پورتش رو بازنویسی می‌کنه به آدرس عمومی خودش یعنی `198.51.100.50` و یک پورت خروجی مثل `40001`. هم‌زمان این نگاشت رو توی یک State Table ذخیره می‌کنه تا وقتی پاسخ از اینترنت برگشت، دقیقاً بدونه باید به کدوم سرور داخلی برش گردونه.

این کار هم باعث صرفه‌جویی توی فضای IPv4 می‌شه و هم به سرورهای خصوصی اجازه می‌ده API های بیرونی رو صدا بزنن و آپدیت بگیرن. اما توی مقیاس بالا، NAT چالش‌های عملیاتی جدی داره:
- جدول State ممکنه زیر بار سنگین پر بشه،
- تعداد پورت‌های خروجی محدوده و ممکنه دچار Port Exhaustion بشید،
- کانکشن‌های بی‌کار ممکنه به خاطر Idle Timeout قطع بشن،
- و چون همه‌ی سرورها پشت یک IP عمومی مشترک هستن، ممکنه سرویس بیرونی کل ترافیک شما رو Rate-Limit کنه.

</div>
-->

---
layout: default
class: sc
section: Addressing Lifecycle
---

<div class="sc-kicker">Allocation Models</div>

# Static vs. Dynamic IP Addresses

<div class="sc-lead">In modern cloud environments, server IPs are ephemeral — <b>never hardcode them</b> in application code.</div>

<div class="sc-grid-2 mt-1">
<!-- Static IP -->
<div class="sc-card" style="border-color: rgba(244,193,74,0.45)">
<div class="flex items-center justify-between">
<div class="sc-card-title" style="color: #fde68a">Static IP Address</div>
<span class="sc-chip gold" style="font-size: 0.76rem; padding: 0.14rem 0.6rem">Fixed · Predictable</span>
</div>
<div class="sc-card-sub" style="font-size: 0.88rem; margin-bottom: 0.6rem">Explicitly reserved address (e.g., AWS Elastic IP).</div>

<svg viewBox="0 0 400 112" class="sc-svg">
<rect x="14" y="24" width="142" height="62" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="1.8" />
<text x="85" y="51" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="800">ELASTIC IP</text>
<text x="85" y="70" text-anchor="middle" fill="#eaf0f8" style="font-size: 12.5px" font-weight="700" class="sc-mono">203.0.113.55</text>

<ScArrow :x1="160" :y1="55" :x2="238" :y2="55" color="#f4c14a" :width="2.4" label="Pinned" :ly="-10" :labelSize="11.5" />

<rect x="242" y="24" width="144" height="62" rx="12" fill="rgba(16,27,43,0.9)" stroke="#2a3f5c" stroke-width="1.8" />
<text x="314" y="51" text-anchor="middle" fill="#eaf0f8" style="font-size: 12.5px" font-weight="700">Gateway / Endpoint</text>
<text x="314" y="70" text-anchor="middle" fill="#93a6bd" style="font-size: 10.5px">Stable external identity</text>
</svg>

<ul class="list-tight mt-2" style="font-size: 0.88rem">
<li>Used for external partner API allowlists</li>
<li>Predictable ingress / egress endpoints</li>
</ul>
</div>

<!-- Dynamic IP -->
<div class="sc-card" style="border-color: rgba(94,234,212,0.45)">
<div class="flex items-center justify-between">
<div class="sc-card-title" style="color: #99f6e4">Dynamic IP Address</div>
<span class="sc-chip teal" style="font-size: 0.76rem; padding: 0.14rem 0.6rem">DHCP · Ephemeral</span>
</div>
<div class="sc-card-sub" style="font-size: 0.88rem; margin-bottom: 0.6rem">Assigned automatically and changes over time.</div>

<svg viewBox="0 0 400 112" class="sc-svg">
<rect x="10" y="14" width="118" height="36" rx="9" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.5" />
<text x="69" y="36" text-anchor="middle" fill="#eaf0f8" style="font-size: 11px" font-weight="700" class="sc-mono">Pod A · .2.14</text>

<rect x="10" y="62" width="118" height="36" rx="9" fill="rgba(248,113,113,0.12)" stroke="#f87171" stroke-width="1.5" stroke-dasharray="4 3" />
<text x="69" y="84" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="700" class="sc-mono">Pod B · replaced</text>

<ScArrow :x1="134" :y1="56" :x2="210" :y2="56" color="#5eead4" :width="2.2" flow label="Scale" :ly="-10" :labelSize="11" />

<rect x="216" y="14" width="174" height="84" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="303" y="42" text-anchor="middle" fill="#c7d2fe" style="font-size: 11px" font-weight="800">NEW EPHEMERAL IPs</text>
<text x="303" y="64" text-anchor="middle" fill="#eaf0f8" style="font-size: 11.5px" class="sc-mono">10.0.2.88 · 10.0.2.91</text>
<text x="303" y="84" text-anchor="middle" fill="#93a6bd" style="font-size: 10.5px">Auto-scaling / K8s Pods</text>
</svg>

<ul class="list-tight mt-2" style="font-size: 0.88rem">
<li>Auto-scaling instances &amp; replacement VMs get new IPs</li>
<li>Kubernetes pods receive fresh IPs on every restart</li>
</ul>
</div>
</div>

<div class="sc-chips mt-3" style="justify-content: center">
<span class="sc-chip bad" style="font-size: 0.92rem">Rule of Thumb: Never hardcode server IP addresses into application code</span>
</div>

<!--
<div dir="rtl">

یک تصمیم مهم دیگه توی طراحی شبکه، انتخاب بین Static IP و Dynamic IP هست.

Static IP یک آدرس ثابت و رزروشده‌ست؛ مثل Elastic IP توی AWS. این نوع آدرس وقتی به درد می‌خوره که یک Endpoint قابل پیش‌بینی نیاز دارید، یا مثلاً یک سرویس بیرونی از شما می‌خواد IP ثابت‌تون رو بهشون بدید تا توی Allowlist قرار بدن.

اما واقعیت دنیای کلود اینه که اکثریت ماشین‌ها و سرویس‌ها از Dynamic IP استفاده می‌کنن که به صورت خودکار توسط DHCP اختصاص داده می‌شه و مدام در حال تغییره. وقتی Auto-scaling یک سرور جدید بالا میاره، وقتی یک سرور خراب جایگزین می‌شه، یا وقتی یک Pod توی Kubernetes ری‌استارت می‌شه، یک IP کاملاً جدید می‌گیره.

به همین دلیل یک قانون طلایی داریم: هیچ‌وقت آدرس IP سرورها رو توی کد اپلیکیشن‌تون Hardcode نکنید! به جای اون باید به لایه‌های پویا برای پیدا کردن سرویس‌ها تکیه کنید.

</div>
-->

---
layout: default
class: sc
section: Discovery
---

<div class="sc-kicker">Decoupling from IPs</div>

# DNS, Load Balancers &amp; Service Discovery

<div class="sc-lead">Applications talk to <b>names and abstractions</b> — infrastructure resolves them to healthy IPs dynamically.</div>

<svg viewBox="0 0 920 226" class="sc-svg mt-1">
<!-- Client -->
<ScGlyph kind="user" :x="56" :y="112" :scale="0.78" label="Client" :labelSize="12.5" />

<!-- DNS -->
<rect x="148" y="14" width="194" height="72" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
<text x="245" y="39" text-anchor="middle" fill="#99f6e4" style="font-size: 12.5px" font-weight="800">DNS Resolution</text>
<text x="245" y="59" text-anchor="middle" fill="#eaf0f8" style="font-size: 11px" class="sc-mono">api.example.com → LB IP</text>
<text x="245" y="75" text-anchor="middle" fill="#93a6bd" style="font-size: 10px">Cached via TTL</text>

<!-- Load Balancer -->
<rect x="176" y="116" width="138" height="92" rx="14" fill="rgba(16,27,43,0.92)" stroke="#f4c14a" stroke-width="2" />
<ScGlyph kind="lb" :x="245" :y="154" :scale="0.72" label="Load Balancer" :labelSize="11.5" />

<!-- Healthy Backends -->
<rect x="404" y="24" width="166" height="52" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="487" y="48" text-anchor="middle" fill="#eaf0f8" style="font-size: 12.5px" font-weight="700">API Instance 1</text>
<text x="487" y="65" text-anchor="middle" fill="#a7f3d0" style="font-size: 10.5px" class="sc-mono">10.0.2.11 · Healthy</text>

<rect x="404" y="92" width="166" height="52" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="487" y="116" text-anchor="middle" fill="#eaf0f8" style="font-size: 12.5px" font-weight="700">API Instance 2</text>
<text x="487" y="133" text-anchor="middle" fill="#a7f3d0" style="font-size: 10.5px" class="sc-mono">10.0.2.18 · Healthy</text>

<rect x="404" y="160" width="166" height="52" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="487" y="184" text-anchor="middle" fill="#eaf0f8" style="font-size: 12.5px" font-weight="700">API Instance 3</text>
<text x="487" y="201" text-anchor="middle" fill="#a7f3d0" style="font-size: 10.5px" class="sc-mono">10.0.2.24 · Healthy</text>

<!-- Service Discovery -->
<rect x="656" y="46" width="252" height="134" rx="16" fill="rgba(21,35,56,0.94)" stroke="#d8b4fe" stroke-width="2" />
<text x="782" y="74" text-anchor="middle" fill="#e9d5ff" style="font-size: 12.5px" font-weight="800" letter-spacing="1">INTERNAL SERVICE DISCOVERY</text>
<text x="782" y="102" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px" font-weight="600">Kubernetes Services</text>
<text x="782" y="124" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px" font-weight="600">Consul · AWS Cloud Map</text>
<text x="782" y="156" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">Microservices locate live peers dynamically</text>

<!-- Arrows -->
<ScArrow :x1="88" :y1="94" :x2="144" :y2="54" color="#5eead4" :width="2.2" dashed label="1. Lookup" :ly="-10" :labelSize="11" />
<ScArrow :x1="88" :y1="126" :x2="172" :y2="156" color="#f4c14a" :width="2.4" flow label="2. Request" :ly="16" :labelSize="11" />
<ScArrow :x1="318" :y1="144" :x2="400" :y2="54" color="#a5b4fc" :width="2" flow />
<ScArrow :x1="318" :y1="160" :x2="400" :y2="118" color="#a5b4fc" :width="2" flow />
<ScArrow :x1="318" :y1="176" :x2="400" :y2="186" color="#a5b4fc" :width="2" flow />
<ScArrow :x1="574" :y1="118" :x2="652" :y2="118" color="#d8b4fe" :width="2.3" both label="Discover" :ly="-10" :labelSize="11" />
</svg>

<div class="sc-grid-3 mt-2">
<div class="sc-card" style="padding: 0.65rem 0.95rem">
<div class="sc-card-title" style="font-size: 1rem; color: #5eead4">DNS + TTL</div>
<div class="sc-card-sub" style="font-size: 0.85rem">Maps <span class="sc-mono">api.example.com</span> to IPs; TTL controls how long clients cache results.</div>
</div>
<div class="sc-card" style="padding: 0.65rem 0.95rem">
<div class="sc-card-title" style="font-size: 1rem; color: #f4c14a">Load Balancers</div>
<div class="sc-card-sub" style="font-size: 0.85rem">Domain points to the LB, which spreads requests across healthy backend servers.</div>
</div>
<div class="sc-card" style="padding: 0.65rem 0.95rem">
<div class="sc-card-title" style="font-size: 1rem; color: #d8b4fe">Service Discovery</div>
<div class="sc-card-sub" style="font-size: 0.85rem">Keeps internal microservice registries updated as pods and instances come and go.</div>
</div>
</div>

<!--
<div dir="rtl">

پس اگه قرار نیست آدرس IP سرورها رو Hardcode کنیم، سرویس‌ها چطور همدیگه رو پیدا می‌کنن؟ اینجا سه لایه‌ی انتزاعی به کمک ما میان:

اول DNS که نام دامنه‌های خوانا مثل `api.example.com` رو به آدرس IP ترجمه می‌کنه. نتیجه‌ی این ترجمه با یک زمان انقضا یا TTL کش می‌شه تا هم سرعت بالا بره و هم وقتی IP عوض شد، کلاینت‌ها بعد از اتمام TTL آدرس جدید رو بگیرن.

دوم Load Balancer ها. معمولاً دامنه‌ی شما مستقیماً به تک‌تک سرورهای بک‌اند اشاره نمی‌کنه؛ بلکه به Load Balancer اشاره می‌کنه و Load Balancer خودش ترافیک رو بین سرورهای سالم یا Healthy Backend Servers پخش می‌کنه.

سوم Service Discovery برای ارتباطات داخلی بین میکروسرویس‌ها. ابزارهایی مثل Kubernetes Services، Consul و AWS Cloud Map به صورت لحظه‌ای لیست Instance های زنده و IP هاشون رو نگه می‌دارن تا میکروسرویس‌ها بدون نیاز به دونستن IP ثابت، همیشه همدیگه رو به شکل پویا پیدا کنن.

</div>
-->

---
layout: default
class: sc
section: IPv6
---

<div class="sc-kicker">Next-Generation Addressing</div>

# IPv6 &amp; Dual-Stack Architecture

<div class="sc-lead">128-bit hexadecimal addresses providing <b>~3.4 × 10<sup>38</sup></b> unique IPs — deployed alongside IPv4 via Dual-Stack.</div>

<div class="sc-grid-2 mt-1">
<!-- Left: IPv6 Compression -->
<div class="sc-card">
<div class="sc-card-title" style="font-size: 1.08rem; color: #a5b4fc">IPv6 Notation &amp; Compression</div>
<div class="sc-card-sub" style="font-size: 0.86rem; margin-bottom: 0.7rem">8 groups of 4 hexadecimal digits separated by colons.</div>

<div class="panel mb-2" style="padding: 0.55rem 0.85rem">
<div style="font-size: 0.75rem; font-weight: 700; color: #93a6bd; text-transform: uppercase">1. Full 128-bit Address</div>
<div class="sc-mono mt-0.5" style="font-size: 0.84rem; color: #eaf0f8">2001:0db8:0000:0000:0000:0000:0000:0001</div>
</div>

<div class="panel mb-2" style="padding: 0.55rem 0.85rem">
<div style="font-size: 0.75rem; font-weight: 700; color: #fde68a; text-transform: uppercase">2. Drop Leading Zeros</div>
<div class="sc-mono mt-0.5" style="font-size: 0.84rem; color: #fde68a">2001:db8:0:0:0:0:0:1</div>
</div>

<div class="panel panel-teal" style="padding: 0.55rem 0.85rem">
<div style="font-size: 0.75rem; font-weight: 700; color: #99f6e4; text-transform: uppercase">3. Compress Zero Run with ::</div>
<div class="sc-mono mt-0.5" style="font-size: 0.96rem; font-weight: 800; color: #5eead4">2001:db8::1</div>
</div>
</div>

<!-- Right: Dual-Stack DNS -->
<div class="sc-card flex flex-col justify-between">
<div>
<div class="sc-card-title" style="font-size: 1.08rem; color: #5eead4">Dual-Stack Resolution</div>
<div class="sc-card-sub" style="font-size: 0.86rem">Running IPv4 and IPv6 side-by-side during transition.</div>
</div>

<svg viewBox="0 0 400 164" class="sc-svg my-1">
<ScGlyph kind="user" :x="46" :y="82" :scale="0.72" label="Client" :labelSize="11.5" />

<rect x="128" y="14" width="124" height="136" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.6" />
<text x="190" y="38" text-anchor="middle" fill="#eaf0f8" style="font-size: 11.5px" font-weight="800">DNS Records</text>
<rect x="140" y="50" width="100" height="36" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="1.4" />
<text x="190" y="66" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="800" class="sc-mono">AAAA (IPv6)</text>
<text x="190" y="80" text-anchor="middle" fill="#d5e0ee" style="font-size: 9.5px" class="sc-mono">2001:db8::1</text>

<rect x="140" y="98" width="100" height="36" rx="8" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="1.4" />
<text x="190" y="114" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="800" class="sc-mono">A (IPv4)</text>
<text x="190" y="128" text-anchor="middle" fill="#d5e0ee" style="font-size: 9.5px" class="sc-mono">203.0.113.20</text>

<ScGlyph kind="app" :x="352" :y="82" :scale="0.72" label="Dual-Stack" sub="Server" :labelSize="11.5" />

<ScArrow :x1="78" :y1="82" :x2="124" :y2="82" color="#5eead4" :width="2.2" />
<ScArrow :x1="256" :y1="68" :x2="318" :y2="74" color="#5eead4" :width="2.4" flow label="Preferred" :ly="-10" :labelSize="10.5" />
<ScArrow :x1="256" :y1="116" :x2="318" :y2="92" color="#f4c14a" :width="1.8" dashed label="Fallback" :ly="14" :labelSize="10.5" />
</svg>

<div class="tiny muted">Publishing both <b>A</b> and <b>AAAA</b> records lets modern clients prefer IPv6 while maintaining full IPv4 compatibility.</div>
</div>
</div>

<!--
<div dir="rtl">

برای حل دائمی مشکل کمبود آدرس IPv4، نسخه‌ی IPv6 طراحی شد که به جای ۳۲ بیت، ۱۲۸ بیت طول داره. این یعنی حدود ۳.۴ ضربدر ۱۰ به توان ۳۸ آدرس یکتا — عددی انقدر بزرگ که عملاً نگرانی کمبود آدرس رو از بین می‌بره.

آدرس‌های IPv6 به صورت ۸ گروه هگزادسیمال که با دو نقطه از هم جدا می‌شن نوشته می‌شن. برای کوتاه‌تر شدنش دو قانون ساده داریم: اول اینکه صفرهای ابتدایی هر گروه رو حذف می‌کنیم، و دوم اینکه یک دنباله‌ی متوالی از گروه‌های صفر رو می‌تونیم با دو نقطه‌ی دوتایی `::` فشرده کنیم؛ مثلاً اون آدرس طولانی بالا خیلی تمیز می‌شه `2001:db8::1`.

اما چون کل اینترنت یک‌شبه به IPv6 مهاجرت نمی‌کنه، در عمل از معماری Dual-Stack استفاده می‌کنیم؛ یعنی سرورها هم‌زمان هم IPv4 و هم IPv6 دارن و توی DNS هم رکورد `A` برای IPv4 و هم رکورد `AAAA` برای IPv6 منتشر می‌شه. کلاینت‌های مدرن وقتی هر دو در دسترس باشه، معمولاً IPv6 رو ترجیح می‌دن و در غیر این صورت از IPv4 استفاده می‌کنن.

</div>
-->

---
layout: default
class: sc
section: Pitfalls
---

<div class="sc-kicker">Production Traps</div>

# Common System Design Pitfalls

<div class="sc-lead">Two classic mistakes: mistaking an IP for a user, and losing the real client IP behind proxies.</div>

<div class="sc-grid-2 mt-1">
<!-- Pitfall 1 -->
<div class="sc-card bad">
<div class="sc-card-title" style="font-size: 1.08rem; color: #fecaca">Pitfall 1: Treating IP as User Identity</div>
<div class="sc-card-sub" style="font-size: 0.85rem; color: #e2e8f0; margin-bottom: 0.5rem">One IP often represents many users — or changes constantly.</div>

<svg viewBox="0 0 400 116" class="sc-svg">
<ScGlyph kind="user" :x="40" :y="26" :scale="0.48" labelPos="none" />
<ScGlyph kind="user" :x="40" :y="58" :scale="0.48" labelPos="none" />
<ScGlyph kind="user" :x="40" :y="90" :scale="0.48" labelPos="none" />

<ScArrow :x1="62" :y1="26" :x2="132" :y2="54" color="#f87171" :width="1.8" />
<ScArrow :x1="62" :y1="58" :x2="132" :y2="58" color="#f87171" :width="1.8" />
<ScArrow :x1="62" :y1="90" :x2="132" :y2="62" color="#f87171" :width="1.8" />

<rect x="136" y="28" width="114" height="60" rx="12" fill="rgba(248,113,113,0.14)" stroke="#f87171" stroke-width="1.8" />
<text x="193" y="54" text-anchor="middle" fill="#fecaca" style="font-size: 11px" font-weight="800">NAT / VPN</text>
<text x="193" y="72" text-anchor="middle" fill="#eaf0f8" style="font-size: 10.5px" class="sc-mono">1 Shared IP</text>

<ScArrow :x1="254" :y1="58" :x2="314" :y2="58" color="#f87171" :width="2.2" flow />
<ScGlyph kind="app" :x="354" :y="58" :scale="0.7" label="Rate Limiter" :labelSize="10.5" />
</svg>

<ul class="list-tight mt-2" style="font-size: 0.84rem">
<li>NAT &amp; VPNs group many users under a single IP</li>
<li>Office IP allowlists break for remote workers</li>
<li>Container &amp; mobile IPs are ephemeral</li>
</ul>
</div>

<!-- Pitfall 2 -->
<div class="sc-card" style="border-color: rgba(244,193,74,0.45)">
<div class="sc-card-title" style="font-size: 1.08rem; color: #fde68a">Pitfall 2: Losing the Client IP</div>
<div class="sc-card-sub" style="font-size: 0.85rem; margin-bottom: 0.5rem">Proxies &amp; load balancers mask the original source IP.</div>

<svg viewBox="0 0 400 116" class="sc-svg">
<ScGlyph kind="user" :x="38" :y="52" :scale="0.62" label="Client" :labelSize="10.5" />
<ScArrow :x1="64" :y1="52" :x2="132" :y2="52" color="#7dd3fc" :width="2.2" flow />

<ScGlyph kind="lb" :x="166" :y="52" :scale="0.66" label="Proxy / LB" :labelSize="10.5" />
<ScArrow :x1="198" :y1="52" :x2="316" :y2="52" color="#f4c14a" :width="2.2" flow label="XFF / Proxy Proto" :ly="-10" :labelSize="10" />

<ScGlyph kind="app" :x="354" :y="52" :scale="0.66" label="Backend" :labelSize="10.5" />

<rect x="20" y="92" width="360" height="22" rx="6" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.2" />
<text x="200" y="107" text-anchor="middle" fill="#fde68a" style="font-size: 10px" font-weight="700" class="sc-mono">X-Forwarded-For: 198.51.100.14</text>
</svg>

<ul class="list-tight mt-2" style="font-size: 0.84rem">
<li>Backend sees the LB's internal IP instead of the user's</li>
<li>Preserve client IP via <code>X-Forwarded-For</code> or <code>Proxy Protocol</code></li>
<li><b>Security rule:</b> Trust these headers only from trusted proxies</li>
</ul>
</div>
</div>

<!--
<div dir="rtl">

توی طراحی سیستم‌های واقعی، دو تا اشتباه خیلی رایج حول محور IP Address اتفاق می‌افته که حتماً باید بشناسیدشون:

اشتباه اول: فرض کردن اینکه IP Address برابر با هویت کاربره. پشت یک NAT شرکتی یا یک VPN ممکنه صدها کاربر هم‌زمان با یک IP مشترک به سرویس شما وصل بشن؛ اگه بر اساس IP کاربری رو Rate-Limit یا بلاک کنید، کل اون شرکت رو از کار می‌ندازید! همچنین Allowlist کردن IP دفتر کار برای کارمندان دورکار سریعاً می‌شکنه، و IP کانتینرها هم دائماً در حال تغییره.

اشتباه دوم: گم کردن IP واقعی کلاینت پشت Proxy ها و Load Balancer ها. وقتی درخواست از Load Balancer رد می‌شه، سرور بک‌اند به عنوان Source IP، آدرس داخلی خود Load Balancer رو می‌بینه نه کاربر رو. برای حفظ IP واقعی کلاینت از هدر `X-Forwarded-For` یا استاندارد `Proxy Protocol` استفاده می‌کنیم. اما یک هشدار امنیتی حیاتی: این هدرها خیلی راحت قابل جعل هستن، پس سرور بک‌اند فقط و فقط باید زمانی بهشون اعتماد کنه که توسط زیرساخت و Proxy مورد اعتماد خودتون ست شده باشن.

</div>
-->

---
layout: default
class: sc
section: Reference
---

<div class="sc-kicker">Must-Know Addresses</div>

# Essential Special IP Addresses

<div class="sc-lead">Five reserved addresses every systems engineer encounters in configuration, debugging, and security.</div>

<table class="sc-table mt-2" style="font-size: 0.96rem">
<thead>
<tr>
<th style="width: 24%">Address</th>
<th style="width: 22%">Name / Role</th>
<th>Meaning &amp; Debugging / Security Trap</th>
</tr>
</thead>
<tbody>
<tr>
<td class="sc-mono" style="color: #5eead4">127.0.0.1 / ::1</td>
<td>Loopback</td>
<td>Traffic stays strictly on the local machine — unreachable from other hosts.</td>
</tr>
<tr>
<td class="sc-mono" style="color: #fde68a">0.0.0.0</td>
<td>Bind All Interfaces</td>
<td>Server listens on all IPv4 interfaces on the host (needed for containers/VMs).</td>
</tr>
<tr>
<td class="sc-mono" style="color: #a5b4fc">0.0.0.0/0</td>
<td>Any IPv4 Address</td>
<td>Default route fallback in routing tables, or "open to all" in firewall rules.</td>
</tr>
<tr>
<td class="sc-mono" style="color: #7dd3fc">169.254.0.0/16</td>
<td>Link-Local</td>
<td>Self-assigned local address — often an indicator that <b>DHCP failed</b>.</td>
</tr>
<tr>
<td class="sc-mono" style="color: #fb7185">169.254.169.254</td>
<td>Cloud Metadata</td>
<td>Cloud instance metadata endpoint — <b>must be protected against SSRF</b>.</td>
</tr>
</tbody>
</table>

<div class="sc-chips mt-4" style="justify-content: center">
<span class="sc-chip bad" style="font-size: 0.9rem">Watch out: Binding to 127.0.0.1 inside a container blocks external traffic; exposing 169.254.169.254 risks credential theft</span>
</div>

<!--
<div dir="rtl">

قبل از جمع‌بندی، پنج آدرس IP خاص هست که توی دیباگ کردن، تنظیمات سرور و امنیت کلود بارها باهاشون روبه‌رو می‌شید و باید دقیق معنیشون رو بدونید:

- `127.0.0.1` توی IPv4 و `::1` توی IPv6 همون آدرس Loopback هستن؛ ترافیک اصلاً از ماشین خارج نمی‌شه. یک خطای رایج اینه که سرویسی رو داخل Container روی `127.0.0.1` بالا میارید و بعد از بیرون بهش دسترسی ندارید.
- `0.0.0.0` به عنوان Bind Address یعنی سرور روی همه‌ی رابط‌های شبکه‌ی IPv4 گوش بده.
- `0.0.0.0/0` یعنی هر آدرس IPv4 ای؛ توی Routing Table می‌شه مسیر پیش‌فرض و توی Firewall یعنی باز بودن به روی کل اینترنت.
- `169.254.0.0/16` بازه‌ی Link-Local هست؛ اگه دیدید دستگاهی همچین آدرسی گرفته، معمولاً نشونه‌ی اینه که DHCP شکست خورده و نتونسته IP بده.
- و در نهایت `169.254.169.254` که Endpoint متادیتای ماشین‌های کلود یا Cloud Instance Metadata Endpoint هست. این آدرس اطلاعات حساسی برمی‌گردونه و حتماً باید در برابر حملات SSRF محافظت بشه.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Key Takeaways</div>

# Summary &amp; Best Practices

<div class="sc-lead">Architectural checklist for robust IP addressing and network design in distributed systems.</div>

<div class="sc-grid-2 mt-2">
<div class="sc-card" style="border-color: rgba(94,234,212,0.45)">
<div class="flex items-center gap-2.5">
<span class="sc-chip teal" style="font-size: 0.8rem; padding: 0.14rem 0.55rem">01</span>
<div class="sc-card-title" style="font-size: 1.08rem; color: #99f6e4">Location, Not Identity</div>
</div>
<div class="sc-card-sub" style="font-size: 0.9rem; margin-top: 0.5rem">
Treat IPs as transient network locations assigned to interfaces — never as permanent user or machine identities.
</div>
</div>

<div class="sc-card" style="border-color: rgba(244,193,74,0.45)">
<div class="flex items-center gap-2.5">
<span class="sc-chip gold" style="font-size: 0.8rem; padding: 0.14rem 0.55rem">02</span>
<div class="sc-card-title" style="font-size: 1.08rem; color: #fde68a">Plan CIDRs &amp; Subnets Carefully</div>
</div>
<div class="sc-card-sub" style="font-size: 0.9rem; margin-top: 0.5rem">
Separate public, app, and database tiers, avoid overlapping VPC ranges, and leave headroom for cloud reserves and Kubernetes scaling.
</div>
</div>

<div class="sc-card" style="border-color: rgba(251,113,133,0.45)">
<div class="flex items-center gap-2.5">
<span class="sc-chip bad" style="font-size: 0.8rem; padding: 0.14rem 0.55rem">03</span>
<div class="sc-card-title" style="font-size: 1.08rem; color: #fecdd3">Monitor NAT &amp; Proxy Boundaries</div>
</div>
<div class="sc-card-sub" style="font-size: 0.9rem; margin-top: 0.5rem">
Use NAT for private outbound traffic while watching port exhaustion and state limits. Trust <code>X-Forwarded-For</code> only from trusted proxies.
</div>
</div>

<div class="sc-card" style="border-color: rgba(165,180,252,0.45)">
<div class="flex items-center gap-2.5">
<span class="sc-chip" style="font-size: 0.8rem; padding: 0.14rem 0.55rem; border-color: rgba(165,180,252,0.5); color: #e0e7ff">04</span>
<div class="sc-card-title" style="font-size: 1.08rem; color: #c7d2fe">Decouple from Hardcoded IPs</div>
</div>
<div class="sc-card-sub" style="font-size: 0.9rem; margin-top: 0.5rem">
Rely on DNS (with TTL), Load Balancers, Service Discovery, and Dual-Stack (IPv4 + IPv6) so infrastructure can scale and heal freely.
</div>
</div>
</div>

<!--
<div dir="rtl">

بیایید کل نکات این جلسه رو در چهار اصل کلیدی برای طراحی سیستم‌های توزیع‌شده جمع‌بندی کنیم:

۱. همیشه به یاد داشته باشید که IP Address موقعیت شبکه‌ای یک رابط هست، نه هویت دائمی یک ماشین یا کاربر.
۲. در طراحی CIDR و Subnetting دقت کنید؛ لایه‌های عمومی، اپلیکیشن و دیتابیس رو از هم جدا کنید، از تداخل بازه‌های VPC جلوگیری کنید و برای رشد آینده و مقیاس‌پذیری Kubernetes فضای کافی بذارید.
۳. برای دسترسی خروجی سرورهای خصوصی از NAT استفاده کنید، اما محدودیت‌های عملیاتی مثل Port Exhaustion و State Table رو مانیتور کنید؛ و پشت Proxy ها فقط زمانی به `X-Forwarded-For` اعتماد کنید که از زیرساخت امن خودتون اومده باشه.
۴. اپلیکیشن‌ها رو از IP های Hardcode شده جدا کنید و به DNS، Load Balancer ها، Service Discovery و معماری Dual-Stack تکیه کنید.

ممنون که تا آخر این ویدیو همراه بودید. اگه این جلسه براتون مفید بود، لایک و سابسکرایب یادتون نره و توی جلسه‌ی بعدی می‌بینمتون!

</div>
-->
