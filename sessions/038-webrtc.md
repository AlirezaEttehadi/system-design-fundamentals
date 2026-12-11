---
theme: default
title: WebRTC
info: |
  WebRTC: Real-Time Audio, Video, and Data in the Browser —
  System Design Fundamentals, Session 38.
  A Persian-narrated educational video covering why WebRTC exists,
  signaling, SDP offer/answer, ICE/STUN/TURN, browser APIs,
  media transport (RTP/RTCP/SRTP/DTLS/SCTP), codecs and data channels,
  mesh vs SFU vs MCU, simulcast/SVC vs HLS/DASH, security and ops,
  and when WebRTC is the right choice.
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
  ogTitle: WebRTC
  ogDescription: Browser APIs and Protocols for Low-Delay Audio, Video, and Data
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Foundations · Session 38</div>
<h1 style="font-size: 2.35rem; line-height: 1.05">WebRTC:<br><span style="color:#99f6e4">Why It Exists</span></h1>
<div class="mt-3 text-base muted leading-snug">Server-mediated paths work for chat and dashboards — live media needs a low-delay path.</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">Signaling</span>
<span class="sc-chip teal" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Media</span>
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">ICE</span>
<span class="sc-chip bad" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">TURN</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 440 300" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<text x="220" y="24" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">Every A/V packet via app servers</text>
<rect x="40" y="40" width="80" height="48" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="80" y="68" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800">Alice</text>
<rect x="180" y="40" width="80" height="48" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="220" y="68" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="800">App</text>
<rect x="320" y="40" width="80" height="48" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="360" y="68" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800">Bob</text>
<ScArrow :x1="120" :y1="58" :x2="180" :y2="58" color="#fb7185" :width="2" flow />
<ScArrow :x1="260" :y1="58" :x2="320" :y2="58" color="#fb7185" :width="2" flow />
<text x="220" y="108" text-anchor="middle" fill="#fda4af" style="font-size: 11px">extra latency · bandwidth cost</text>
</g>
<g class="sc-in" style="--d:.24s">
<line x1="30" y1="128" x2="410" y2="128" stroke="#2a3f5c" />
<text x="220" y="152" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">WebRTC idea: low-delay media path</text>
<rect x="60" y="172" width="90" height="56" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="105" y="204" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Alice</text>
<ScArrow :x1="150" :y1="194" :x2="290" :y2="194" color="#5eead4" :width="2.4" flow />
<ScArrow :x1="290" :y1="210" :x2="150" :y2="210" color="#5eead4" :width="2.4" dashed />
<text x="220" y="186" text-anchor="middle" fill="#99f6e4" style="font-size: 11px" font-weight="700">media</text>
<rect x="290" y="172" width="90" height="56" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="335" y="204" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Bob</text>
<text x="220" y="268" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Browser APIs + protocols for audio, video, and data</text>
</g>
</svg>
</div>
</div>
<!--
<div dir="rtl">

سلام، خوش اومدید. جلسه‌ی سی‌وهشتم ⁨System Design Foundations⁩ه. امروز می‌ریم سراغ ⁨WebRTC⁩. رابط‌های برنامه‌نویسی مرورگر و پروتکل‌هایی برای صوت، ویدیو و داده با تأخیر کم.

برای اعلان‌ها، چت متنی، داشبورد‌ها و همکاری سبک، رد شدن از سرور‌های اپلیکیشن معمولاً منطقیه. ولی اگه هر بسته‌ی صوت و ویدیو هم از همون سرور‌های اپلیکیشن بگذره، تأخیر و هزینه‌ی پهنای باند بالا می‌ره. مخصوصاً وقتی جریان زنده و دوطرفه باشه.

⁨WebRTC⁩ برای همین ساخته شده. مسیر کم‌تأخیر برای رسانه، نه جایگزینی برای همه‌ی انواع ارتباط. تو حدود چهارده دقیقه می‌بینیم ⁨P2P⁩ یعنی بدون سرور نیست، ⁨Signaling⁩ و ⁨ICE⁩ و ⁨TURN⁩ چه نقشی دارن، معماری‌های گروهی مثل ⁨Mesh⁩ و ⁨SFU⁩ و ⁨MCU⁩ چه بده‌بستان‌هایی دارن، و کی ⁨WebRTC⁩ انتخاب درستیِه.

</div>
-->

---
layout: default
class: sc
section: Reality
---

<div class="sc-kicker">Reality · Servers Still Matter</div>

# Peer-to-Peer Does Not Mean Server-Free

<div class="sc-lead">A 1:1 call still needs servers for setup — and sometimes for media itself.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="40" y="40" width="110" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.7" />
<text x="95" y="72" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Alice</text>
<text x="95" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">browser</text>
<rect x="770" y="40" width="110" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.7" />
<text x="825" y="72" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Bob</text>
<text x="825" y="94" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">browser</text>
</g>
<g class="sc-in" style="--d:.14s">
<rect x="360" y="20" width="200" height="70" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.7" />
<text x="460" y="52" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">Signaling server</text>
<text x="460" y="72" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">control messages</text>
<ScArrow :x1="150" :y1="60" :x2="360" :y2="60" color="#a5b4fc" :width="2.2" dashed />
<ScArrow :x1="560" :y1="60" :x2="770" :y2="60" color="#a5b4fc" :width="2.2" dashed />
</g>
<g v-click class="sc-in" style="--d:.22s">
<ScArrow :points="[[150,120],[280,200],[640,200],[770,120]]" color="#5eead4" :width="2.6" flow />
<text x="460" y="188" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">possible direct media path</text>
</g>
<g v-click class="sc-in" style="--d:.3s">
<rect x="80" y="220" width="760" height="60" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="460" y="246" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="600">Production still needs servers for setup, path discovery,</text>
<text x="460" y="266" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px" font-weight="600">relaying failed direct connections, and scaling group calls</text>
</g>
</svg>
<!--
<div dir="rtl">

نکته‌ی اول و خیلی مهم. ⁨Peer-to-Peer⁩ یعنی بدون سرور نیست. توی یه تماس یک‌به‌یک، معمولاً یه ⁨Signaling Server⁩ هست که پیام‌های کنترلی کوچیک رو بین آلیس و باب جابه‌جا می‌کنه تا جلسه برقرار بشه. بعد ممکنه مسیر مستقیم رسانه بین دو مرورگر باز بشه.

