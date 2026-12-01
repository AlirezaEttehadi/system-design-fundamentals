---
theme: default
title: Proxy vs Reverse Proxy
info: |
  Proxy vs Reverse Proxy — System Design Fundamentals, Session 15.
  A Persian-narrated educational video covering forward proxies vs reverse proxies:
  who the middle server represents, request flows, privacy limits, outbound control,
  proxy vs VPN, load balancing, TLS termination, caching, routing, common tools,
  Layer 4 vs Layer 7, conceptual NGINX structure, and production needs.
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
  ogTitle: Proxy vs Reverse Proxy
  ogDescription: Who does the middle server represent?
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 15</div>
<h1 style="font-size: 3.1rem; line-height: 1.05">Proxy vs Reverse Proxy</h1>
<div class="mt-3 text-xl muted leading-snug">Who does the middle server represent?</div>
<div class="mt-6 flex flex-col gap-3 text-base">
<div class="flex items-center gap-2.5">
<span class="sc-chip gold" style="font-size: 0.85rem; padding: 0.2rem 0.7rem">Forward proxy</span>
<span style="color: #eaf0f8; font-weight: 600">clients</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip teal" style="font-size: 0.85rem; padding: 0.2rem 0.7rem">Reverse proxy</span>
<span style="color: #eaf0f8; font-weight: 600">backends</span>
</div>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 490 330" class="sc-svg">
<!-- Forward proxy path -->
<g class="sc-in" style="--d:.1s">
<rect x="8" y="14" width="474" height="136" rx="16" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="26" y="42" fill="#fde68a" style="font-size: 12px" font-weight="800" letter-spacing="1.1">FORWARD PROXY · CLIENT SIDE</text>
<rect x="24" y="58" width="110" height="72" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="79" y="99" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Clients</text>
<ScArrow :x1="140" :y1="94" :x2="178" :y2="94" color="#f4c14a" :width="2.4" flow />
<rect x="184" y="54" width="128" height="80" rx="14" fill="rgba(244,193,74,0.18)" stroke="#f4c14a" stroke-width="2.2" />
<text x="248" y="88" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Forward</text>
<text x="248" y="108" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Proxy</text>
<ScArrow :x1="318" :y1="94" :x2="354" :y2="94" color="#93a6bd" :width="2.2" />
<rect x="360" y="58" width="106" height="72" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="1.8" />
<text x="413" y="99" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="800">Destination</text>
</g>

<!-- Reverse proxy path -->
<g class="sc-in" style="--d:.28s">
<rect x="8" y="176" width="474" height="136" rx="16" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="26" y="204" fill="#99f6e4" style="font-size: 12px" font-weight="800" letter-spacing="1.1">REVERSE PROXY · BACKEND SIDE</text>
<rect x="24" y="220" width="106" height="72" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="77" y="261" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Client</text>
<ScArrow :x1="136" :y1="256" :x2="174" :y2="256" color="#93a6bd" :width="2.2" />
<rect x="180" y="216" width="128" height="80" rx="14" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2.2" />
<text x="244" y="250" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Reverse</text>
<text x="244" y="270" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Proxy</text>
<ScArrow :x1="314" :y1="256" :x2="352" :y2="256" color="#5eead4" :width="2.4" flow />
<rect x="358" y="220" width="108" height="72" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="412" y="261" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">Backends</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام و خوش اومدید به جلسه‌ی پانزدهم از مجموعه‌ی ⁨System Design Fundamentals⁩. توی این ویدیو می‌خواهیم یک بار برای همیشه تفاوت ⁨Forward Proxy⁩ و ⁨Reverse Proxy⁩ را روشن کنیم.

اگر به دو مسیر روی تصویر نگاه کنید، هر دو یک الگوی مشترک دارند: یک سرور میانی وسط راه می‌نشیند و ترافیک را از یک طرف می‌گیرد و به طرف دیگر می‌فرستد. اما آن سؤالی که واقعاً این دو تا را از هم جدا می‌کند خیلی ساده است: این سرور میانی نماینده‌ی کیست؟ ⁨Forward Proxy⁩ از طرف کلاینت‌ها کار می‌کند و ⁨Reverse Proxy⁩ از طرف سرورهای ⁨Backend⁩.

توی این جلسه اول این مدل ذهنی را جا می‌اندازیم، بعد مسیر درخواست و کاربردها و محدودیت‌های ⁨Forward Proxy⁩ را می‌بینیم، سپس می‌رویم سراغ ⁨Reverse Proxy⁩، تفاوتش با ⁨Load Balancer⁩، ابزارهای رایج مثل ⁨NGINX⁩ و ⁨HAProxy⁩ و ⁨Envoy⁩، تفاوت ⁨Layer 4⁩ و ⁨Layer 7⁩، و در نهایت نگاهی مفهومی به ساختار ⁨NGINX⁩ و نیازهای محیط ⁨Production⁩. بیایید از همان تفاوت بنیادین شروع کنیم.

</div>
-->

---
layout: default
class: sc
section: Mental Model
---

<div class="sc-kicker">Core Distinction</div>

# The Difference Is Whose Side

<div class="sc-lead"><b>Both forward traffic</b> — the difference is whose interests the middle server represents.</div>

<svg viewBox="0 0 920 262" class="sc-svg mt-1">
<!-- Left card: Forward Proxy -->
<g class="sc-in" style="--d:.1s">
<rect x="16" y="12" width="430" height="238" rx="16" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-width="2" />
<text x="231" y="46" text-anchor="middle" fill="#fde68a" style="font-size: 19px" font-weight="800">Forward proxy → speaks for clients</text>

<!-- Boundary around clients + proxy -->
<rect x="38" y="70" width="246" height="106" rx="14" fill="rgba(244,193,74,0.09)" stroke="#f4c14a" stroke-width="1.5" stroke-dasharray="6 4" />
<text x="161" y="92" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700" letter-spacing="1">CLIENT SIDE</text>
<ScGlyph kind="user" :x="88" :y="132" :scale="0.72" label="Client" :labelSize="12" />
<ScArrow :x1="122" :y1="132" :x2="174" :y2="132" color="#f4c14a" :width="2.2" flow />
<rect x="180" y="106" width="88" height="52" rx="10" fill="rgba(244,193,74,0.22)" stroke="#f4c14a" stroke-width="2" />
<text x="224" y="137" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Proxy</text>

<ScArrow :x1="288" :y1="132" :x2="332" :y2="132" color="#93a6bd" :width="2.2" />
<rect x="338" y="104" width="90" height="56" rx="10" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="1.6" />
<text x="383" y="137" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="700">Destination</text>

<text x="231" y="218" text-anchor="middle" fill="#d5e0ee" style="font-size: 14px" font-weight="600">Acts on behalf of outbound clients</text>
</g>

<!-- Right card: Reverse Proxy -->
<g class="sc-in" style="--d:.26s">
<rect x="474" y="12" width="430" height="238" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="2" />
<text x="689" y="46" text-anchor="middle" fill="#99f6e4" style="font-size: 19px" font-weight="800">Reverse proxy → speaks for servers</text>

<ScGlyph kind="user" :x="526" :y="132" :scale="0.72" label="Client" :labelSize="12" />
<ScArrow :x1="560" :y1="132" :x2="604" :y2="132" color="#93a6bd" :width="2.2" />

<!-- Boundary around proxy + backends -->
<rect x="610" y="70" width="272" height="106" rx="14" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="1.5" stroke-dasharray="6 4" />
<text x="746" y="92" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700" letter-spacing="1">BACKEND SIDE</text>
<rect x="626" y="106" width="90" height="52" rx="10" fill="rgba(94,234,212,0.2)" stroke="#5eead4" stroke-width="2" />
<text x="671" y="137" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Proxy</text>
<ScArrow :x1="722" :y1="132" :x2="768" :y2="132" color="#5eead4" :width="2.2" flow />
<ScGlyph kind="app" :x="814" :y="132" :scale="0.72" label="Backends" :labelSize="12" />

<text x="689" y="218" text-anchor="middle" fill="#d5e0ee" style="font-size: 14px" font-weight="600">Acts on behalf of backend servers</text>
</g>
</svg>

<!--
<div dir="rtl">

قبل از این‌که وارد لیست قابلیت‌ها و ابزارها بشویم، بهتر است همین یک مدل ذهنی را کامل جا بیندازیم. هر دو نوع پروکسی کار ظاهریِ مشابهی انجام می‌دهند: هر دو ترافیک را فوروارد می‌کنند. به همین دلیل اگر فقط به این نگاه کنید که یک جعبه وسط نمودار نشسته، ممکن است با هم قاطی شوند.

چیز مهم‌تر از جای فیزیکی روی نقشه این است که این واسطه به نمایندگی از چه کسی صحبت می‌کند. در سمت چپ، ⁨Forward Proxy⁩ را داریم که داخل مرز کلاینت‌ها قرار می‌گیرد و به نمایندگی از کلاینت‌ها با دنیای بیرون حرف می‌زند. در سمت راست، ⁨Reverse Proxy⁩ داخل مرز سرورهای ⁨Backend⁩ است و به نمایندگی از آن‌ها پاسخ کلاینت‌های بیرونی را می‌دهد.

این زاویه‌ی دید خیلی کمک می‌کند؛ چون هر وقت بعداً در یک معماری با یک پروکسی روبه‌رو شدید، کافی است بپرسید «از منافع کدام طرف دفاع می‌کند؟» تا تکلیفش روشن شود. حالا بیایید اول ⁨Forward Proxy⁩ را دقیق‌تر ببینیم و مسیر کامل یک درخواست را دنبال کنیم.

</div>
-->

---
layout: default
class: sc
section: Forward Proxy
---

<div class="sc-kicker">Forward Proxy</div>

# Forward Proxy: Request Flow

<div class="sc-lead"><b>Client → Forward Proxy → Destination</b> · <b>Response → Proxy → Client</b></div>