ولی توی پروداکشن هنوز به سرور نیاز دارید. برای راه‌اندازی جلسه، کشف مسیر شبکه، رله وقتی مسیر مستقیم شکست می‌خوره، و مقیاس دادن تماس‌های گروهی. ⁨WebRTC⁩ سرور‌ها رو حذف نمی‌کنه. نقش بعضی از اون‌ها رو عوض می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Scope
---

<div class="sc-kicker">Scope · Boundaries</div>

# What WebRTC Provides — and What It Does Not

<div class="sc-lead">Media plumbing is in scope. Users, rooms, and app protocol are yours.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div class="sc-card good sc-in" style="--d:.08s; padding: 0.55rem 0.75rem" v-click>
<div class="sc-chip good" style="font-size: 0.6rem">WebRTC handles</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.45">
Media capture · connection setup<br>
Encryption · congestion control<br>
Codec negotiation · transport
</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.55rem 0.75rem; border-color: rgba(251,113,133,0.4)" v-click>
<div class="sc-chip bad" style="font-size: 0.6rem">Application owns</div>
<div class="sc-card-sub mt-2" style="font-size: 0.8rem; line-height: 1.45">
Users · rooms · permissions<br>
Signaling channel &amp; messages<br>
Application protocol &amp; UX
</div>
</div>
</div>

<svg viewBox="0 0 920 140" class="sc-svg mt-2 sc-in" style="--d:.28s">
<rect x="40" y="20" width="840" height="100" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="460" y="60" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="700">WebRTC does not define how you model people, rooms, or authorization</text>
<text x="460" y="88" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Signaling is required — but the protocol and server are application choices</text>
</svg>
<!--
<div dir="rtl">

مرز دامنه رو روشن کنیم. ⁨WebRTC⁩ ضبط رسانه، راه‌اندازی اتصال، رمزنگاری، کنترل ازدحام، مذاکره‌ی ⁨Codec⁩ و انتقال رو پوشش می‌ده. اینا زیرساخت رسانه‌ان.

ولی کاربرها، اتاق‌ها، مجوزها، کانال و پیام‌های ⁨Signaling⁩، و پروتکل اپلیکیشن مال شمائه. ⁨WebRTC⁩ تعریف نمی‌کنه آدم‌ها، اتاق‌ها یا مجوز‌ها رو چطور مدل کنید. ⁨Signaling⁩ لازمه، ولی پروتکل و سرورش انتخاب محصوله. بخشی از استانداردی نیست که همه چیز رو براتون تعریف کنه.

</div>
-->

---
layout: default
class: sc
section: Setup
---

<div class="sc-kicker">Setup · Before Media Flows</div>

# The Setup Problem

<div class="sc-lead">Peers must exchange session facts before audio or video can start.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.45rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.5rem 0.6rem; border-color: rgba(165,180,252,0.45)" v-click>
<div class="sc-chip" style="font-size: 0.58rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">Media</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.35">Supported audio/video formats and directions</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.5rem 0.6rem; border-color: rgba(244,193,74,0.45)" v-click>
<div class="sc-chip gold" style="font-size: 0.58rem">Network</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.35">Possible network paths and candidates</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.5rem 0.6rem; border-color: rgba(94,234,212,0.4)" v-click>
<div class="sc-chip teal" style="font-size: 0.58rem">Crypto</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.35">Encryption-related setup information</div>
</div>
</div>
<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-card sc-in" style="--d:.26s; padding: 0.5rem 0.6rem; border-color: rgba(216,180,254,0.45)" v-click>
<div class="sc-chip" style="font-size: 0.58rem; border-color: rgba(216,180,254,0.5); color: #e9d5ff">Membership</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.35">Who is in the room — and who may join</div>
</div>
<div class="sc-card sc-in" style="--d:.32s; padding: 0.5rem 0.6rem; border-color: rgba(251,113,133,0.4)" v-click>
<div class="sc-chip bad" style="font-size: 0.58rem">Authorization</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.35">Permission to call, publish, or listen</div>
</div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.4s; padding: 0.5rem 0.85rem; border-color: rgba(94,234,212,0.4); text-align: center">
<div style="font-size: 0.86rem; color: #99f6e4; font-weight: 650">Signaling is usually built over WebSockets or HTTPS — carrying control, not media packets</div>
</div>
<!--
<div dir="rtl">

قبل از این‌که رسانه جریان بگیره، طرف‌ها باید چند دسته اطلاعات رو رد و بدل کنن. فرمت‌های صوت و ویدیوی پشتیبانی‌شده و جهت‌ها، مسیر‌های ممکن شبکه و ⁨Candidate⁩ها، اطلاعات راه‌اندازی مرتبط با رمزنگاری، عضویت اتاق، و مجوز تماس یا پخش یا شنیدن.

این تبادل رو معمولاً روی ⁨WebSocket⁩ یا ⁨HTTPS⁩ پیاده می‌کنید. ⁨Signaling⁩ پیام‌های کنترلی کوچیک رو حمل می‌کنه، نه بسته‌های صوت و ویدیو. بدون این مرحله‌ی راه‌اندازی، مسیر رسانه اصلاً شروع نمی‌شه.

</div>
-->

---
layout: default
class: sc
section: Signaling
---

<div class="sc-kicker">Signaling · Control Path</div>

# Signaling Flow

<div class="sc-lead">Small control messages via the signaling server — never the audio/video packets.</div>

<svg viewBox="0 0 920 310" class="sc-svg mt-1">
<rect x="40" y="30" width="120" height="60" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="100" y="65" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Alice</text>
<rect x="400" y="30" width="160" height="60" rx="12" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="480" y="65" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">Signaling server</text>
<rect x="760" y="30" width="120" height="60" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="820" y="65" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Bob</text>