<svg viewBox="0 0 920 264" class="sc-svg mt-1">
<!-- Multiple Clients -->
<g class="sc-in" style="--d:.08s">
<rect x="20" y="18" width="166" height="196" rx="16" fill="rgba(125,211,252,0.08)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="103" y="42" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700" letter-spacing="1">CLIENTS</text>
<ScGlyph kind="user" :x="103" :y="90" :scale="0.72" label="Client A" :labelSize="12" />
<ScGlyph kind="user" :x="103" :y="168" :scale="0.64" state="dim" label="Client B" :labelSize="11" />
</g>

<!-- Forward Proxy -->
<g class="sc-in" style="--d:.18s">
<rect x="356" y="44" width="208" height="144" rx="16" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2.2" />
<text x="460" y="106" text-anchor="middle" fill="#fde68a" style="font-size: 20px" font-weight="800">Forward Proxy</text>
<text x="460" y="136" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="600">Shared by clients</text>
<text x="460" y="160" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Forwards outbound traffic</text>
</g>

<!-- Destination -->
<g class="sc-in" style="--d:.28s">
<rect x="734" y="44" width="166" height="144" rx="16" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="2" />
<ScGlyph kind="app" :x="817" :y="98" :scale="0.78" labelPos="none" />
<text x="817" y="148" text-anchor="middle" fill="#e9d5ff" style="font-size: 16px" font-weight="800">Destination</text>
<text x="817" y="170" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Server</text>
</g>

<!-- Numbered 4-step arrows -->
<g class="sc-in" style="--d:.36s">
<ScArrow :x1="194" :y1="82" :x2="348" :y2="82" color="#7dd3fc" :width="2.6" flow label="1 · Request" :ly="-12" :labelSize="13" />
<ScArrow :x1="572" :y1="82" :x2="726" :y2="82" color="#f4c14a" :width="2.6" flow label="2 · Forwarded" :ly="-12" :labelSize="13" />
<ScArrow :x1="726" :y1="146" :x2="572" :y2="146" color="#d8b4fe" :width="2.6" label="3 · Response" :ly="22" :labelSize="13" />
<ScArrow :x1="348" :y1="146" :x2="194" :y2="146" color="#34d399" :width="2.6" label="4 · Returned" :ly="22" :labelSize="13" />
</g>

<!-- Bottom callout -->
<g class="sc-in" style="--d:.48s">
<rect x="20" y="224" width="880" height="36" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.5" />
<text x="460" y="247" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="700">Destination sees the proxy as the apparent source of the request</text>
</g>
</svg>

<!--
<div dir="rtl">

مسیر یک درخواست در ⁨Forward Proxy⁩ را مرحله‌به‌مرحله ببینیم. چند کلاینت مختلف می‌توانند همگی از یک ⁨Forward Proxy⁩ مشترک استفاده کنند.

در مرحله‌ی اول، کلاینت درخواستش را به‌جای ارسال مستقیم به سرور مقصد، به ⁨Forward Proxy⁩ می‌فرستد. در مرحله‌ی دوم، پروکسی آن درخواست را از طرف کلاینت به سمت سرور مقصد فوروارد می‌کند. در مرحله‌ی سوم، سرور مقصد پاسخ را برمی‌گرداند—اما به خود پروکسی، نه مستقیم به کلاینت. و در مرحله‌ی چهارم، پروکسی پاسخ را دوباره به دست کلاینت اصلی می‌رساند.

نکته‌ی کلیدی در نگاه سرور مقصد است: سرور مقصد کلاینت اصلی را مستقیم نمی‌بیند؛ بلکه خود پروکسی را به‌عنوان مبدأ ظاهری درخواست می‌بیند. همین ویژگی باعث می‌شود خیلی‌ها از پروکسی برای کم کردن افشای آدرس شبکه استفاده کنند، اما این موضوع محدودیت‌های مهمی دارد که در اسلاید بعدی بررسی می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Forward Proxy
---

<div class="sc-kicker">Forward Proxy · Caveat</div>

# Privacy Has Limits

<div class="sc-lead">Hiding an IP address is <b>not</b> the same as anonymity.</div>

<div class="sc-grid-2 mt-1">
<div class="sc-card sc-in" style="--d:.1s; border-color: rgba(52,211,153,0.45); padding: 1.1rem 1.25rem">
<div style="font-size: 0.85rem; font-weight: 700; letter-spacing: 0.14em; text-transform: uppercase; color: #34d399">What destination sees</div>
<div class="sc-card-title mt-2" style="color: #a7f3d0">Client address is not directly exposed</div>
<svg viewBox="0 0 380 120" class="sc-svg mt-3">
<rect x="8" y="24" width="102" height="68" rx="12" fill="rgba(125,211,252,0.08)" stroke="#7dd3fc" stroke-width="1.5" stroke-dasharray="5 4" />
<text x="59" y="54" text-anchor="middle" fill="#93a6bd" style="font-size: 12px" font-weight="700">Client IP</text>
<text x="59" y="74" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">not direct</text>
<ScArrow :x1="116" :y1="58" :x2="146" :y2="58" color="#f4c14a" :width="2" />
<rect x="150" y="24" width="96" height="68" rx="12" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="2" />
<text x="198" y="63" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Proxy IP</text>
<ScArrow :x1="252" :y1="58" :x2="280" :y2="58" color="#d8b4fe" :width="2.2" flow />
<rect x="284" y="24" width="88" height="68" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="1.8" />
<text x="328" y="63" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="700">Destination</text>
</svg>
</div>

<div class="sc-card sc-in" style="--d:.24s; border-color: rgba(251,113,133,0.45); padding: 1.1rem 1.25rem">
<div style="font-size: 0.85rem; font-weight: 700; letter-spacing: 0.14em; text-transform: uppercase; color: #fb7185">What may still identify a user</div>
<div class="mt-3 flex flex-col gap-3">
<div class="panel panel-rose" style="padding: 0.75rem 0.95rem">
<div style="font-size: 1.1rem; font-weight: 700; color: #fecdd3">Proxy operator may log activity</div>
<div style="font-size: 0.9rem; color: #93a6bd; margin-top: 0.2rem">The middle server sees your requests</div>
</div>
<div class="panel panel-rose" style="padding: 0.75rem 0.95rem">
<div style="font-size: 1.1rem; font-weight: 700; color: #fecdd3">Cookies • logins • browser fingerprints</div>
<div style="font-size: 0.9rem; color: #93a6bd; margin-top: 0.2rem">Destination can still recognize the user</div>
</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

یکی از کاربردهای شناخته‌شده‌ی ⁨Forward Proxy⁩ کاهش افشای مستقیم آدرس شبکه‌ی کلاینت است. همان‌طور که در سمت چپ می‌بینید، سرور مقصد آدرس پروکسی را می‌بیند، نه آدرس مستقیم کلاینت را.

اما اینجا یک نکته‌ی بسیار مهم وجود دارد که نباید اشتباه گرفته شود: پنهان شدن آدرس ⁨IP⁩ به معنی ناشناس بودن کامل نیست. اولاً خودِ گرداننده‌ی پروکسی همه‌ی درخواست‌هایی را که از آن عبور می‌کنند می‌بیند و می‌تواند فعالیت شما را ⁨Log⁩ کند. دوماً حتی اگر سرور مقصد ⁨IP⁩ مستقیم شما را نداند، هنوز راه‌های دیگری برای شناسایی کاربر دارد؛ مثل ⁨Cookie⁩ها، حساب‌هایی که در آن‌ها ⁨Login⁩ کرده‌اید، و اثر انگشت مرورگر یا ⁨Browser Fingerprint⁩.

پس ⁨Forward Proxy⁩ آدرس مستقیم کلاینت را پشت خودش قرار می‌دهد، ولی تضمینی برای ناشناس ماندن کامل نمی‌دهد. حالا بیایید کاربردهای سازمانی و کنترلی ⁨Forward Proxy⁩ را ببینیم.

</div>
-->

---
layout: default
class: sc
section: Forward Proxy
---

<div class="sc-kicker">Forward Proxy · Control</div>

# Outbound Control and Visibility

<div class="sc-lead">Organizations place a forward proxy at the exit of a client network.</div>

<svg viewBox="0 0 920 262" class="sc-svg mt-1">
<!-- Client network -->
<g class="sc-in" style="--d:.08s">
<rect x="20" y="34" width="184" height="196" rx="16" fill="rgba(125,211,252,0.08)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="112" y="60" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700" letter-spacing="1">CLIENT NETWORK</text>
<ScGlyph kind="user" :x="112" :y="108" :scale="0.68" labelPos="none" />
<ScGlyph kind="user" :x="112" :y="178" :scale="0.68" labelPos="none" />
</g>

<!-- Arrow into proxy -->
<g class="sc-in" style="--d:.18s">
<ScArrow :x1="212" :y1="132" :x2="278" :y2="132" color="#f4c14a" :width="2.8" flow label="Outbound" :ly="-12" :labelSize="13" />
</g>

<!-- Policy Checkpoint -->
<g class="sc-in" style="--d:.26s">
<rect x="286" y="20" width="320" height="224" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2.2" />
<text x="446" y="52" text-anchor="middle" fill="#fde68a" style="font-size: 17px" font-weight="800">Forward Proxy Checkpoint</text>

<rect x="308" y="72" width="276" height="44" rx="10" fill="rgba(16,27,43,0.9)" stroke="#f4c14a" stroke-width="1.3" />
<text x="446" y="99" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Block or restrict destinations</text>

<rect x="308" y="128" width="276" height="44" rx="10" fill="rgba(16,27,43,0.9)" stroke="#f4c14a" stroke-width="1.3" />
<text x="446" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Monitor outbound requests</text>

<rect x="308" y="184" width="276" height="44" rx="10" fill="rgba(16,27,43,0.9)" stroke="#f4c14a" stroke-width="1.3" />
<text x="446" y="211" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Enforce security policies</text>
</g>

<!-- External services -->
<g class="sc-in" style="--d:.38s">
<ScArrow :x1="614" :y1="92" :x2="692" :y2="78" color="#34d399" :width="2.4" flow label="Allowed" :ly="-10" :labelSize="12" />
<rect x="700" y="38" width="200" height="76" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="1.8" />
<text x="800" y="74" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">External Services</text>
<text x="800" y="96" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Logged &amp; permitted</text>