<g v-click="1">
<ScArrow :x1="160" :y1="70" :x2="400" :y2="70" color="#a5b4fc" :width="2" dashed />
<text x="280" y="58" text-anchor="middle" fill="#c7d2fe" style="font-size: 11px" font-weight="700">1 · join room</text>
</g>
<g v-click="2">
<ScArrow :x1="160" :y1="110" :x2="400" :y2="110" color="#a5b4fc" :width="2" dashed />
<ScArrow :x1="560" :y1="110" :x2="760" :y2="110" color="#a5b4fc" :width="2" dashed />
<text x="480" y="130" text-anchor="middle" fill="#c7d2fe" style="font-size: 11px" font-weight="700">2 · SDP offer → answer</text>
</g>
<g v-click="3">
<ScArrow :x1="160" :y1="160" :x2="400" :y2="160" color="#a5b4fc" :width="2" dashed />
<ScArrow :x1="560" :y1="160" :x2="760" :y2="160" color="#a5b4fc" :width="2" dashed />
<ScArrow :x1="400" :y1="160" :x2="160" :y2="160" color="#a5b4fc" :width="2" dashed />
<ScArrow :x1="760" :y1="160" :x2="560" :y2="160" color="#a5b4fc" :width="2" dashed />
<text x="480" y="180" text-anchor="middle" fill="#c7d2fe" style="font-size: 11px" font-weight="700">3 · ICE candidates (both ways)</text>
</g>
<g v-click="4">
<ScArrow :x1="160" :y1="210" :x2="400" :y2="210" color="#a5b4fc" :width="2" dashed />
<ScArrow :x1="560" :y1="210" :x2="760" :y2="210" color="#a5b4fc" :width="2" dashed />
<text x="480" y="230" text-anchor="middle" fill="#93a6bd" style="font-size: 11px" font-weight="700">4 · leave / reconnect / device change</text>
</g>
<g v-click="5">
<rect x="120" y="250" width="680" height="44" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
<text x="460" y="278" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Signaling routes control — media packets take a different path</text>
</g>
</svg>
<!--
<div dir="rtl">

جریان ⁨Signaling⁩ رو مرحله‌به‌مرحله ببینیم. آلیس از طریق سرور ⁨Signaling⁩ به اتاق می‌پیونده. بعد ⁨SDP Offer⁩ می‌فرسته و باب ⁨SDP Answer⁩ می‌ده. بعد ⁨ICE Candidate⁩ها توی هر دو جهت مبادله می‌شن. در طول جلسه، ترک اتاق، وصل مجدد، یا تغییر دستگاه هم از همین مسیر کنترلی می‌اد.

تأکید کلیدی: ⁨Signaling⁩ فقط پیام‌های کنترلی کوچیک رو مسیریابی می‌کنه و بسته‌های صوت و ویدیو رو حمل نمی‌کنه. رسانه مسیر جداگانه‌ای داره که بعداً با ⁨ICE⁩ پیدا می‌شه.

</div>
-->

---
layout: default
class: sc
section: SDP
---

<div class="sc-kicker">SDP · Session Description</div>

# SDP Offer / Answer

<div class="sc-lead">A text format for describing a session — negotiate common codecs and directions.</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="30" width="360" height="180" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="220" y="62" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">SDP Offer</text>
<text x="220" y="96" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px">audio: Opus, G.711…</text>
<text x="220" y="122" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px">video: VP8, H.264…</text>
<text x="220" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">directions · crypto setup</text>
<text x="220" y="178" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">Alice proposes</text>
</g>
<g class="sc-in" style="--d:.18s">
<ScArrow :x1="420" :y1="110" :x2="500" :y2="110" color="#f4c14a" :width="2.4" flow />
<text x="460" y="96" text-anchor="middle" fill="#fde68a" style="font-size: 11px" font-weight="700">negotiate</text>
</g>
<g class="sc-in" style="--d:.26s">
<rect x="520" y="30" width="360" height="180" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.6" />
<text x="700" y="62" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">SDP Answer</text>
<text x="700" y="96" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px">common audio codec</text>
<text x="700" y="122" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px">common video codec</text>
<text x="700" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">agreed directions</text>
<text x="700" y="178" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">Bob accepts / selects</text>
</g>
<g v-click class="sc-in" style="--d:.36s">
<rect x="120" y="230" width="680" height="40" rx="10" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="460" y="256" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="650">Treat SDP as browser-generated setup text — avoid casual hand-editing</text>
</g>
</svg>
<!--
<div dir="rtl">

⁨SDP⁩ یه قالب متنی برای توصیف جلسه‌ست. یه طرف ⁨Offer⁩ می‌سازه. مثلاً فهرست ⁨Codec⁩های صوت و ویدیو، جهت‌ها، و اطلاعات راه‌اندازی رمزنگاری. طرف دیگه ⁨Answer⁩ می‌ده تا روی چیز‌های مشترک جمع بشن.

در عمل، مرورگر ⁨SDP⁩ رو تولید می‌کنه. شما به‌عنوان توسعه‌دهنده معمولاً باید اون رو فرمت راه‌اندازی تولیدشده‌ی مرورگر بدونید، نه متنی که بی‌ملاحظه دستکاری می‌کنید. ویرایش سرسری ⁨SDP⁩ منبع باگ‌های سخت‌یابه.

</div>
-->

---
layout: default
class: sc
section: ICE
---

<div class="sc-kicker">ICE · Path Discovery</div>

# ICE Finds a Working Path

<div class="sc-lead">Gather candidates, exchange them, test pairs, then select a working path.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g v-click="1">
<rect x="30" y="40" width="200" height="90" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
<text x="130" y="78" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">1 · Gather</text>
<text x="130" y="104" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">candidate addresses</text>
</g>
<g v-click="2">
<ScArrow :x1="230" :y1="85" :x2="290" :y2="85" color="#a5b4fc" :width="2" flow />
<rect x="300" y="40" width="200" height="90" rx="12" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
<text x="400" y="78" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">2 · Exchange</text>
<text x="400" y="104" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">via signaling</text>
</g>
<g v-click="3">
<ScArrow :x1="500" :y1="85" :x2="560" :y2="85" color="#fb923c" :width="2" />
<rect x="570" y="40" width="200" height="90" rx="12" fill="rgba(251,146,60,0.1)" stroke="#fb923c" />
<text x="670" y="78" text-anchor="middle" fill="#fdba74" style="font-size: 13px" font-weight="800">3 · Check</text>
<text x="670" y="104" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">test candidate pairs</text>
</g>
<g v-click="4">
<ScArrow :x1="770" :y1="85" :x2="820" :y2="85" color="#5eead4" :width="2" flow />
<rect x="780" y="150" width="110" height="50" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="835" y="180" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="800">Select</text>
</g>
<g v-click="5">
<rect x="40" y="170" width="700" height="100" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="100" y="210" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">Direct local</text>
<text x="300" y="210" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">Public / NAT</text>
<text x="520" y="210" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">Relayed (TURN)</text>
<text x="390" y="245" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">At-least-one direct path is not guaranteed — real networks may need TURN or media servers</text>
</g>
</svg>
<!--
<div dir="rtl">

⁨ICE⁩ فرآیند پیدا کردن یه مسیر کاریِه. آدرس‌های ⁨Candidate⁩ جمع می‌شن، از طریق ⁨Signaling⁩ مبادله می‌شن، جفت‌ها تست می‌شن، و یه مسیر انتخاب می‌شه. مسیر می‌تونه مستقیم محلی باشه، عمومی از پشت ⁨NAT⁩، یا رله‌شده از طریق ⁨TURN⁩.

این‌جا یه هشدار مهم منبع درس رو نگه داریم. وجود حداقل یه مسیر مستقیم تضمین نیست. توی شبکه‌های واقعی ممکنه به ⁨TURN⁩ یا سرور رسانه نیاز باشه. ⁨ICE⁩ تلاش می‌کنه. وعده‌ی موفقیت همیشگی نمی‌ده.

</div>
-->

---
layout: default
class: sc
section: Candidates
---

<div class="sc-kicker">Candidates · Address Types</div>

# ICE Candidate Types

<div class="sc-lead">Host, server-reflexive, and relay — cheaper/direct first, TURN as fallback.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.45rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.5rem 0.65rem; border-color: rgba(125,211,252,0.45)" v-click>
<div class="sc-chip" style="font-size: 0.58rem; border-color: rgba(125,211,252,0.5); color: #bae6fd">Host</div>
<div class="sc-card-title mt-1" style="font-size: 0.88rem; color: #bae6fd">Local interface address</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem; line-height: 1.35">Helps on same LAN / local nets<br>Trade-off: often unreachable across NATs</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.5rem 0.65rem; border-color: rgba(244,193,74,0.45)" v-click>
<div class="sc-chip gold" style="font-size: 0.58rem">Server-reflexive</div>
<div class="sc-card-title mt-1" style="font-size: 0.88rem; color: #fde68a">Public mapping via STUN</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem; line-height: 1.35">Helps many NAT cases<br>Trade-off: still may fail on strict NATs</div>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding: 0.5rem 0.65rem; border-color: rgba(251,113,133,0.45)" v-click>
<div class="sc-chip bad" style="font-size: 0.58rem">Relay</div>
<div class="sc-card-title mt-1" style="font-size: 0.88rem; color: #fda4af">Address on a TURN server</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem; line-height: 1.35">Helps when direct paths fail<br>Trade-off: cost, latency, capacity</div>
</div>
</div>

<svg viewBox="0 0 920 120" class="sc-svg mt-2 sc-in" style="--d:.34s">
<rect x="60" y="20" width="800" height="80" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<ScArrow :x1="140" :y1="60" :x2="300" :y2="60" color="#7dd3fc" :width="3" />
<ScArrow :x1="320" :y1="60" :x2="500" :y2="60" color="#f4c14a" :width="3" flow />
<ScArrow :x1="520" :y1="60" :x2="780" :y2="60" color="#fb7185" :width="3" />
<text x="220" y="50" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">prefer direct</text>
<text x="410" y="50" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">try NAT path</text>
<text x="650" y="50" text-anchor="middle" fill="#fda4af" style="font-size: 12px" font-weight="700">fallback to TURN</text>
<text x="460" y="82" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">ICE tries cheaper / more direct paths first</text>
</svg>
<!--
<div dir="rtl">

سه نوع ⁨Candidate⁩ رو بشناسیم. ⁨Host⁩ آدرس رابط محلیِه. روی یه ⁨LAN⁩ کمک می‌کنه، ولی اغلب از پشت ⁨NAT⁩های مختلف قابل دسترسی نیست. ⁨Server-reflexive⁩ نگاشت عمومیِه که با کمک ⁨STUN⁩ دیده می‌شه و خیلی از سناریو‌های ⁨NAT⁩ رو پوشش می‌ده، ولی روی ⁨NAT⁩های سخت‌گیر ممکنه باز هم شکست بخوره.

⁨Relay⁩ آدرسی روی سرور ⁨TURN⁩ه. وقتی مسیر مستقیم شکست می‌خوره کمک می‌کنه، با هزینه‌ی پهنای باند، تأخیر و ظرفیت. ⁨ICE⁩ معمولاً مسیر‌های ارزون‌تر و مستقیم‌تر رو اول امتحان می‌کنه و می‌تونه به ⁨TURN⁩ عقب‌نشینی کنه. بدون این‌که ⁨TURN⁩ رو «همیشه کار می‌کنه» معرفی کنیم.

</div>
-->

---
layout: default
class: sc
section: STUN
---

<div class="sc-kicker">STUN · Public Mapping</div>

# STUN: Discovering a Public Mapping

<div class="sc-lead">STUN observes how NAT translates you — it does not carry call media.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="100" width="130" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="105" y="132" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">Client</text>
<text x="105" y="152" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">private 10.x</text>
</g>
<g class="sc-in" style="--d:.16s">
<ScArrow :x1="170" :y1="130" :x2="260" :y2="130" color="#f4c14a" :width="2.2" flow />
<rect x="270" y="90" width="140" height="90" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="340" y="128" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">NAT</text>
<text x="340" y="152" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">translates</text>
</g>
<g class="sc-in" style="--d:.24s">
<ScArrow :x1="410" :y1="130" :x2="500" :y2="130" color="#f4c14a" :width="2.2" flow />
<rect x="510" y="90" width="160" height="90" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
<text x="590" y="128" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">STUN server</text>
<text x="590" y="152" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">sees public mapping</text>
</g>
<g v-click class="sc-in" style="--d:.34s">
<ScArrow :x1="510" :y1="150" :x2="410" :y2="150" color="#f4c14a" :width="2.2" dashed />
<text x="590" y="210" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">“You appear as public IP:port”</text>
</g>
<g v-click class="sc-in" style="--d:.42s">
<rect x="80" y="240" width="760" height="44" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="460" y="268" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">Small setup packets only · plan for STUN availability in production</text>
</g>
</svg>
<!--
<div dir="rtl">

⁨STUN⁩ کمک می‌کنه نگاشت عمومی پشت ⁨NAT⁩ رو کشف کنید. کلاینت آدرس خصوصی داره. ⁨NAT⁩ اون رو ترجمه می‌کنه. سرور ⁨STUN⁩ می‌بینه از بیرون چه ⁨IP:port⁩ای دیده می‌شه و همون رو به کلاینت برمیگردونه تا به‌عنوان ⁨Candidate⁩ از نوع ⁨Server-reflexive⁩ استفاده بشه.

⁨STUN⁩ بسته‌های کوچیک راه‌اندازی رد و بدل می‌کنه و رسانه رو حمل نمی‌کنه. توی پروداکشن باید برای در دسترس بودن ⁨STUN⁩ برنامه‌ریزی کنید. چون کشف مسیر بهش وابسته‌ست، نه چون رسانه ازش می‌گذره.