<ScArrow :x1="614" :y1="176" :x2="692" :y2="190" color="#fb7185" :width="2.2" dashed label="Blocked" :ly="18" :labelSize="12" />
<rect x="700" y="152" width="200" height="76" rx="14" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="1.6" stroke-dasharray="5 4" />
<text x="800" y="188" text-anchor="middle" fill="#fecdd3" style="font-size: 15px" font-weight="800">Restricted Site</text>
<text x="800" y="210" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Denied by policy</text>
</g>
</svg>

<!--
<div dir="rtl">

در شبکه‌های سازمانی، خیلی وقت‌ها دلیل اصلی گذاشتن ⁨Forward Proxy⁩ اصلاً پنهان کردن هویت نیست، بلکه کنترل و دید داشتن روی ترافیک خروجی است.

وقتی همه‌ی درخواست‌های خروجی کلاینت‌های داخل شبکه از یک نقطه‌ی مشخص عبور می‌کنند، آن نقطه تبدیل به یک ایستگاه بازرسی می‌شود. تیم شبکه و امنیت می‌تواند دسترسی به بعضی مقصدهای بیرونی را مسدود یا محدود کند، درخواست‌های خروجی را ⁨Monitor⁩ و ⁨Log⁩ کند تا ببیند چه ترافیکی از شبکه بیرون می‌رود، و سیاست‌های امنیتی سازمان را یکجا اعمال کند.

به‌جای این‌که این قوانین روی تک‌تک دستگاه‌ها جداگانه مدیریت شود، ⁨Forward Proxy⁩ یک نقطه‌ی متمرکز برای کنترل ترافیک خروجی فراهم می‌کند. در اسلاید بعدی دو کاربرد مهم دیگر ⁨Forward Proxy⁩ را می‌بینیم: کش کردن منابع مشترک و دسترسی از مسیر یک شبکه‌ی دیگر.

</div>
-->

---
layout: default
class: sc
section: Forward Proxy
---

<div class="sc-kicker">Forward Proxy · Efficiency &amp; Access</div>

# Caching and Another Network

<div class="sc-lead">Reuse shared resources when cacheable, or reach services through another network.</div>

<svg viewBox="0 0 920 264" class="sc-svg mt-1">
<!-- Top panel: Shared Cache -->
<g class="sc-in" style="--d:.1s">
<rect x="16" y="8" width="888" height="150" rx="16" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="36" y="34" fill="#fde68a" style="font-size: 12px" font-weight="800" letter-spacing="1.1">SHARED RESOURCE → POSSIBLE CACHE HIT</text>

<ScGlyph kind="user" :x="86" :y="72" :scale="0.56" label="Client 1" :labelSize="11" />
<ScGlyph kind="user" :x="86" :y="126" :scale="0.56" label="Client 2" :labelSize="11" />

<ScArrow :x1="122" :y1="72" :x2="248" :y2="92" color="#7dd3fc" :width="2.2" />
<ScArrow :x1="122" :y1="126" :x2="248" :y2="108" color="#34d399" :width="2.4" flow />

<rect x="256" y="52" width="236" height="90" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
<text x="374" y="86" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="800">Forward Proxy Cache</text>
<text x="374" y="114" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="700">Less bandwidth • lower latency</text>

<ScArrow :x1="500" :y1="97" :x2="652" :y2="97" color="#93a6bd" :width="2" dashed label="Fetch once if cacheable" :ly="-12" :labelSize="12" />

<rect x="660" y="60" width="218" height="74" rx="12" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="1.8" />
<text x="769" y="94" text-anchor="middle" fill="#e9d5ff" style="font-size: 15px" font-weight="800">Destination Server</text>
<text x="769" y="116" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Shared resource</text>
</g>

<!-- Bottom panel: Another network / location -->
<g class="sc-in" style="--d:.28s">
<rect x="16" y="172" width="888" height="84" rx="16" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="36" y="198" fill="#99f6e4" style="font-size: 12px" font-weight="800" letter-spacing="1.1">ACCESS VIA ANOTHER NETWORK OR LOCATION</text>

<rect x="36" y="208" width="120" height="36" rx="9" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="96" y="231" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">Client</text>
<ScArrow :x1="164" :y1="226" :x2="246" :y2="226" color="#f4c14a" :width="2.2" flow />
<rect x="254" y="208" width="256" height="36" rx="9" fill="rgba(244,193,74,0.16)" stroke="#f4c14a" stroke-width="1.8" />
<text x="382" y="231" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Proxy in Another Network</text>
<ScArrow :x1="518" :y1="226" :x2="652" :y2="226" color="#5eead4" :width="2.2" flow />
<rect x="660" y="208" width="218" height="36" rx="9" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="1.6" />
<text x="769" y="231" text-anchor="middle" fill="#e9d5ff" style="font-size: 13px" font-weight="700">Restricted Destination</text>
</g>
</svg>

<!--
<div dir="rtl">

دو کاربرد دیگر ⁨Forward Proxy⁩ هم خیلی رایج است. اولی کش کردن منابع مشترک است. تصور کنید چند کلاینت در یک شبکه همان فایل یا منبع مشترک را می‌خواهند. اگر آن پاسخ قابل کش شدن باشد، کلاینت اول آن را از طریق پروکسی می‌گیرد و پروکسی یک نسخه نگه می‌دارد. وقتی کلاینت دوم همان منبع را می‌خواهد، ممکن است مستقیم از کش پروکسی جواب بگیرد—یعنی یک ⁨Cache Hit⁩. این کار هم مصرف پهنای باند بیرون را کم می‌کند و هم تأخیر را پایین می‌آورد. البته هر پاسخی قابل کش شدن نیست، به همین خاطر می‌گوییم «امکان» ⁨Cache Hit⁩ وجود دارد.

کاربرد دوم در پایین اسلاید است: وقتی دسترسی مستقیم به یک سرویس محدود شده باشد، کلاینت می‌تواند درخواستش را از طریق پروکسی‌ای بفرستد که در یک شبکه یا موقعیت دیگر قرار دارد و به آن مقصد دسترسی دارد. اینجا خیلی‌ها بلافاصله یاد ⁨VPN⁩ می‌افتند؛ پس در اسلاید بعد تفاوت پروکسی و ⁨VPN⁩ را روشن می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Forward Proxy
---

<div class="sc-kicker">Clarification</div>

# A Proxy Is Not a VPN

<div class="sc-lead"><b>Both can hide a client IP</b> — but their typical scope is different.</div>

<div class="sc-grid-2 mt-2">
<div class="sc-card sc-in" style="--d:.1s; border-color: rgba(244,193,74,0.5); padding: 1.25rem 1.35rem">
<div class="sc-chip gold" style="font-size: 0.9rem">Proxy</div>
<div style="margin-top: 1.1rem; font-size: 1.45rem; font-weight: 800; color: #fde68a; line-height: 1.25">Specific protocols or applications</div>
<div class="sc-card-sub" style="margin-top: 0.8rem; font-size: 1.05rem; color: #d5e0ee">Usually forwards traffic for particular protocols or apps rather than the whole device network.</div>
</div>

<div class="sc-card sc-in" style="--d:.24s; border-color: rgba(94,234,212,0.5); padding: 1.25rem 1.35rem">
<div class="sc-chip teal" style="font-size: 0.9rem">VPN</div>
<div style="margin-top: 1.1rem; font-size: 1.45rem; font-weight: 800; color: #99f6e4; line-height: 1.25">Typically an encrypted tunnel for broader traffic</div>
<div class="sc-card-sub" style="margin-top: 0.8rem; font-size: 1.05rem; color: #d5e0ee">Typically wraps broader network traffic inside an encrypted tunnel.</div>
</div>
</div>

<div class="panel mt-4 sc-in sc-center" style="--d:.38s; padding: 0.85rem 1.2rem">
<span style="font-size: 1.12rem; font-weight: 700; color: #eaf0f8">Shared trait: both may hide a client’s IP address from the destination.</span>
</div>

<!--
<div dir="rtl">

خیلی وقت‌ها پروکسی و ⁨VPN⁩ به‌جای هم به کار می‌روند، چون هر دو می‌توانند آدرس ⁨IP⁩ کلاینت را از دید مقصد پنهان کنند. اما یکسان نیستند.

پروکسی معمولاً محدودتر است: ترافیک پروتکل‌ها یا اپلیکیشن‌های خاصی را فوروارد می‌کند. در مقابل، ⁨VPN⁩ معمولاً یک تونل رمزنگاری‌شده برای بخش گسترده‌تری از ترافیک شبکه فراهم می‌کند. دقت کنید که نمی‌گوییم پروکسی هیچ‌وقت رمزنگاری ندارد یا همه‌ی ⁨VPN⁩ها دقیقاً یک جور کار می‌کنند؛ تفاوت اصلی در همان نقش معمول است: پروکسی روی پروتکل‌ها یا برنامه‌های مشخص کار می‌کند، و ⁨VPN⁩ معمولاً تونل رمزنگاری‌شده‌ای برای ترافیک گسترده‌تر شبکه می‌سازد.

تا اینجا سمت کلاینت یعنی ⁨Forward Proxy⁩ را کامل بررسی کردیم. حالا می‌رویم به سمت دیگر معماری: ⁨Reverse Proxy⁩، جایی که پروکسی به نمایندگی از سرورهای ⁨Backend⁩ عمل می‌کند.

</div>
-->

---
layout: default
class: sc
section: Reverse Proxy
---

<div class="sc-kicker">Reverse Proxy</div>

# Reverse Proxy: Request Flow

<div class="sc-lead"><b>Client → Reverse Proxy → Selected Backend</b> · <b>One public entry point</b></div>

<svg viewBox="0 0 920 264" class="sc-svg mt-1">
<!-- Client -->
<g class="sc-in" style="--d:.08s">
<rect x="20" y="44" width="160" height="144" rx="16" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="2" />
<ScGlyph kind="user" :x="100" :y="98" :scale="0.78" labelPos="none" />
<text x="100" y="148" text-anchor="middle" fill="#bae6fd" style="font-size: 16px" font-weight="800">Client</text>
<text x="100" y="170" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Sees one entry point</text>
</g>