</div>
-->

---
layout: default
class: sc
section: TURN
---

<div class="sc-kicker">TURN · Relay Fallback</div>

# TURN: Relaying When Direct Paths Fail

<div class="sc-lead">Media stays through TURN for the call — higher cost and ops burden. Not a universal guarantee.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="110" width="120" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="100" y="150" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Alice</text>
<rect x="760" y="110" width="120" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="820" y="150" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Bob</text>
</g>
<g v-click="1">
<ScArrow :points="[[160,130],[300,40],[620,40],[760,130]]" color="#2a3f5c" :width="2" dashed />
<text x="460" y="48" text-anchor="middle" fill="#6d829b" style="font-size: 12px" font-weight="700">direct path blocked</text>
</g>
<g v-click="2">
<rect x="360" y="120" width="200" height="70" rx="12" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="1.8" />
<text x="460" y="152" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="800">TURN server</text>
<text x="460" y="172" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">relay media</text>
<ScArrow :x1="160" :y1="155" :x2="360" :y2="155" color="#fb7185" :width="2.4" flow />
<ScArrow :x1="560" :y1="155" :x2="760" :y2="155" color="#fb7185" :width="2.4" flow />
</g>
<g v-click="3">
<rect x="60" y="230" width="800" height="55" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="460" y="255" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px">Bandwidth · latency · capacity · monitoring · abuse protection</text>
<text x="460" y="274" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">Prefer UDP; TCP/TLS fallback for restrictive networks — still not “always works”</text>
</g>
</svg>
<!--
<div dir="rtl">

وقتی مسیر مستقیم مسدودِه، آلیس و باب ممکنه از سرور ⁨TURN⁩ استفاده کنن و رسانه برای همون تماس از مسیر رله بگذره. یعنی هزینه‌ی پهنای باند بالاتر، تأخیر بیشتر، نیاز به ظرفیت، پایش، و محافظت در برابر سوءاستفاده.

معمولاً اول ⁨UDP⁩ رو ترجیح می‌دید و برای شبکه‌های محدود به ⁨TCP⁩ یا ⁨TLS⁩ عقب‌نشینی می‌کنید. ولی این رو «همیشه موفق» توصیف نکنید. ⁨TURN⁩ یه ⁨Fallback⁩ه، نه تضمین جهانی اتصال.

</div>
-->

---
layout: default
class: sc
section: API
---

<div class="sc-kicker">API · Browser Sequence</div>

# Browser API Flow

<div class="sc-lead">High-level sequence from capture to remote playback — plus real app edge cases.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="20" y="30" width="170" height="52" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="105" y="62" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="700">getUserMedia()</text>
</g>
<g class="sc-in" style="--d:.12s">
<ScArrow :x1="190" :y1="56" :x2="220" :y2="56" color="#93a6bd" :width="2" />
<rect x="230" y="30" width="190" height="52" rx="10" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
<text x="325" y="62" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">RTCPeerConnection</text>
</g>
<g class="sc-in" style="--d:.18s">
<ScArrow :x1="420" :y1="56" :x2="450" :y2="56" color="#93a6bd" :width="2" />
<rect x="460" y="30" width="140" height="52" rx="10" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
<text x="530" y="62" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">add tracks</text>
</g>
<g class="sc-in" style="--d:.24s">
<ScArrow :x1="600" :y1="56" :x2="630" :y2="56" color="#93a6bd" :width="2" />
<rect x="640" y="30" width="250" height="52" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
<text x="765" y="62" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">offer / answer + signaling</text>
</g>
<g class="sc-in" style="--d:.32s">
<rect x="120" y="110" width="300" height="52" rx="10" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
<text x="270" y="142" text-anchor="middle" fill="#c7d2fe" style="font-size: 12px" font-weight="700">exchange ICE candidates</text>
<rect x="480" y="110" width="300" height="52" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
<text x="630" y="142" text-anchor="middle" fill="#99f6e4" style="font-size: 12px" font-weight="700">render remote tracks</text>
</g>
<g v-click class="sc-in" style="--d:.4s">
<rect x="60" y="190" width="800" height="90" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="460" y="225" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-weight="650">Also handle: simultaneous calls · device changes · permissions</text>
<text x="460" y="252" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">reconnects · refreshes · join-order state — not just the happy path</text>
</g>
</svg>
<!--
<div dir="rtl">

توی سطح ⁨API⁩ مرورگر، ترتیب کلی اینه. ⁨getUserMedia()⁩ برای دسترسی به دوربین و می‌کروفون، ساخت ⁨RTCPeerConnection⁩، افزودن ⁨Track⁩ها، ساخت ⁨Offer⁩ یا ⁨Answer⁩، فرستادن ⁨SDP⁩ از مسیر ⁨Signaling⁩، مبادله‌ی ⁨ICE Candidate⁩ها، و نمایش ⁨Track⁩های راه دور.

نمونه‌ی کامل جاوااسکریپت رو این‌جا بازسازی نمی‌کنیم. منبع درس فقط یه ⁨Placeholder⁩ داره. مهم‌تر از کد مسیر خوش‌شانس اینه که تماس هم‌زمان، تغییر دستگاه، مجوزها، وصل مجدد، تازه‌سازی صفحه، و وضعیت ترتیب پیوستن رو هم توی محصول هندل کنید.

</div>
-->

---
layout: default
class: sc
section: Transport
---

<div class="sc-kicker">Transport · Live Media Stack</div>

# Media Transport and Quality

<div class="sc-lead">UDP is preferred for live media; the stack adds sequencing, feedback, and encryption.</div>

<div class="sc-grid-3 mt-1" style="gap: 0.4rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.45rem 0.55rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.55rem">UDP preference</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem; line-height: 1.35">Low delay for live media · TURN over TCP/TLS can help reachability at a latency/quality cost</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.45rem 0.55rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.55rem">RTP / RTCP</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem; line-height: 1.35">RTP: sequence, timestamps, payload types · RTCP: quality feedback</div>
</div>
<div class="sc-card sc-in" style="--d:.2s; padding: 0.45rem 0.55rem; border-color: rgba(165,180,252,0.4)">
<div class="sc-chip" style="font-size: 0.55rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">SRTP / DTLS</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem; line-height: 1.35">SRTP encrypts media · DTLS establishes keys</div>
</div>
</div>