<!-- Reverse Proxy -->
<g class="sc-in" style="--d:.18s">
<rect x="350" y="44" width="214" height="144" rx="16" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2.2" />
<text x="457" y="102" text-anchor="middle" fill="#99f6e4" style="font-size: 20px" font-weight="800">Reverse Proxy</text>
<text x="457" y="132" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="600">One public entry point</text>
<text x="457" y="156" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Selects a backend server</text>
</g>

<!-- Private Backends -->
<g class="sc-in" style="--d:.28s">
<rect x="720" y="14" width="180" height="202" rx="16" fill="rgba(165,180,252,0.08)" stroke="#a5b4fc" stroke-width="1.8" stroke-dasharray="6 4" />
<text x="810" y="38" text-anchor="middle" fill="#c7d2fe" style="font-size: 11px" font-weight="700" letter-spacing="1">PRIVATE BACKENDS</text>

<rect x="742" y="50" width="136" height="44" rx="10" fill="rgba(165,180,252,0.2)" stroke="#a5b4fc" stroke-width="2" />
<text x="810" y="77" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="800">Backend 1 ✓</text>

<rect x="742" y="104" width="136" height="44" rx="10" fill="rgba(165,180,252,0.08)" stroke="#a5b4fc" stroke-width="1.4" />
<text x="810" y="131" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" font-weight="700">Backend 2</text>

<rect x="742" y="158" width="136" height="44" rx="10" fill="rgba(165,180,252,0.08)" stroke="#a5b4fc" stroke-width="1.4" />
<text x="810" y="185" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" font-weight="700">Backend 3</text>
</g>

<!-- 4-step arrows -->
<g class="sc-in" style="--d:.36s">
<ScArrow :x1="188" :y1="82" :x2="342" :y2="82" color="#7dd3fc" :width="2.6" flow label="1 · Request" :ly="-12" :labelSize="13" />
<ScArrow :x1="572" :y1="72" :x2="734" :y2="72" color="#5eead4" :width="2.6" flow label="2 · To selected" :ly="-12" :labelSize="13" />
<ScArrow :x1="734" :y1="108" :x2="572" :y2="108" color="#a5b4fc" :width="2.4" label="3 · Response" :ly="20" :labelSize="13" />
<ScArrow :x1="342" :y1="146" :x2="188" :y2="146" color="#34d399" :width="2.6" label="4 · Returned" :ly="22" :labelSize="13" />
</g>

<!-- Bottom note -->
<g class="sc-in" style="--d:.48s">
<rect x="20" y="226" width="880" height="34" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.5" />
<text x="460" y="248" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="700">Clients do not need to know which backend handled the request</text>
</g>
</svg>

<!--
<div dir="rtl">

حالا مسیر درخواست را در ⁨Reverse Proxy⁩ دنبال کنیم. اینجا کلاینت فقط یک نقطه‌ی ورودی عمومی می‌بیند—همان ⁨Reverse Proxy⁩.

در مرحله‌ی اول، کلاینت درخواستش را به این نقطه‌ی ورودی می‌فرستد. در مرحله‌ی دوم، ⁨Reverse Proxy⁩ تصمیم می‌گیرد این درخواست را به کدام سرور ⁨Backend⁩ بفرستد، مثلاً ⁨Backend 1⁩. در مرحله‌ی سوم، همان سرور ⁨Backend⁩ پاسخ را آماده می‌کند و به ⁨Reverse Proxy⁩ برمی‌گرداند. و در مرحله‌ی چهارم، ⁨Reverse Proxy⁩ پاسخ را به کلاینت تحویل می‌دهد.

زیبایی این الگو اینجاست که کلاینت اصلاً نیازی ندارد بداند پشت پرده چند سرور ⁨Backend⁩ هست، آدرس خصوصی‌شان چیست، یا دقیقاً کدام‌یک درخواستش را پردازش کرده است. همین جداسازی بین نقطه‌ی ورودی عمومی و سرورهای داخلی درِ مجموعه‌ای از قابلیت‌های مهم را باز می‌کند که از اسلاید بعدی یکی‌یکی می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Reverse Proxy
---

<div class="sc-kicker">Reverse Proxy · Traffic Management</div>

# Distribute Incoming Traffic

<div class="sc-lead"><b>One entry point</b> · <b>Multiple backends</b> · <b>Avoid overloading a single server</b></div>

<svg viewBox="0 0 920 256" class="sc-svg mt-1">
<!-- Incoming clients -->
<g class="sc-in" style="--d:.08s">
<ScGlyph kind="user" :x="84" :y="64" :scale="0.65" labelPos="none" />
<ScGlyph kind="user" :x="84" :y="130" :scale="0.65" labelPos="none" />
<ScGlyph kind="user" :x="84" :y="196" :scale="0.65" labelPos="none" />
<text x="84" y="244" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">Incoming requests</text>
</g>

<!-- Arrows to RP -->
<g class="sc-in" style="--d:.18s">
<ScArrow :x1="120" :y1="64" :x2="288" :y2="112" color="#7dd3fc" :width="2.2" flow />
<ScArrow :x1="120" :y1="130" :x2="288" :y2="130" color="#7dd3fc" :width="2.2" flow />
<ScArrow :x1="120" :y1="196" :x2="288" :y2="148" color="#7dd3fc" :width="2.2" flow />
</g>

<!-- Reverse Proxy -->
<g class="sc-in" style="--d:.24s">
<rect x="296" y="70" width="224" height="120" rx="16" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2.2" />
<ScGlyph kind="lb" :x="408" :y="112" :scale="0.64" labelPos="none" />
<text x="408" y="156" text-anchor="middle" fill="#99f6e4" style="font-size: 17px" font-weight="800">Reverse Proxy</text>
<text x="408" y="177" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">One entry point</text>
</g>

<!-- Distributed arrows -->
<g class="sc-in" style="--d:.34s">
<ScArrow :x1="528" :y1="106" :x2="684" :y2="56" color="#5eead4" :width="2.4" flow />
<ScArrow :x1="528" :y1="130" :x2="684" :y2="130" color="#5eead4" :width="2.4" flow />
<ScArrow :x1="528" :y1="154" :x2="684" :y2="204" color="#5eead4" :width="2.4" flow />
</g>

<!-- Backends -->
<g class="sc-in" style="--d:.42s">
<rect x="692" y="24" width="206" height="60" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="795" y="60" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Backend A</text>

<rect x="692" y="100" width="206" height="60" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="795" y="136" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Backend B</text>

<rect x="692" y="176" width="206" height="60" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="795" y="212" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Backend C</text>
</g>
</svg>

<!--
<div dir="rtl">

یکی از مهم‌ترین دلایل استفاده از ⁨Reverse Proxy⁩ مدیریت و توزیع ترافیک ورودی است. وقتی تعداد درخواست‌ها زیاد می‌شود، فرستادن همه‌ی آن‌ها به یک سرور واحد باعث فشار بیش‌ازحد و کندی یا از کار افتادن همان سرور می‌شود.

با گذاشتن یک ⁨Reverse Proxy⁩ به‌عنوان نقطه‌ی ورودی واحد، می‌توانیم چند سرور ⁨Backend⁩ پشت آن داشته باشیم و درخواست‌های ورودی را بین آن‌ها پخش کنیم. به این ترتیب از زیر بار رفتن یک سرور جلوگیری می‌کنیم، بی‌آن‌که کلاینت‌ها مجبور باشند آدرس تک‌تک سرورها را بشناسند.

البته توزیع ترافیک به خودیِ خود به معنی مقیاس‌پذیری بی‌نهایت نیست—عوامل دیگری در سیستم هم نقش دارند—ولی یکی از پایه‌ای‌ترین کارهایی است که ⁨Reverse Proxy⁩ در معماری‌های وب انجام می‌دهد. کاربرد مهم بعدی، مدیریت ⁨HTTPS⁩ و ⁨TLS Termination⁩ است.

</div>
-->

---
layout: default
class: sc
section: Reverse Proxy
---

<div class="sc-kicker">Reverse Proxy · Encryption</div>

# TLS Termination

<div class="sc-lead"><b>HTTPS handled at the reverse proxy</b> — centralized certificate and encryption handling.</div>

<svg viewBox="0 0 920 256" class="sc-svg mt-1">
<!-- Public clients -->
<g class="sc-in" style="--d:.08s">
<rect x="20" y="48" width="180" height="136" rx="16" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="2" />
<ScGlyph kind="user" :x="110" :y="98" :scale="0.72" labelPos="none" />
<text x="110" y="146" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">Public Clients</text>
<text x="110" y="168" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Connect over HTTPS</text>
</g>

<!-- HTTPS arrow -->
<g class="sc-in" style="--d:.18s">
<ScArrow :x1="208" :y1="116" :x2="328" :y2="116" color="#34d399" :width="2.8" flow label="HTTPS (TLS)" :ly="-14" :labelSize="14" />
</g>

<!-- TLS-handling Reverse Proxy -->
<g class="sc-in" style="--d:.26s">
<rect x="336" y="24" width="268" height="184" rx="16" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2.2" />
<text x="470" y="60" text-anchor="middle" fill="#99f6e4" style="font-size: 18px" font-weight="800">Reverse Proxy</text>
<rect x="364" y="80" width="212" height="50" rx="10" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="1.6" />
<text x="470" y="110" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">TLS Termination</text>
<text x="470" y="156" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="600">Certificates managed here</text>
<text x="470" y="180" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Centralized encryption handling</text>
</g>

<!-- Forward to backends (intentionally neutral about backend transport) -->
<g class="sc-in" style="--d:.38s">
<ScArrow :x1="612" :y1="96" :x2="716" :y2="78" color="#a5b4fc" :width="2.4" flow />
<ScArrow :x1="612" :y1="136" :x2="716" :y2="154" color="#a5b4fc" :width="2.4" flow />
</g>

<!-- Backends -->
<g class="sc-in" style="--d:.44s">
<rect x="724" y="40" width="176" height="68" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="812" y="80" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Backend 1</text>

<rect x="724" y="124" width="176" height="68" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="812" y="164" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Backend 2</text>
</g>

<!-- Footer strip -->
<g class="sc-in" style="--d:.52s">
<rect x="20" y="220" width="880" height="32" rx="9" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="460" y="241" text-anchor="middle" fill="#d5e0ee" style="font-size: 14px" font-weight="600">One place to manage public HTTPS certificates instead of every backend</text>
</g>
</svg>

<!--
<div dir="rtl">

کاربرد مهم دیگر ⁨Reverse Proxy⁩، انجام ⁨TLS Termination⁩ است. در وب امروزی کلاینت‌های عمومی با ⁨HTTPS⁩ به سرویس ما وصل می‌شوند. اگر پشت صحنه چندین سرور ⁨Backend⁩ داشته باشیم، نصب، تمدید و مدیریت گواهی‌ها و رمزنگاری روی تک‌تک آن‌ها کار عملیاتی سخت و مستعد خطاست.

با ⁨TLS Termination⁩ روی ⁨Reverse Proxy⁩، مدیریت ⁨HTTPS⁩، گواهی‌ها و کار رمزنگاری در یک نقطه‌ی مرکزی انجام می‌شود. کلاینت‌های بیرونی ارتباط ⁨HTTPS⁩ خود را با ⁨Reverse Proxy⁩ برقرار می‌کنند و بعد پروکسی درخواست را به سرورهای ⁨Backend⁩ می‌رساند.

متمرکز کردن این مسئولیت باعث می‌شود تمدید گواهی‌ها و نگهداری تنظیمات امنیتی خیلی ساده‌تر و یکپارچه‌تر شود. حالا بیایید سراغ کش کردن در ⁨Reverse Proxy⁩ و یک هشدار بسیار جدی درباره‌ی آن برویم.

</div>
-->

---
layout: default
class: sc
section: Reverse Proxy
---

<div class="sc-kicker">Reverse Proxy · Caching</div>

# Cache Carefully

<div class="sc-lead"><b>Frequent identical responses → possible cache hit</b> · <b>Never serve one user’s data to another</b></div>

<svg viewBox="0 0 920 264" class="sc-svg mt-1">
<!-- Top: Safe shared response -->
<g class="sc-in" style="--d:.1s">
<rect x="16" y="8" width="888" height="118" rx="16" fill="rgba(52,211,153,0.08)" stroke="#34d399" stroke-width="1.8" />
<text x="38" y="34" fill="#a7f3d0" style="font-size: 12px" font-weight="800" letter-spacing="1.1">SAFE · SHARED IDENTICAL RESPONSE</text>

<rect x="38" y="48" width="160" height="60" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="118" y="83" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="700">Many Clients</text>

<ScArrow :x1="206" :y1="78" :x2="316" :y2="78" color="#34d399" :width="2.4" flow label="Same resource" :ly="-10" :labelSize="12" />

<rect x="324" y="46" width="256" height="64" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2" />
<text x="452" y="74" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">Reverse Proxy Cache</text>
<text x="452" y="96" text-anchor="middle" fill="#a7f3d0" style="font-size: 12px" font-weight="700">Possible cache hit</text>

<ScArrow :x1="588" :y1="78" :x2="700" :y2="78" color="#93a6bd" :width="2" dashed label="Less load" :ly="-10" :labelSize="12" />

<rect x="708" y="48" width="174" height="60" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="795" y="83" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="700">Backend</text>
</g>

<!-- Bottom: Rejected personalized response -->
<g class="sc-in" style="--d:.28s">
<rect x="16" y="140" width="888" height="118" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" stroke-width="1.8" />
<text x="38" y="166" fill="#fecdd3" style="font-size: 12px" font-weight="800" letter-spacing="1.1">NEVER DO THIS · PERSONALIZED RESPONSE</text>

<rect x="38" y="180" width="160" height="60" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="118" y="215" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="700">User A Data</text>

<ScArrow :x1="206" :y1="210" :x2="316" :y2="210" color="#fb7185" :width="2.4" dashed />

<rect x="324" y="178" width="256" height="64" rx="12" fill="rgba(251,113,133,0.16)" stroke="#fb7185" stroke-width="2" />
<text x="452" y="206" text-anchor="middle" fill="#fecdd3" style="font-size: 15px" font-weight="800">Shared Proxy Cache ✕</text>
<text x="452" y="228" text-anchor="middle" fill="#fecdd3" style="font-size: 12px" font-weight="700">Must NOT serve to User B</text>

<ScArrow :x1="588" :y1="210" :x2="700" :y2="210" color="#fb7185" :width="2.4" dashed label="Rejected" :ly="-10" :labelSize="12" />

<rect x="708" y="180" width="174" height="60" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.6" stroke-dasharray="5 4" />
<text x="795" y="215" text-anchor="middle" fill="#fecdd3" style="font-size: 14px" font-weight="700">User B</text>
</g>
</svg>

<!--
<div dir="rtl">

⁨Reverse Proxy⁩ هم مثل ⁨Forward Proxy⁩ می‌تواند کش انجام دهد، اما اینجا برای پاسخ‌هایی که از سمت ⁨Backend⁩ می‌آیند. وقتی خیلی از کاربران دقیقاً همان پاسخ یکسان را پشت سر هم درخواست می‌کنند، ⁨Reverse Proxy⁩ می‌تواند آن را کش کند و بدون درگیر کردن مداوم سرورهای ⁨Backend⁩ تحویل بدهد.

اما این قابلیت یک خط قرمز مطلق دارد که در نیمه‌ی پایین اسلاید می‌بینید: پاسخ‌های شخصی‌سازی‌شده که کش شده‌اند، هرگز و تحت هیچ شرایطی نباید به کاربر دیگری تحویل داده شوند. اگر اطلاعات حساب یا صفحه‌ی شخصی کاربر ⁨A⁩ اشتباهی در کش مشترک قرار بگیرد و به کاربر ⁨B⁩ برگردد، یک حادثه‌ی جدی حریم خصوصی و امنیتی رخ داده است.

پس کش در ⁨Reverse Proxy⁩ عالی است، به شرطی که با دقت و فقط برای محتوای مناسب انجام شود. در اسلاید بعد می‌بینیم ⁨Reverse Proxy⁩ چطور به‌عنوان مرز حفاظتی جلوی سرورهای ⁨Backend⁩ عمل می‌کند.

</div>
-->

---
layout: default
class: sc
section: Reverse Proxy
---

<div class="sc-kicker">Reverse Proxy · Boundary</div>

# Protect the Backend Boundary

<div class="sc-lead">Capabilities a reverse proxy can provide in front of private backends.</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
<!-- Public internet -->
<g class="sc-in" style="--d:.08s">
<rect x="20" y="48" width="160" height="164" rx="16" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.8" />
<ScGlyph kind="user" :x="100" :y="108" :scale="0.72" labelPos="none" />
<text x="100" y="158" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">Public Traffic</text>
<text x="100" y="180" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">External clients</text>
</g>

<g class="sc-in" style="--d:.16s">
<ScArrow :x1="188" :y1="130" :x2="246" :y2="130" color="#7dd3fc" :width="2.6" flow />
</g>

<!-- Reverse Proxy Policy Boundary -->
<g class="sc-in" style="--d:.24s">
<rect x="254" y="14" width="340" height="232" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2.2" />
<text x="424" y="46" text-anchor="middle" fill="#99f6e4" style="font-size: 17px" font-weight="800">Reverse Proxy Boundary</text>

<rect x="278" y="64" width="292" height="48" rx="10" fill="rgba(16,27,43,0.92)" stroke="#5eead4" stroke-width="1.3" />
<text x="424" y="93" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-weight="700">Rate limits</text>

<rect x="278" y="124" width="292" height="48" rx="10" fill="rgba(16,27,43,0.92)" stroke="#5eead4" stroke-width="1.3" />
<text x="424" y="153" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-weight="700">Request filtering</text>

<rect x="278" y="184" width="292" height="48" rx="10" fill="rgba(16,27,43,0.92)" stroke="#5eead4" stroke-width="1.3" />
<text x="424" y="213" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-weight="700">Authentication rules</text>
</g>

<g class="sc-in" style="--d:.34s">
<ScArrow :x1="602" :y1="130" :x2="662" :y2="130" color="#5eead4" :width="2.6" flow />
</g>

<!-- Private Backends -->
<g class="sc-in" style="--d:.42s">
<rect x="670" y="24" width="230" height="212" rx="16" fill="rgba(165,180,252,0.09)" stroke="#a5b4fc" stroke-width="1.8" stroke-dasharray="6 4" />
<text x="785" y="52" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="800" letter-spacing="1">PRIVATE NETWORK</text>
<ScGlyph kind="app" :x="785" :y="106" :scale="0.72" labelPos="none" />
<text x="785" y="160" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-weight="800">Backends</text>
<text x="785" y="186" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px" font-weight="700">Not directly public</text>
<text x="785" y="210" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Reachable via proxy</text>
</g>
</svg>

<!--
<div dir="rtl">

یکی دیگر از نقش‌های کلیدی ⁨Reverse Proxy⁩ ایجاد یک مرز مشخص جلوی سرورهای ⁨Backend⁩ است. وقتی همه‌ی ترافیک عمومی اول به ⁨Reverse Proxy⁩ می‌رسد، دیگر نیازی نیست خودِ سرورهای ⁨Backend⁩ مستقیماً در معرض اینترنت عمومی باشند.

روی همین مرز، ⁨Reverse Proxy⁩ می‌تواند قابلیت‌هایی مثل ⁨Rate Limiting⁩، فیلتر کردن درخواست‌ها، و اعمال قوانین احراز هویت یا ⁨Authentication⁩ را انجام دهد تا قبل از رسیدن ترافیک به سرویس‌های داخلی، یک لایه‌ی کنترلی وجود داشته باشد.