<svg viewBox="0 0 920 160" class="sc-svg mt-2 sc-in" style="--d:.28s">
<rect x="60" y="20" width="800" height="120" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="200" y="70" text-anchor="middle" fill="#e9d5ff" style="font-size: 14px" font-weight="800">SCTP</text>
<text x="200" y="98" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">data channels</text>
<line x1="320" y1="40" x2="320" y2="120" stroke="#2a3f5c" />
<text x="560" y="70" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Encrypted media path</text>
<text x="560" y="98" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">RTP over SRTP · keys via DTLS · quality via RTCP</text>
</svg>
<!--
<div dir="rtl">

⁨WebRTC⁩ برای رسانه‌ی زنده معمولاً ⁨UDP⁩ رو ترجیح می‌ده چون تأخیر کمتر می‌خواد. ⁨TURN⁩ روی ⁨TCP⁩ یا ⁨TLS⁩ می‌تونه دسترسی‌پذیری رو توی شبکه‌های محدود بهتر کنه، با هزینه‌ی تأخیر و کیفیت.

⁨RTP⁩ شماره‌ی توالی، ⁨Timestamp⁩ و نوع ⁨Payload⁩ می‌اره. ⁨RTCP⁩ بازخورد کیفیت می‌ده. رسانه با ⁨SRTP⁩ رمز می‌شه و کلید‌ها با ⁨DTLS⁩ برقرار می‌شن. برای کانال‌های داده، ⁨SCTP⁩ وارد می‌شه. این پشته‌ی انتقاله، نه وعده‌ی کیفیت ثابت توی همه‌ی شبکه‌ها.

</div>
-->

---
layout: default
class: sc
section: Codecs
---

<div class="sc-kicker">Codecs · Data Channels</div>

# Codecs and Data Channels

<div class="sc-lead">Codec choice depends on support and hardware — data channels add flexible delivery modes.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.5rem 0.7rem; border-color: rgba(244,193,74,0.4)">
<div class="sc-chip gold" style="font-size: 0.58rem">Audio / Video codecs</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.4">
Audio: Opus · G.711<br>
Video: VP8 · H.264 · VP9 · AV1<br>
<span style="color:#93a6bd">Choice driven by browser support, hardware acceleration, CPU, recording, and media-server capabilities — not a fixed ranking</span>
</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.5rem 0.7rem; border-color: rgba(216,180,254,0.45)">
<div class="sc-chip" style="font-size: 0.58rem; border-color: rgba(216,180,254,0.5); color: #e9d5ff">RTCDataChannel</div>
<div class="sc-card-sub mt-2" style="font-size: 0.76rem; line-height: 1.4">
Reliable + ordered<br>
Reliable + unordered<br>
Partially reliable<br>
Unreliable + unordered
</div>
</div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.26s; padding: 0.5rem 0.85rem; border-color: rgba(94,234,212,0.4); text-align: center">
<div style="font-size: 0.84rem; color: #99f6e4; font-weight: 650">Data channels ride the WebRTC connection for app messages without inventing a second media path</div>
</div>
<!--
<div dir="rtl">

برای صوت معمولاً از ⁨Opus⁩ و ⁨G.711⁩ اسم برده می‌شه. برای ویدیو ⁨VP8⁩، ⁨H.264⁩، ⁨VP9⁩ و ⁨AV1⁩. رتبه‌ی مطلق نمی‌ذاریم. پشتیبانی مرورگر، شتاب‌دهی سخت‌افزاری، ⁨CPU⁩، ضبط، و توانمندی سرور رسانه روی انتخاب اثر می‌ذاره.

⁨RTCDataChannel⁩ کانال داده روی همون اتصال ⁨WebRTC⁩ه. با حالت‌های قابل اعتماد و مرتب، قابل اعتماد و نامرتب، نیمه‌قابل‌اعتماد، و غیرقابل اعتماد و نامرتب. برای پیام‌های اپلیکیشن می‌تونه مسیر رسانه‌ی دوم اختراع نکنه. ولی باز هم طراحی پروتکل اپ با توئه.

</div>
-->

---
layout: default
class: sc
section: Mesh
---

<div class="sc-kicker">Group Calls · Mesh Limits</div>

# Why Mesh Does Not Scale

<div class="sc-lead">Every participant sends to every other — upload and download grow with room size.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<circle cx="460" cy="140" r="28" fill="rgba(125,211,252,0.15)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="460" y="145" text-anchor="middle" fill="#bae6fd" style="font-size: 12px" font-weight="800">You</text>
<circle cx="220" cy="60" r="22" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
<text x="220" y="65" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="700">P2</text>
<circle cx="700" cy="60" r="22" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
<text x="700" y="65" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="700">P3</text>
<circle cx="180" cy="200" r="22" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
<text x="180" y="205" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="700">P4</text>
<circle cx="740" cy="200" r="22" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
<text x="740" y="205" text-anchor="middle" fill="#bae6fd" style="font-size: 11px" font-weight="700">P5</text>
<ScArrow :x1="438" :y1="120" :x2="240" :y2="75" color="#5eead4" :width="1.6" flow />
<ScArrow :x1="482" :y1="120" :x2="680" :y2="75" color="#5eead4" :width="1.6" flow />
<ScArrow :x1="438" :y1="155" :x2="200" :y2="185" color="#5eead4" :width="1.6" flow />
<ScArrow :x1="482" :y1="155" :x2="720" :y2="185" color="#5eead4" :width="1.6" flow />
<ScArrow :x1="240" :y1="75" :x2="680" :y2="75" color="#fb7185" :width="1.2" />
<ScArrow :x1="200" :y1="185" :x2="720" :y2="185" color="#fb7185" :width="1.2" />
<ScArrow :x1="240" :y1="75" :x2="200" :y2="185" color="#fb7185" :width="1.2" />
<ScArrow :x1="680" :y1="75" :x2="720" :y2="185" color="#fb7185" :width="1.2" />
</g>
<g v-click class="sc-in" style="--d:.22s">
<rect x="100" y="245" width="720" height="44" rx="10" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
<text x="460" y="273" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="650">10 participants → each may upload 9 video copies · fit for 1:1 or tiny rooms</text>
</g>
</svg>
<!--
<div dir="rtl">

توی ⁨Mesh⁩ هر شرکت‌کننده به همه‌ی بقیه می‌فرسته. پس آپلود و دانلود با اندازه‌ی اتاق رشد می‌کنه. مثال منبع درس: توی اتاقی با ۱۰ نفر، هر شرکت‌کننده ممکنه لازم باشه ۹ کپی ویدیو آپلود کنه.