البته مهم است دقیق حرف بزنیم: این‌ها قابلیت‌هایی هستند که یک ⁨Reverse Proxy⁩ «می‌تواند» فراهم کند، نه این‌که صرفِ گذاشتن یک ⁨Reverse Proxy⁩ به‌تنهایی امنیت کامل را تضمین کند. این قوانین باید درست طراحی و پیکربندی شوند. حالا بیایید ببینیم ⁨Reverse Proxy⁩ چطور درخواست‌ها را به سرویس‌های مختلف هدایت می‌کند.

</div>
-->

---
layout: default
class: sc
section: Reverse Proxy
---

<div class="sc-kicker">Reverse Proxy · Routing</div>

# Route Requests to Services

<div class="sc-lead"><b>Routing by request</b> — one public entry point branching to different services.</div>

<svg viewBox="0 0 920 256" class="sc-svg mt-1">
<!-- Client -->
<g class="sc-in" style="--d:.08s">
<rect x="20" y="64" width="150" height="128" rx="16" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="2" />
<ScGlyph kind="user" :x="95" :y="112" :scale="0.7" labelPos="none" />
<text x="95" y="162" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">Clients</text>
</g>

<!-- Requests into RP -->
<g class="sc-in" style="--d:.18s">
<ScArrow :x1="178" :y1="104" :x2="294" :y2="104" color="#7dd3fc" :width="2.4" flow label="/users" :ly="-10" :labelSize="14" />
<ScArrow :x1="178" :y1="152" :x2="294" :y2="152" color="#f4c14a" :width="2.4" flow label="/payments" :ly="20" :labelSize="14" />
</g>

<!-- Reverse Proxy -->
<g class="sc-in" style="--d:.26s">
<rect x="302" y="54" width="218" height="148" rx="16" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2.2" />
<text x="411" y="106" text-anchor="middle" fill="#99f6e4" style="font-size: 19px" font-weight="800">Reverse Proxy</text>
<text x="411" y="136" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="600">One public entry point</text>
<text x="411" y="162" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Routes by request path</text>
</g>

<!-- Branching arrows -->
<g class="sc-in" style="--d:.36s">
<ScArrow :x1="528" :y1="102" :x2="660" :y2="76" color="#7dd3fc" :width="2.6" flow label="/users" :ly="-12" :labelSize="14" />
<ScArrow :x1="528" :y1="154" :x2="660" :y2="180" color="#f4c14a" :width="2.6" flow label="/payments" :ly="20" :labelSize="14" />
</g>

<!-- Services -->
<g class="sc-in" style="--d:.44s">
<rect x="668" y="34" width="232" height="84" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
<text x="784" y="72" text-anchor="middle" fill="#c7d2fe" style="font-size: 17px" font-weight="800">User Service</text>
<text x="784" y="98" text-anchor="middle" fill="#7dd3fc" style="font-size: 13px" font-weight="700" class="sc-mono">/users →</text>

<rect x="668" y="138" width="232" height="84" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2" />
<text x="784" y="176" text-anchor="middle" fill="#c7d2fe" style="font-size: 17px" font-weight="800">Payment Service</text>
<text x="784" y="202" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700" class="sc-mono">/payments →</text>
</g>
</svg>

<!--
<div dir="rtl">

وقتی سیستم ما از چند سرویس جداگانه تشکیل شده باشد، ⁨Reverse Proxy⁩ می‌تواند نقش مسیریاب ورودی را هم بازی کند. یعنی کلاینت همچنان با همان یک نقطه‌ی ورودی عمومی صحبت می‌کند، اما ⁨Reverse Proxy⁩ با نگاه به خودِ درخواست تصمیم می‌گیرد آن را به کدام سرویس بفرستد.

مثلاً همان‌طور که روی نمودار می‌بینید، درخواست‌هایی که مسیرشان با `/users` شروع می‌شود به ⁨User Service⁩ هدایت می‌شوند، و درخواست‌هایی که به `/payments` می‌آیند به سمت ⁨Payment Service⁩ می‌روند.

این یعنی لازم نیست ساختار داخلی سرویس‌های ما را به کلاینت نشان بدهیم یا برای هر سرویس یک آدرس عمومی جداگانه دست کلاینت بدهیم. حالا که این همه قابلیت برای ⁨Reverse Proxy⁩ دیدیم، سؤال خیلی رایج پیش می‌آید: پس تفاوت ⁨Reverse Proxy⁩ با ⁨Load Balancer⁩ دقیقاً چیست؟ اسلاید بعدی جواب همین سؤال است.

</div>
-->

---
layout: default
class: sc
section: Comparisons
---

<div class="sc-kicker">Overlap &amp; Scope</div>

# Reverse Proxy vs Load Balancer

<div class="sc-lead">Not mutually exclusive — <b>load balancing can be one capability</b> of a reverse proxy.</div>

<svg viewBox="0 0 920 264" class="sc-svg mt-1">
<!-- Outer container: Reverse Proxy -->
<g class="sc-in" style="--d:.1s">
<rect x="20" y="12" width="880" height="240" rx="18" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="2.2" />
<text x="48" y="48" fill="#99f6e4" style="font-size: 20px" font-weight="800">Reverse Proxy</text>
<text x="218" y="48" fill="#93a6bd" style="font-size: 14px" font-weight="600">Broader set of responsibilities on behalf of backends</text>
</g>

<!-- Inner highlighted box: Load Balancer -->
<g class="sc-in" style="--d:.24s">
<rect x="48" y="70" width="320" height="156" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
<text x="208" y="108" text-anchor="middle" fill="#fde68a" style="font-size: 18px" font-weight="800">Load Balancer</text>
<text x="208" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-weight="700">Distribute incoming traffic</text>
<text x="208" y="168" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">across backend servers</text>
<text x="208" y="202" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">Primary focus</text>
</g>

<!-- Other reverse proxy capabilities -->
<g class="sc-in" style="--d:.38s">
<text x="404" y="92" fill="#99f6e4" style="font-size: 13px" font-weight="800" letter-spacing="1">OTHER CAPABILITIES A REVERSE PROXY MAY PROVIDE</text>

<rect x="404" y="106" width="224" height="52" rx="11" fill="rgba(16,27,43,0.92)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="516" y="137" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">TLS termination</text>

<rect x="646" y="106" width="224" height="52" rx="11" fill="rgba(16,27,43,0.92)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="758" y="137" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Caching</text>

<rect x="404" y="174" width="224" height="52" rx="11" fill="rgba(16,27,43,0.92)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="516" y="205" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Routing to services</text>

<rect x="646" y="174" width="224" height="52" rx="11" fill="rgba(16,27,43,0.92)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="758" y="205" text-anchor="middle" fill="#eaf0f8" style="font-size: 14px" font-weight="700">Filtering · Auth · Rate limits</text>
</g>
</svg>

<!--
<div dir="rtl">

این یکی از پرتکرارترین سؤال‌ها در طراحی سیستم است: ⁨Reverse Proxy⁩ چه فرقی با ⁨Load Balancer⁩ دارد؟ نکته‌ی مهم این است که این دو دسته کاملاً جدا و مانعةالجمع نیستند.

یک ⁨Load Balancer⁩ تمرکز اصلی‌اش یک کار مشخص است: توزیع ترافیک ورودی بین چند سرور ⁨Backend⁩. اما ⁨Reverse Proxy⁩ یک مفهوم گسترده‌تر است؛ در کنار توزیع ترافیک، می‌تواند مسئولیت‌های دیگری مثل ⁨TLS Termination⁩، کش کردن، مسیریابی به سرویس‌ها، فیلتر کردن درخواست‌ها، احراز هویت و ⁨Rate Limiting⁩ را هم بر عهده بگیرد.

به همین دلیل در تصویر، ⁨Load Balancer⁩ را داخل مجموعه‌ی بزرگ‌تر قابلیت‌های ⁨Reverse Proxy⁩ نشان داده‌ایم. یعنی توزیع بار می‌تواند یکی از قابلیت‌های ⁨Reverse Proxy⁩ باشد. حالا بیایید ببینیم در دنیای واقعی چه ابزارهایی این نقش‌ها را اجرا می‌کنند.

</div>
-->

---
layout: default
class: sc
section: Implementations
---

<div class="sc-kicker">In Practice</div>

# Common Implementations

<div class="sc-lead">Different tools emphasize different strengths in the reverse-proxy space.</div>

<div class="flex flex-col gap-3 mt-1">
<div class="sc-card sc-in flex items-center gap-5" style="--d:.08s; padding: 0.72rem 1.15rem; border-color: rgba(52,211,153,0.45)">
<div style="min-width: 175px; font-size: 1.25rem; font-weight: 800; color: #a7f3d0">NGINX</div>
<div style="font-size: 1.08rem; color: #eaf0f8; font-weight: 600">Proxying, balancing, caching, TLS <span class="muted" style="font-weight: 500">· also static content</span></div>
</div>

<div class="sc-card sc-in flex items-center gap-5" style="--d:.16s; padding: 0.72rem 1.15rem; border-color: rgba(125,211,252,0.45)">
<div style="min-width: 175px; font-size: 1.25rem; font-weight: 800; color: #bae6fd">HAProxy</div>
<div style="font-size: 1.08rem; color: #eaf0f8; font-weight: 600">Layer 4 / Layer 7 balancing and proxying <span class="muted" style="font-weight: 500">· high-performance</span></div>
</div>

<div class="sc-card sc-in flex items-center gap-5" style="--d:.24s; padding: 0.72rem 1.15rem; border-color: rgba(216,180,254,0.45)">
<div style="min-width: 175px; font-size: 1.25rem; font-weight: 800; color: #e9d5ff">Envoy</div>
<div style="font-size: 1.08rem; color: #eaf0f8; font-weight: 600">Routing, observability, retries, circuit breaking <span class="muted" style="font-weight: 500">· cloud-native / service-to-service</span></div>
</div>

<div class="sc-card sc-in flex items-center gap-5" style="--d:.32s; padding: 0.72rem 1.15rem; border-color: rgba(244,193,74,0.45)">
<div style="min-width: 175px; font-size: 1.25rem; font-weight: 800; color: #fde68a">Managed Cloud</div>
<div style="font-size: 1.08rem; color: #eaf0f8; font-weight: 600">Managed cloud load balancers and gateways performing similar roles</div>
</div>
</div>