برای همین ⁨Mesh⁩ رو برای تماس یک‌به‌یک یا اتاق‌های خیلی کوچیک با انتظار کیفیت معتدل در نظر بگیرید. نه به‌عنوان معماری پیش‌فرض تماس‌های گروهی بزرگ.

</div>
-->

---
layout: default
class: sc
section: SFU / MCU
---

<div class="sc-kicker">Group Calls · Media Servers</div>

# SFU vs. MCU

<div class="sc-lead">Different trade-offs — SFU is the common general-purpose choice for group calls.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.5rem">
<div class="sc-card good sc-in" style="--d:.08s; padding: 0.5rem 0.7rem" v-click>
<div class="sc-chip good" style="font-size: 0.58rem">SFU</div>
<div class="sc-card-title mt-1" style="font-size: 0.9rem; color: #a7f3d0">Selective Forwarding</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem; line-height: 1.4">
Receives and forwards selected streams<br>
Does not generally decode and re-encode every frame<br>
Common general-purpose trade-off for group calls
</div>
<svg viewBox="0 0 400 70" class="sc-svg mt-1">
<circle cx="40" cy="35" r="14" fill="rgba(125,211,252,0.15)" stroke="#7dd3fc" />
<circle cx="100" cy="35" r="14" fill="rgba(125,211,252,0.15)" stroke="#7dd3fc" />
<rect x="160" y="18" width="80" height="34" rx="8" fill="rgba(52,211,153,0.15)" stroke="#34d399" />
<text x="200" y="40" text-anchor="middle" fill="#a7f3d0" style="font-size: 11px" font-weight="700">SFU</text>
<circle cx="300" cy="35" r="14" fill="rgba(125,211,252,0.15)" stroke="#7dd3fc" />
<circle cx="360" cy="35" r="14" fill="rgba(125,211,252,0.15)" stroke="#7dd3fc" />
<ScArrow :x1="54" :y1="35" :x2="160" :y2="35" color="#34d399" :width="1.8" />
<ScArrow :x1="114" :y1="35" :x2="160" :y2="35" color="#34d399" :width="1.8" />
<ScArrow :x1="240" :y1="35" :x2="286" :y2="35" color="#34d399" :width="1.8" />
<ScArrow :x1="240" :y1="35" :x2="346" :y2="35" color="#34d399" :width="1.8" />
</svg>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 0.5rem 0.7rem; border-color: rgba(216,180,254,0.45)" v-click>
<div class="sc-chip" style="font-size: 0.58rem; border-color: rgba(216,180,254,0.5); color: #e9d5ff">MCU</div>
<div class="sc-card-title mt-1" style="font-size: 0.9rem; color: #e9d5ff">Multipoint Control</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem; line-height: 1.4">
Decodes, mixes, re-encodes into a combined stream<br>
Can simplify clients and reduce download bandwidth<br>
More server CPU &amp; latency · less layout flexibility
</div>
<svg viewBox="0 0 400 70" class="sc-svg mt-1">
<circle cx="40" cy="35" r="14" fill="rgba(125,211,252,0.15)" stroke="#7dd3fc" />
<circle cx="100" cy="35" r="14" fill="rgba(125,211,252,0.15)" stroke="#7dd3fc" />
<rect x="160" y="18" width="80" height="34" rx="8" fill="rgba(216,180,254,0.15)" stroke="#d8b4fe" />
<text x="200" y="40" text-anchor="middle" fill="#e9d5ff" style="font-size: 11px" font-weight="700">MCU</text>
<circle cx="330" cy="35" r="18" fill="rgba(125,211,252,0.15)" stroke="#7dd3fc" />
<ScArrow :x1="54" :y1="35" :x2="160" :y2="35" color="#d8b4fe" :width="1.8" />
<ScArrow :x1="114" :y1="35" :x2="160" :y2="35" color="#d8b4fe" :width="1.8" />
<ScArrow :x1="240" :y1="35" :x2="312" :y2="35" color="#d8b4fe" :width="2.2" />
</svg>
</div>
</div>
<!--
<div dir="rtl">

⁨SFU⁩ جریان‌ها رو دریافت می‌کنه و جریان‌های انتخاب‌شده رو ⁨Forward⁩ می‌کنه. معمولاً هر فریم رو دیکد و دوباره اینکد نمی‌کنه. برای تماس گروهی، این بده‌بستان عمومی رایجه.

⁨MCU⁩ دیکد می‌کنه، مخلوط می‌کنه، و یه جریان ترکیبی دوباره اینکد می‌کنه. کلاینت‌ها ساده‌تر می‌شن و پهنای باند دانلود کلاینت می‌تونه کمتر بشه، ولی ⁨CPU⁩ سرور و تأخیر بیشتر می‌شه و انعطاف چیدمان کم می‌شه. ⁨Mesh⁩، ⁨SFU⁩ و ⁨MCU⁩ بده‌بستان‌های متفاوت دارن. ادعای معماری فراتر از منبع درس اضافه نمی‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Streaming
---

<div class="sc-kicker">Quality · Broadcast</div>

# Simulcast, SVC, and Live Streaming

<div class="sc-lead">Layered sending for adaptive receivers — and when HLS/DASH fit better than WebRTC.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.5rem 0.7rem; border-color: rgba(94,234,212,0.4)" v-click>
<div class="sc-chip teal" style="font-size: 0.58rem">Simulcast</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem; line-height: 1.4">Multiple encoded quality layers as separate streams</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.5rem 0.7rem; border-color: rgba(244,193,74,0.4)" v-click>
<div class="sc-chip gold" style="font-size: 0.58rem">SVC</div>
<div class="sc-card-sub mt-1" style="font-size: 0.76rem; line-height: 1.4">Multiple layers within one encoded stream</div>
</div>
</div>

<div class="sc-grid-2 mt-1" style="gap: 0.45rem">
<div class="sc-card good sc-in" style="--d:.22s; padding: 0.5rem 0.7rem" v-click>
<div class="sc-chip good" style="font-size: 0.58rem">WebRTC</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem; line-height: 1.35">Interactive, low-latency experiences</div>
</div>
<div class="sc-card sc-in" style="--d:.28s; padding: 0.5rem 0.7rem; border-color: rgba(165,180,252,0.45)" v-click>
<div class="sc-chip" style="font-size: 0.58rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">HLS / DASH</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem; line-height: 1.35">Large passive broadcasts · CDN-friendly delivery</div>
</div>
</div>