<div class="mt-3 text-center muted sc-in" style="--d:.42s; font-size: 0.96rem; font-weight: 600; letter-spacing: 0.04em">
Gateways • ingress controllers • CDNs can also proxy.
</div>

<!--
<div dir="rtl">

در عمل وقتی می‌خواهید ⁨Reverse Proxy⁩ پیاده‌سازی کنید، چند گزینه‌ی شناخته‌شده دارید. اولی ⁨NGINX⁩ است که از ⁨Reverse Proxying⁩، ⁨Load Balancing⁩، کش کردن، ⁨TLS Termination⁩ و سرو کردن محتوای استاتیک پشتیبانی می‌کند.

دومی ⁨HAProxy⁩ است که برای پروکسی و ⁨Load Balancing⁩ با کارایی بالا در هر دو لایه‌ی ⁨Layer 4⁩ و ⁨Layer 7⁩ شناخته می‌شود. سومی ⁨Envoy⁩ است که بیشتر با معماری‌های ⁨Cloud-Native⁩ و میکروسرویس‌ها همراه است؛ قابلیت‌هایی مثل مسیریابی پیشرفته، ⁨Observability⁩، ⁨Retries⁩ و ⁨Circuit Breaking⁩ دارد، در ارتباط سرویس‌به‌سرویس نقش مهمی بازی می‌کند و اغلب درست کنار خود سرویس‌ها اجرا می‌شود.

در کنار این‌ها، سرویس‌های مدیریت‌شده‌ی ابری مثل ⁨Load Balancer⁩ها و ⁨Gateway⁩های کلود هم می‌توانند همین نقش‌ها را انجام بدهند. و به خط پایین اسلاید هم دقت کنید: خیلی وقت‌ها یک ⁨Load Balancer⁩، ⁨API Gateway⁩، ⁨Ingress Controller⁩ یا ⁨CDN⁩ دقیقاً رفتار ⁨Reverse Proxy⁩ دارد، حتی اگر اسمش «پروکسی معکوس» نباشد. حالا بیایید ببینیم تفاوت ⁨Layer 4⁩ و ⁨Layer 7⁩ که درباره‌ی ⁨HAProxy⁩ گفتیم دقیقاً یعنی چه.

</div>
-->

---
layout: default
class: sc
section: Layers
---

<div class="sc-kicker">Inspection Depth</div>

# Layer 4 vs Layer 7

<div class="sc-lead">Connection-level forwarding versus application-aware routing.</div>

<div class="sc-grid-2 mt-1">
<!-- Layer 4 -->
<div class="sc-card sc-in" style="--d:.1s; border-color: rgba(244,193,74,0.45); padding: 1rem 1.15rem">
<div class="sc-chip gold" style="font-size: 0.85rem">Layer 4</div>
<div class="sc-card-title mt-2" style="color: #fde68a">TCP / UDP connections</div>
<div class="sc-card-sub" style="color: #d5e0ee">Forwards connections without inspecting their contents.</div>
<svg viewBox="0 0 390 120" class="sc-svg mt-3">
<rect x="6" y="34" width="76" height="52" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="44" y="65" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">Client</text>
<ScArrow :x1="88" :y1="60" :x2="132" :y2="60" color="#f4c14a" :width="2.2" flow />
<rect x="138" y="20" width="118" height="80" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
<text x="197" y="54" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">L4 Proxy</text>
<text x="197" y="76" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">TCP / UDP only</text>
<ScArrow :x1="262" :y1="60" :x2="304" :y2="60" color="#f4c14a" :width="2.2" flow />
<rect x="310" y="34" width="74" height="52" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="347" y="65" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">Backend</text>
</svg>
</div>

<!-- Layer 7 -->
<div class="sc-card sc-in" style="--d:.24s; border-color: rgba(94,234,212,0.45); padding: 1rem 1.15rem">
<div class="sc-chip teal" style="font-size: 0.85rem">Layer 7</div>
<div class="sc-card-title mt-2" style="color: #99f6e4">Application protocol, often HTTP</div>
<div class="sc-card-sub" style="color: #d5e0ee">Decisions: <b>path • header • hostname</b></div>
<svg viewBox="0 0 390 120" class="sc-svg mt-3">
<rect x="6" y="34" width="70" height="52" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="41" y="65" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">Client</text>
<ScArrow :x1="82" :y1="60" :x2="122" :y2="60" color="#5eead4" :width="2.2" flow />
<rect x="128" y="14" width="128" height="92" rx="12" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="2" />
<text x="192" y="42" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">L7 Proxy</text>
<text x="192" y="64" text-anchor="middle" fill="#eaf0f8" style="font-size: 11px" class="sc-mono">path • header</text>
<text x="192" y="84" text-anchor="middle" fill="#eaf0f8" style="font-size: 11px" class="sc-mono">hostname</text>
<ScArrow :x1="262" :y1="44" :x2="304" :y2="34" color="#5eead4" :width="2" flow />
<ScArrow :x1="262" :y1="76" :x2="304" :y2="86" color="#5eead4" :width="2" flow />
<rect x="310" y="14" width="74" height="38" rx="9" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="347" y="38" text-anchor="middle" fill="#c7d2fe" style="font-size: 11px" font-weight="700">Svc A</text>
<rect x="310" y="68" width="74" height="38" rx="9" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="347" y="92" text-anchor="middle" fill="#c7d2fe" style="font-size: 11px" font-weight="700">Svc B</text>
</svg>
</div>
</div>

<!--
<div dir="rtl">

پروکسی‌ها را اغلب بر اساس لایه‌ای که در آن کار می‌کنند هم دسته‌بندی می‌کنند: ⁨Layer 4⁩ یا ⁨Layer 7⁩.

پروکسی ⁨Layer 4⁩ در سطح اتصال‌های ⁨TCP⁩ یا ⁨UDP⁩ کار می‌کند و ترافیک را بدون این‌که محتوای داخل آن را باز کند و بخواند فوروارد می‌کند. یعنی فقط اتصال را می‌بیند و جلو می‌فرستد.

در مقابل، پروکسی ⁨Layer 7⁩ پروتکل لایه‌ی اپلیکیشن را می‌فهمد—که در وب معمولاً ⁨HTTP⁩ است. چون محتوای درخواست اپلیکیشنی را می‌فهمد، می‌تواند بر اساس چیزهایی مثل مسیر یا ⁨Path⁩، ⁨Header⁩ها، یا ⁨Hostname⁩ تصمیم بگیرد که درخواست به کدام سرویس برود. دقیقاً همان مثالی که کمی قبل دیدیم، یعنی فرستادن `/users` و `/payments` به دو سرویس جدا، نمونه‌ای از تصمیم‌گیری در ⁨Layer 7⁩ است. حالا بیایید به‌صورت مفهومی ببینیم پیکربندی یک ⁨Reverse Proxy⁩ در ⁨NGINX⁩ چطور از یک ⁨Backend⁩ به چند ⁨Backend⁩ پیش می‌رود.

</div>
-->

---
layout: default
class: sc
section: NGINX Concept
---

<div class="sc-kicker">Conceptual Structure (Not Code)</div>

# NGINX: From One Backend to Many

<div class="sc-lead"><b>Install → validate → reload</b> · conceptual progression of configuration structure.</div>

<svg viewBox="0 0 920 264" class="sc-svg mt-1">
<!-- Stage 1 -->
<g class="sc-in" style="--d:.1s">
<rect x="16" y="10" width="430" height="190" rx="16" fill="rgba(21,35,56,0.94)" stroke="#5eead4" stroke-width="2" />
<text x="38" y="38" fill="#99f6e4" style="font-size: 12px" font-weight="800" letter-spacing="1.1">STAGE 1 · SINGLE BACKEND</text>

<rect x="38" y="54" width="176" height="126" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.6" />
<text x="126" y="82" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800" class="sc-mono">server block</text>
<text x="126" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px" font-weight="600">Forward all requests</text>
<text x="126" y="136" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">+ original-request</text>
<text x="126" y="156" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">headers</text>

<ScArrow :x1="222" :y1="117" :x2="286" :y2="117" color="#5eead4" :width="2.4" flow />

<rect x="294" y="76" width="132" height="82" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="360" y="112" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">One HTTP</text>
<text x="360" y="134" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">Backend</text>
</g>

<!-- Stage 2 -->
<g class="sc-in" style="--d:.26s">
<rect x="474" y="10" width="430" height="190" rx="16" fill="rgba(21,35,56,0.94)" stroke="#f4c14a" stroke-width="2" />
<text x="496" y="38" fill="#fde68a" style="font-size: 12px" font-weight="800" letter-spacing="1.1">STAGE 2 · MULTIPLE BACKENDS</text>

<rect x="496" y="54" width="184" height="126" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="588" y="82" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800" class="sc-mono">upstream block</text>
<text x="588" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px" font-weight="600">Spread across backends</text>
<text x="588" y="136" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">+ failure settings</text>
<text x="588" y="160" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">round robin / least_conn</text>

<ScArrow :x1="688" :y1="92" :x2="742" :y2="76" color="#f4c14a" :width="2.2" flow />
<ScArrow :x1="688" :y1="117" :x2="742" :y2="117" color="#f4c14a" :width="2.2" flow />
<ScArrow :x1="688" :y1="142" :x2="742" :y2="158" color="#f4c14a" :width="2.2" flow />

<rect x="750" y="56" width="134" height="36" rx="9" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="817" y="79" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">Backend 1</text>
<rect x="750" y="99" width="134" height="36" rx="9" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="817" y="122" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">Backend 2</text>
<rect x="750" y="142" width="134" height="36" rx="9" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="817" y="165" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">Backend 3</text>
</g>

<!-- Bottom chips bar -->
<g class="sc-in" style="--d:.42s">
<rect x="16" y="214" width="286" height="42" rx="10" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="159" y="240" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="700">Workflow: Install → validate → reload</text>

<rect x="316" y="214" width="288" height="42" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.5" />
<text x="460" y="240" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Default: round robin</text>

<rect x="618" y="214" width="286" height="42" rx="10" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.5" />
<text x="761" y="240" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Option: least_conn</text>
</g>
</svg>

<!--
<div dir="rtl">

در این اسلاید روند مفهومی راه‌اندازی ⁨NGINX⁩ را می‌بینیم؛ و همین ابتدا شفاف بگویم که دستورات دقیق شل و بلوک‌های پیکربندی واقعیِ منبع در دسترس نبودند، بنابراین اینجا به‌جای کد قابل اجرا، ساختار مفهومی را نشان می‌دهیم تا چیزی از خودمان نسازیم.

روند کلی کار سه مرحله دارد: نصب، اعتبارسنجی پیکربندی، و سپس ⁨Reload⁩ کردن سرویس. در مرحله‌ی اولِ ساختار، یک `server` بلاک داریم که همه‌ی درخواست‌ها را به یک سرور ⁨HTTP⁩ در ⁨Backend⁩ فوروارد می‌کند و هم‌زمان ⁨Header⁩هایی را تنظیم می‌کند که اطلاعات درخواست اصلی کلاینت را به ⁨Backend⁩ منتقل کنند.

در مرحله‌ی دوم، وقتی بیش از یک ⁨Backend⁩ داریم، یک `upstream` بلاک معرفی می‌کنیم که درخواست‌ها را بین چند سرور ⁨Backend⁩ پخش می‌کند و تنظیمات مدیریت خطا هم در آن تعریف می‌شود. ⁨NGINX⁩ به‌صورت پیش‌فرض از الگوریتم ⁨Round Robin⁩ استفاده می‌کند. گزینه‌ی دیگری مثل `least_conn` سروری را انتخاب می‌کند که کمترین اتصال فعال را دارد و وقتی مدت‌زمان پاسخ‌گویی درخواست‌ها با هم فرق دارد می‌تواند کمک کند. مسیریابی چسبنده یا ⁨Sticky Routing⁩ هم ممکن است، اما باید با احتیاط به آن نگاه کرد؛ چون ممکن است وابستگی برنامه به وضعیت محلیِ یک سرور خاص را پنهان کند. در اسلاید بعدی می‌بینیم چرا این نمونه‌ی کوچک برای ⁨Production⁩ کافی نیست.

</div>
-->

---
layout: default
class: sc
section: Production
---

<div class="sc-kicker">Beyond the Minimal Example</div>

# A Production Configuration Needs More

<div class="sc-lead">An instructional proxy example is only the starting point.</div>

<div class="sc-grid-3 mt-2">
<div class="sc-card sc-in" style="--d:.1s; border-color: rgba(94,234,212,0.45); padding: 1.15rem 1.2rem">
<div style="font-size: 0.85rem; font-weight: 800; letter-spacing: 0.14em; text-transform: uppercase; color: #5eead4">Transport &amp; Traffic</div>
<div class="mt-3 flex flex-col gap-2.5" style="font-size: 1.18rem; font-weight: 700; color: #eaf0f8">
<div>• HTTPS</div>
<div>• Access logs</div>
<div>• Request size limits</div>
<div>• Buffering</div>
</div>
</div>

<div class="sc-card sc-in" style="--d:.22s; border-color: rgba(244,193,74,0.45); padding: 1.15rem 1.2rem">
<div style="font-size: 0.85rem; font-weight: 800; letter-spacing: 0.14em; text-transform: uppercase; color: #f4c14a">Resilience &amp; Efficiency</div>
<div class="mt-3 flex flex-col gap-2.5" style="font-size: 1.18rem; font-weight: 700; color: #eaf0f8">
<div>• Health checks / failure policy</div>
<div>• Compression</div>
</div>
</div>

<div class="sc-card sc-in" style="--d:.34s; border-color: rgba(165,180,252,0.45); padding: 1.15rem 1.2rem">
<div style="font-size: 0.85rem; font-weight: 800; letter-spacing: 0.14em; text-transform: uppercase; color: #a5b4fc">Hardening &amp; Limits</div>
<div class="mt-3 flex flex-col gap-2.5" style="font-size: 1.18rem; font-weight: 700; color: #eaf0f8">
<div>• Security headers</div>
<div>• Application-appropriate timeouts</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

خیلی مهم است که آن ساختار ساده‌ی ⁨NGINX⁩ را با یک پیکربندی آماده‌ی ⁨Production⁩ اشتباه نگیریم. آن مثال فقط برای فهمیدن ایده است.

در محیط واقعی ⁨Production⁩ باید به مجموعه‌ای از جزئیات دیگر هم توجه شود: فعال کردن ⁨HTTPS⁩، ثبت ⁨Access Log⁩ها، تعیین محدودیت اندازه‌ی درخواست‌ها، تصمیم‌گیری درباره‌ی ⁨Buffering⁩، داشتن ⁨Health Check⁩ و سیاست مشخص برای مواجهه با خطا، فعال کردن ⁨Compression⁩، اضافه کردن ⁨Security Header⁩ها، و تنظیم ⁨Timeout⁩های متناسب با رفتار واقعی اپلیکیشن.

ندیدن همین موارد در محیط عملیاتی می‌تواند به خطاهای سخت، مصرف بی‌رویه‌ی منابع یا ریسک‌های امنیتی منجر شود. حالا در اسلاید آخر همه‌ی این مفاهیم را در یک جمع‌بندی شفاف کنار هم می‌گذاریم.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">Takeaway</div>

# Which Side Does It Represent?

<div class="sc-lead"><b>Forward → clients → outbound</b> · <b>Reverse → backends → inbound</b></div>

<svg viewBox="0 0 920 264" class="sc-svg mt-1">
<!-- Opening pair of paths -->
<g class="sc-in" style="--d:.08s">
<rect x="16" y="8" width="434" height="128" rx="16" fill="rgba(244,193,74,0.09)" stroke="#f4c14a" stroke-width="1.9" />
<text x="36" y="34" fill="#fde68a" style="font-size: 12px" font-weight="800" letter-spacing="1">FORWARD → CLIENTS → OUTBOUND TRAFFIC</text>
<rect x="36" y="54" width="96" height="58" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="84" y="88" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Clients</text>
<ScArrow :x1="138" :y1="83" :x2="174" :y2="83" color="#f4c14a" :width="2.2" flow />
<rect x="180" y="50" width="112" height="66" rx="12" fill="rgba(244,193,74,0.2)" stroke="#f4c14a" stroke-width="2" />
<text x="236" y="88" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">Forward</text>
<ScArrow :x1="298" :y1="83" :x2="332" :y2="83" color="#93a6bd" :width="2" />
<rect x="338" y="54" width="94" height="58" rx="10" fill="rgba(216,180,254,0.12)" stroke="#d8b4fe" stroke-width="1.6" />
<text x="385" y="88" text-anchor="middle" fill="#e9d5ff" style="font-size: 12px" font-weight="700">Destination</text>
</g>

<g class="sc-in" style="--d:.2s">
<rect x="470" y="8" width="434" height="128" rx="16" fill="rgba(94,234,212,0.09)" stroke="#5eead4" stroke-width="1.9" />
<text x="490" y="34" fill="#99f6e4" style="font-size: 12px" font-weight="800" letter-spacing="1">REVERSE → BACKENDS → INBOUND TRAFFIC</text>
<rect x="490" y="54" width="90" height="58" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="535" y="88" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Client</text>
<ScArrow :x1="586" :y1="83" :x2="620" :y2="83" color="#93a6bd" :width="2" />
<rect x="626" y="50" width="112" height="66" rx="12" fill="rgba(94,234,212,0.18)" stroke="#5eead4" stroke-width="2" />
<text x="682" y="88" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Reverse</text>
<ScArrow :x1="744" :y1="83" :x2="780" :y2="83" color="#5eead4" :width="2.2" flow />
<rect x="786" y="54" width="98" height="58" rx="10" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="835" y="88" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">Backends</text>
</g>

<!-- Key takeaway + closing question -->
<g class="sc-in" style="--d:.34s">
<rect x="16" y="150" width="888" height="44" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="460" y="177" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-weight="700">Load balancing is one possible reverse-proxy job — alongside TLS, caching, routing, and filtering</text>
</g>

<g class="sc-in" style="--d:.46s">
<rect x="16" y="206" width="888" height="52" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="460" y="239" text-anchor="middle" fill="#c7d2fe" style="font-size: 20px" font-weight="800">Who is the proxy acting for?</text>
</g>
</svg>

<!--
<div dir="rtl">

بیایید برگردیم به همان دو مسیر اول ویدیو و همه‌چیز را جمع کنیم. ⁨Forward Proxy⁩ در سمت کلاینت‌ها می‌نشیند و روی ترافیک خروجی کار می‌کند—برای چیزهایی مثل کاهش افشای آدرس مستقیم، کنترل و مانیتورینگ خروجی، کش مشترک یا عبور از یک شبکه‌ی دیگر. ⁨Reverse Proxy⁩ در سمت سرورهای ⁨Backend⁩ است و ترافیک ورودی را مدیریت می‌کند—از توزیع بار و ⁨TLS Termination⁩ گرفته تا کش کردن بااحتیاط، محافظت از مرز ⁨Backend⁩ و مسیریابی بین سرویس‌ها.

یادتان باشد که ⁨Load Balancing⁩ فقط یکی از کارهای ممکن یک ⁨Reverse Proxy⁩ است، نه تمام آن؛ و ابزارهایی مثل ⁨Gateway⁩، ⁨Ingress Controller⁩ و ⁨CDN⁩ هم اغلب همین نقش را بازی می‌کنند.

پس هر وقت در یک نمودار معماری با یک سرور میانی روبه‌رو شدید و خواستید سریع تشخیص بدهید با چه نوع پروکسی طرف هستید، فقط همین یک سؤال را از خودتان بپرسید: «این پروکسی به نمایندگی از چه کسی عمل می‌کند؟» ممنون که تا آخر این جلسه همراه بودید.

</div>
-->