<div class="sc-card sc-in mt-1" style="--d:.36s; padding: 0.45rem 0.85rem; border-color: rgba(216,180,254,0.4); text-align: center">
<div style="font-size: 0.8rem; color: #e9d5ff; font-weight: 600">Test codec/browser/device/media-server support · hybrid designs are common</div>
</div>
<!--
<div dir="rtl">

⁨Simulcast⁩ چند لایه‌ی کیفیت اینکدشده رو به‌صورت جریان‌های جدا می‌فرسته. ⁨SVC⁩ چند لایه رو داخل یه جریان نگه می‌داره. هر دو بده‌بستان دارن و باید پشتیبانی ⁨Codec⁩، مرورگر، دستگاه و سرور رسانه رو تست کنید. نه این‌که فرض کنید همه‌جا یکسان کار می‌کنه.

⁨WebRTC⁩ برای تجربه‌های تعاملی کم‌تأخیر مناسب‌تره. ⁨HLS⁩ و ⁨DASH⁩ برای پخش‌های بزرگ و غیرفعال و تحویل دوست‌دار ⁨CDN⁩. طراحی‌های ترکیبی هم رایج‌ان. تعامل با ⁨WebRTC⁩، پخش وسیع با ⁨HLS⁩ و ⁨DASH⁩.

</div>
-->

---
layout: default
class: sc
section: Security
---

<div class="sc-kicker">Security · Operations</div>

# Security and Operations

<div class="sc-lead">Encrypted media is built in — application security and observability are still yours.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.4rem">
<div class="sc-card good sc-in" style="--d:.08s; padding: 0.45rem 0.65rem" v-click>
<div class="sc-chip good" style="font-size: 0.55rem">Built-in / browser</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem; line-height: 1.35">Encrypted media · browser media permissions · HTTPS context expectations</div>
</div>
<div class="sc-card sc-in" style="--d:.14s; padding: 0.45rem 0.65rem; border-color: rgba(251,113,133,0.4)" v-click>
<div class="sc-chip bad" style="font-size: 0.55rem">Application responsibility</div>
<div class="sc-card-sub mt-1" style="font-size: 0.72rem; line-height: 1.35">Login · room permissions · short-lived TURN credentials · abuse prevention · rate limits · moderation · recording consent · privacy</div>
</div>
</div>

<svg viewBox="0 0 920 140" class="sc-svg mt-1 sc-in" style="--d:.24s">
<rect x="30" y="10" width="860" height="120" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
<text x="460" y="38" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">Key metrics</text>
<text x="460" y="64" text-anchor="middle" fill="#d5e0ee" style="font-size: 11px">setup success · time to first media · ICE states · TURN usage · candidate type/region</text>
<text x="460" y="88" text-anchor="middle" fill="#d5e0ee" style="font-size: 11px">packet loss · jitter · RTT · bitrate · frame rate/resolution · audio level · reconnects · interruptions</text>
<text x="460" y="112" text-anchor="middle" fill="#93a6bd" style="font-size: 11px">Use getStats() plus product-level metrics</text>
</svg>
<!--
<div dir="rtl">

رسانه‌ی ⁨WebRTC⁩ رمزنگاری‌شده‌ست، ولی امنیت اپلیکیشن همچنان مسئولیت محصوله. مرورگر مجوز رسانه می‌خواد و انتظار ⁨HTTPS⁩ مطرحه. شما باید ورود، مجوز اتاق، اعتبارنامه‌ی کوتاه‌عمر ⁨TURN⁩، جلوگیری از سوءاستفاده، محدودیت نرخ، مدیریت محتوا، رضایت ضبط، و حریم خصوصی رو طراحی کنید.

برای عملیات، موفقیت راه‌اندازی، زمان تا اولین رسانه، وضعیت‌های ⁨ICE⁩، مصرف ⁨TURN⁩، نوع و منطقه‌ی ⁨Candidate⁩، از دست رفتن بسته، ⁨Jitter⁩، ⁨RTT⁩، بیت‌ریت، نرخ فریم و وضوح، سطح صوت، وصل مجدد‌ها و قطعی‌ها رو دنبال کنید. ⁨getStats()⁩ به‌همراه متریک‌های سطح محصول ابزار کارته.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Decision · When to Use</div>

# When to Use WebRTC

<div class="sc-lead">Choose it when low-latency media or peer data is worth the operational complexity.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.4rem">
<div class="sc-card good sc-in" style="--d:.08s; padding: 0.45rem 0.65rem">
<div class="sc-chip good" style="font-size: 0.55rem">Good fit</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem; line-height: 1.35">
Audio/video calls · screen sharing<br>
Interactive live sessions<br>
Browser-based remote support<br>
Low-latency peer-to-peer data
</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.45rem 0.65rem; border-color: rgba(165,180,252,0.45)">
<div class="sc-chip" style="font-size: 0.55rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">Often simpler elsewhere</div>
<div class="sc-card-sub mt-1" style="font-size: 0.74rem; line-height: 1.35">
HTTP for request/response<br>
SSE for server→client streams<br>
WebSockets for bidirectional messaging<br>
HLS/DASH for large passive video
</div>
</div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.28s; padding: 0.55rem 0.85rem; border-color: rgba(94,234,212,0.45); text-align: center">
<div style="font-size: 0.86rem; color: #99f6e4; font-weight: 700; line-height: 1.4">
Key question: does the product need WebRTC’s low latency and media capabilities enough to justify its operational complexity?
</div>
</div>
<!--
<div dir="rtl">

⁨WebRTC⁩ کجا می‌شینه؟ تماس صوت و ویدیو، اشتراک صفحه، جلسه‌های زنده‌ی تعاملی، پشتیبانی از راه دور مبتنی بر مرورگر، و داده‌ی ⁨Peer-to-Peer⁩ کم‌تأخیر. در مقابل، ⁨HTTP⁩ برای درخواست و پاسخ، ⁨SSE⁩ برای جریان سرور به کلاینت، ⁨WebSocket⁩ برای پیام‌رسانی دوطرفه، و ⁨HLS⁩ و ⁨DASH⁩ برای ویدیوی بزرگ و غیرفعال اغلب ساده‌تر یا مناسب‌ترن.

سؤال کلیدی منبع درس اینه. آیا محصول به تأخیر کم و قابلیت‌های رسانه‌ی ⁨WebRTC⁩ اون‌قدر نیاز داره که پیچیدگی عملیاتی‌ش رو توجیه کنه؟ اگه جواب بله باشه، با آگاهی از ⁨Signaling⁩، ⁨ICE⁩، ⁨TURN⁩ و معماری گروهی جلو برید. مرسی که تا آخر همراه بودید.

</div>
-->
