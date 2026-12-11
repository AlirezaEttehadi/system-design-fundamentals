---
theme: default
title: Heartbeats
info: |
  Heartbeats — System Design Fundamentals, Session 97.
  A Persian-narrated educational video covering how heartbeats detect failures,
  push vs. pull models, interval and timeout trade-offs, why silence is not death,
  the suspect/recovering lifecycle, central vs. all-to-all vs. gossip scaling,
  payload design, background-thread illusions (Kafka and Kubernetes), jitter,
  and how false failovers connect to split-brain prevention.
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
  ogTitle: Heartbeats
  ogDescription: Detecting Failures Without Raising False Alarms
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 97</div>
<h1 style="font-size: 2.75rem; line-height: 1.05">Heartbeats</h1>
<div class="mt-4 text-xl muted leading-snug">Detecting Failures Without<br>Raising False Alarms</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.08s">
    <ScGlyph kind="worker" :x="70" :y="90" :scale="0.55" label="Node A" :labelSize="11" state="ok" />
    <ScGlyph kind="worker" :x="70" :y="200" :scale="0.55" label="Node B" :labelSize="11" state="ok" />
    <ScGlyph kind="app" :x="360" :y="145" :scale="0.62" label="Monitor" :labelSize="12" state="normal" />
  </g>
  <!-- steady pulses from A -->
  <g class="sc-in" style="--d:.22s">
    <circle cx="145" cy="90" r="5" fill="#34d399" opacity="0.95" />
    <circle cx="185" cy="90" r="5" fill="#34d399" opacity="0.7" />
    <circle cx="225" cy="90" r="5" fill="#34d399" opacity="0.45" />
    <circle cx="265" cy="90" r="5" fill="#34d399" opacity="0.25" />
    <ScArrow :x1="110" :y1="90" :x2="320" :y2="130" color="#34d399" :width="2" />
    <text x="200" y="72" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">steady pulse</text>
  </g>
  <!-- interrupted from B -->
  <g class="sc-in" style="--d:.36s">
    <circle cx="145" cy="200" r="5" fill="#f4c14a" opacity="0.8" />
    <circle cx="185" cy="200" r="5" fill="#f4c14a" opacity="0.45" />
    <line x1="220" y1="188" x2="250" y2="212" stroke="#fb7185" stroke-width="2.4" />
    <line x1="220" y1="212" x2="250" y2="188" stroke="#fb7185" stroke-width="2.4" />
    <text x="285" y="204" fill="#fda4af" style="font-size:11px" font-weight="700">interrupted</text>
    <text x="285" y="222" fill="#93a6bd" style="font-size:10px">silence ≠ death?</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام، خوش اومدید به جلسه‌ی نود و هفتم از System Design Fundamentals. امروز می‌خوایم راجع به Heartbeats حرف بزنیم. نبض‌های کوچیکی که نودها می‌فرستن تا بگن هنوز زنده‌ان. و چالشی که پشتش پنهانه.

توی سیستم‌های توزیع‌شده، سکوتِ یه نود می‌تونه معنی‌های خیلی متفاوتی داشته باشه. crash واقعی، بسته‌ی گم‌شده، توقف GC، یا حتی مکث VM توسط hypervisor. سؤال پایه‌ای اینه: آیا اخیراً به اندازه‌ی کافی از این نود خبر شنیدیم که هنوز بهش اعتماد کنیم؟

توی حدود دوازده تا پونزده دقیقه‌ی بعدی، مکانیزم heartbeat، مدل‌های Push و Pull، تنظیم interval و timeout، حالت Suspect، مقیاس‌پذیری با gossip، و ارتباط با پیشگیری از split-brain رو مرور می‌کنیم. بذارید از تعریف دقیق شروع کنیم.

</div>
-->

---
layout: default
class: sc
section: Definition
---

<div class="sc-kicker">Definition</div>

# What Is a Heartbeat?

<div class="sc-lead">A small message sent at regular intervals — answering: <b>Have I heard from this node recently enough to keep trusting it?</b></div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <ScGlyph kind="worker" :x="90" :y="130" :scale="0.7" label="Node" :labelSize="13" state="ok" />
  </g>
  <g class="sc-in" style="--d:.16s">
    <circle cx="220" cy="100" r="14" fill="rgba(52,211,153,0.2)" stroke="#34d399" stroke-width="1.6" />
    <text x="220" y="105" text-anchor="middle" fill="#a7f3d0" style="font-size:10px" font-weight="700">t=1s</text>
    <circle cx="320" cy="100" r="14" fill="rgba(52,211,153,0.2)" stroke="#34d399" stroke-width="1.6" />
    <text x="320" y="105" text-anchor="middle" fill="#a7f3d0" style="font-size:10px" font-weight="700">t=2s</text>
    <circle cx="420" cy="100" r="14" fill="rgba(52,211,153,0.2)" stroke="#34d399" stroke-width="1.6" />
    <text x="420" y="105" text-anchor="middle" fill="#a7f3d0" style="font-size:10px" font-weight="700">t=3s</text>
    <ScArrow :x1="140" :y1="120" :x2="500" :y2="120" color="#34d399" :width="2.2" />
    <text x="320" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">periodic pulse messages</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="560" y="50" width="320" height="170" rx="16" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="720" y="88" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Coordinator</text>
    <text x="720" y="130" text-anchor="middle" fill="#5eead4" style="font-size:14px" class="sc-mono">last_seen = now</text>
    <text x="720" y="168" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">Baseline of continuous trust</text>
    <text x="720" y="196" text-anchor="middle" fill="#93a6bd" style="font-size:11px">lightweight · regular · expected</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

Heartbeat یه پیام کوچیکه که نود توی فاصله‌های منظم می‌فرسته تا نشون بده هنوز در حال اجراست. سیستم‌های توزیع‌شده ازش استفاده می‌کنن تا نودهای شکست‌خورده رو تشخیص بدن. و بعد کار رو قطع کنن، تسک‌ها رو دوباره تخصیص بدن، یا به اپراتور هشدار بدن.

مفهوم ساده‌ست. گیرنده‌ی heartbeat برای هر نود یه last_seen نگه می‌داره. تا وقتی پیام‌ها مرتب برسن، اعتماد برقرار می‌مونه. سؤال اصلی این نیست که «آیا نود قطعاً زنده‌ست؟». سؤال اینه: «آیا اخیراً به اندازه‌ی کافی از این نود شنیدم که هنوز بهش اعتماد کنم؟»

این یه بررسی سبک‌وزنه. هدفش ساختن یه خط پایه‌ی پیوسته‌ی اعتماد بین فرایندهای توزیع‌شده‌ست. اثبات قطعی سلامت کامل سیستم نیست.

</div>
-->

---
layout: default
class: sc
section: Detection
---

<div class="sc-kicker">Mechanism</div>

# How Failure Detection Works

<div class="sc-lead">Track <code>last_seen</code>. If silent longer than the timeout → mark failed.</div>

<table class="sc-table mt-2">
  <thead>
    <tr>
      <th style="width:22%">Worker</th>
      <th style="width:28%">Last seen</th>
      <th style="width:25%">Timeout</th>
      <th>Status</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Worker 1</td>
      <td class="up">0.5s ago</td>
      <td>3s</td>
      <td class="up">Healthy</td>
    </tr>
    <tr>
      <td>Worker 2</td>
      <td class="up">800ms ago</td>
      <td>3s</td>
      <td class="up">Healthy</td>
    </tr>
    <tr>
      <td>Worker 3</td>
      <td class="out">5s ago</td>
      <td>3s</td>
      <td class="out">Failed</td>
    </tr>
  </tbody>
</table>

<svg viewBox="0 0 920 120" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.1s">
    <line x1="40" y1="55" x2="880" y2="55" stroke="#2a3f5c" stroke-width="2" />
    <text x="40" y="30" fill="#93a6bd" style="font-size:11px">now − last_seen</text>
    <rect x="40" y="42" width="220" height="26" rx="6" fill="rgba(52,211,153,0.25)" />
    <text x="150" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="700">W1 · 0.5s</text>
    <rect x="40" y="42" width="280" height="26" rx="6" fill="rgba(52,211,153,0.12)" />
    <text x="260" y="90" text-anchor="middle" fill="#a7f3d0" style="font-size:11px">W2 · 800ms</text>
    <line x1="400" y1="20" x2="400" y2="95" stroke="#f4c14a" stroke-width="2" stroke-dasharray="5 4" />
    <text x="400" y="14" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">timeout = 3s</text>
    <rect x="40" y="42" width="620" height="26" rx="6" fill="rgba(251,113,133,0.2)" opacity="0.9" />
    <text x="560" y="60" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">W3 · 5s → crossed threshold</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

منطق تشخیص خیلی سرراسته. مانیتور برای هر ورکر زمان آخرین heartbeat رو نگه می‌داره. توی هر لحظه حساب می‌کنه: now − last_seen. اگه این فاصله از timeout بیشتر بشه، نود رو شکست‌خورده علامت می‌زنه.

توی مثال منبع: ورکر یک نیم‌ثانیه پیش دیده شده و سالمه. ورکر دو هشتصد میلی‌ثانیه پیش. ولی ورکر سه پنج ثانیه سکوت کرده در حالی که timeout سه ثانیه‌ست. پس از آستانه رد شده و Failed اعلام می‌شه. بعد از این تصمیم، سیستم کار جدید بهش نمی‌فرسته، تسک‌ها رو دوباره تخصیص می‌ده، یا به اپراتور هشدار می‌ده.

نکته‌ی مهم: این فقط یه محاسبه‌ی زمانیه. هنوز نمی‌دونیم چرا سکوت رخ داده.

</div>
-->

---
layout: default
class: sc
section: Push / Pull
---

<div class="sc-kicker">Architecture</div>

# Push vs. Pull Architecture

<div class="sc-lead"><b>Push:</b> node sends, monitor listens · <b>Pull:</b> monitor pings / probes the node.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="16" width="420" height="240" rx="16" fill="rgba(52,211,153,0.08)" stroke="#34d399" />
    <text x="230" y="48" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">PUSH MODEL</text>
    <ScGlyph kind="worker" :x="90" :y="120" :scale="0.48" label="W1" :labelSize="10" state="ok" />
    <ScGlyph kind="worker" :x="90" :y="200" :scale="0.48" label="W2" :labelSize="10" state="ok" />
    <ScGlyph kind="app" :x="320" :y="160" :scale="0.58" label="Coordinator" :labelSize="11" state="normal" />
    <ScArrow :x1="130" :y1="120" :x2="280" :y2="145" color="#34d399" :width="2" />
    <ScArrow :x1="130" :y1="190" :x2="280" :y2="170" color="#34d399" :width="2" />
    <text x="230" y="240" text-anchor="middle" fill="#93a6bd" style="font-size:11px">workers report · monitor listens</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="480" y="16" width="420" height="240" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
    <text x="690" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">PULL MODEL</text>
    <ScGlyph kind="lb" :x="580" :y="160" :scale="0.58" label="Load Balancer" :labelSize="10" state="normal" />
    <ScGlyph kind="app" :x="800" :y="110" :scale="0.48" label="/health" :labelSize="10" state="ok" />
    <ScGlyph kind="app" :x="800" :y="210" :scale="0.48" label="/health" :labelSize="10" state="ok" />
    <ScArrow :x1="620" :y1="145" :x2="760" :y2="115" color="#5eead4" :width="2" />
    <ScArrow :x1="620" :y1="175" :x2="760" :y2="200" color="#5eead4" :width="2" />
    <text x="690" y="240" text-anchor="middle" fill="#93a6bd" style="font-size:11px">monitor probes · node responds</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

دو تا معماری اصلی داریم. توی مدل Push، نود خودش دوره‌ای heartbeat می‌فرسته و مانیتور فقط گوش می‌ده. مثال کلاسیک: ورکرها به یه coordinator گزارش می‌دن. ساده‌ست و مانیتور لازم نیست از قبل آدرس همه‌ی نودها رو بدونه.

توی مدل Pull، مانیتور فعالانه ping می‌زنه یا یه endpoint سلامت رو صدا می‌زنه و نود جواب می‌ده. مثال آشنا: health checkهای load balancer. اینجا مانیتور روی زمان‌بندی کنترل داره، ولی باید آدرس نودها رو بدونه.

بعضی سیستم‌ها این دو تا رو ترکیب می‌کنن. Push برای عضویت پویا، Pull برای کنترل پذیرش ترافیک. توی اسلاید بعدی سبک‌سنگین هر کدوم رو دقیق‌تر می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Trade-offs
---

<div class="sc-kicker">Architecture · Trade-offs</div>

# Architectural Trade-offs: Push vs. Pull

<div class="sc-lead">Neither wins universally — pick by discovery needs and who must control timing.</div>

<table class="sc-table mt-2" style="font-size:0.88rem">
  <thead>
    <tr>
      <th style="width:18%"></th>
      <th style="width:41%">Push</th>
      <th>Pull</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Initiator</td>
      <td>Node sends periodically</td>
      <td>Monitor pings / probes</td>
    </tr>
    <tr>
      <td>Addresses</td>
      <td class="up">Monitor need not know all in advance</td>
      <td class="out">Monitor must know addresses</td>
    </tr>
    <tr>
      <td>Timing</td>
      <td>Nodes choose send rate</td>
      <td class="up">Monitor controls timing</td>
    </tr>
    <tr>
      <td>Failure mode</td>
      <td class="out">Monitor is a SPOF — overload looks like failure</td>
      <td class="out">Polling fan-out gets expensive at scale</td>
    </tr>
    <tr>
      <td>Typical use</td>
      <td>Workers → coordinator</td>
      <td>Load balancer health checks</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

نه Push و نه Pull برتری مطلق ندارن. ضعف Push اینه که مانیتور یه single point of failureـه. اگه اشباع یا غیرقابل‌دسترس بشه، نودهای سالم شکست‌خورده به نظر می‌رسن. ضعف Pull هزینه‌ی polling توی کلاستر بزرگه. مانیتور باید همه‌ی آدرس‌ها رو بدونه و مرتب پروب کنه.

سیستم‌ها معمولاً Push رو برای استخرهای پویای ورکر انتخاب می‌کنن، جایی که نودها میان و می‌رن. Pull وقتی مناسبه که مسیریاب ترافیک — مثل load balancer — نیاز به کنترل صریح پذیرش داره: «آیا الان به این نود ترافیک بفرستم؟»

ترکیب دو مدل هم رایجه. عضویت با Push، و تصمیم routing با Pull. انتخاب معماری از همین نیازها شروع می‌شه. از سلیقه‌ی روی کاغذ شروع نمی‌شه.

</div>
-->

---
layout: default
class: sc
section: Knobs
---

<div class="sc-kicker">Configuration</div>

# Interval vs. Timeout: The Twin Knobs

<div class="sc-lead"><b>Interval:</b> how often to send · <b>Timeout:</b> how long to wait · Rule: timeout = several × interval <span class="muted">(e.g. 1s / 5s)</span></div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <line x1="60" y1="120" x2="860" y2="120" stroke="#2a3f5c" stroke-width="2.5" />
    <text x="60" y="40" fill="#93a6bd" style="font-size:12px">Heartbeat interval = 1s</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <circle cx="140" cy="120" r="10" fill="#34d399" />
    <text x="140" y="155" text-anchor="middle" fill="#a7f3d0" style="font-size:11px">HB</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <circle cx="280" cy="120" r="10" fill="#2a3f5c" stroke="#f87171" stroke-width="2" stroke-dasharray="3 2" />
    <text x="280" y="155" text-anchor="middle" fill="#fda4af" style="font-size:11px">miss 1</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <circle cx="420" cy="120" r="10" fill="#2a3f5c" stroke="#f87171" stroke-width="2" stroke-dasharray="3 2" />
    <text x="420" y="155" text-anchor="middle" fill="#fda4af" style="font-size:11px">miss 2</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <circle cx="560" cy="120" r="10" fill="#2a3f5c" stroke="#f87171" stroke-width="2" stroke-dasharray="3 2" />
    <text x="560" y="155" text-anchor="middle" fill="#fda4af" style="font-size:11px">miss 3</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <circle cx="700" cy="120" r="10" fill="#2a3f5c" stroke="#f87171" stroke-width="2" stroke-dasharray="3 2" />
    <text x="700" y="155" text-anchor="middle" fill="#fda4af" style="font-size:11px">miss 4</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <line x1="800" y1="50" x2="800" y2="190" stroke="#fb7185" stroke-width="2.5" />
    <rect x="760" y="70" width="120" height="36" rx="8" fill="rgba(251,113,133,0.18)" stroke="#fb7185" />
    <text x="820" y="93" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">5s timeout</text>
    <text x="460" y="220" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Several misses absorbed before acting — not 1:1 with interval</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

دو تا دکمه‌ی تنظیم داریم. Interval یعنی هر چند وقت یک‌بار نود heartbeat بفرسته. Timeout یعنی گیرنده‌ی مانیتور تا چه مدت بدون شنیدن صبر کنه قبل از اعلام شکست. گاهی به‌صورت آستانه‌ی تعداد heartbeatهای ازدست‌رفته بیان می‌شه.

قانون سرانگشتی منبع اینه. timeout باید چند برابر interval باشه. مثال: فاصله‌ی یک‌ثانیه‌ای و timeout پنج‌ثانیه‌ای. چرا یک‌به‌یک نباشه؟ چون یه بسته‌ی گم‌شده یا تأخیر گذرا نباید فوری آلارم بسازه. با چند برابر کردن، سیستم جیتر شبکه و یه miss تکی رو جذب می‌کنه و بعد وارد تصمیم می‌شه.

توی اسلاید بعدی می‌بینیم هر طرف این تنظیم چه هزینه‌ای داره.

</div>
-->

---
layout: default
class: sc
section: Matrix
---

<div class="sc-kicker">Trade-offs</div>

# The Detection Trade-off Matrix

<div class="sc-lead">No universal config — balance detection urgency against the cost of false alarms.</div>

<table class="sc-table mt-3" style="font-size:0.9rem">
  <thead>
    <tr>
      <th style="width:18%"></th>
      <th class="out" style="width:41%">Shorter</th>
      <th class="up">Longer</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Timeout</b></td>
      <td class="out">Faster detection · more false alarms</td>
      <td class="up">Fewer false alarms · slower detection · work may keep routing to a dead node</td>
    </tr>
    <tr>
      <td><b>Interval</b></td>
      <td class="out">Faster detection · higher CPU &amp; network overhead</td>
      <td class="up">Lower overhead · slower detection</td>
    </tr>
  </tbody>
</table>

<svg viewBox="0 0 920 130" class="sc-svg mt-4">
  <g class="sc-in" style="--d:.1s">
    <rect x="40" y="20" width="260" height="90" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="170" y="55" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Aggressive</text>
    <text x="170" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:12px">flapping · false failovers</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="330" y="20" width="260" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="55" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Balance</text>
    <text x="460" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:12px">urgency vs. false-alarm cost</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="620" y="20" width="260" height="90" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="750" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Relaxed</text>
    <text x="750" y="82" text-anchor="middle" fill="#93a6bd" style="font-size:12px">traffic to a dead node</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

هر دو محور سبک‌سنگین دارن. Timeout کوتاه‌تر تشخیص رو سریع می‌کنه، ولی آلارم کاذب بیشتر می‌سازه. و با آلارم کاذب، failoverهای بی‌مورد و flapping میاد. Timeout بلندتر آلارم کاذب رو کم می‌کنه، ولی تشخیص کند می‌شه و ممکنه کار همچنان به نود مرده بره.

Interval کوتاه‌تر هم تشخیص رو تند می‌کنه، ولی CPU و شبکه‌ی بیشتری مصرف می‌کنه. Interval بلندتر سربار رو کم می‌کنه و تشخیص رو کند می‌کنه.

پیکربندی جهان‌شمول وجود نداره. تعادل به فوریت تشخیص در برابر هزینه‌ی تصمیم غلط بستگی داره. تنظیم تهاجمی سیستم رو عصبی می‌کنه. تنظیم خیلی آرام، ترافیک رو روی جسد می‌فرسته.

</div>
-->

---
layout: default
class: sc
section: Causes
---

<div class="sc-kicker">False Alarms</div>

# Why a Healthy Node Misses Heartbeats

<div class="sc-lead">Silence branches into many causes — <b>only one is an actual crash</b>.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="100" width="180" height="70" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="110" y="142" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Missing HB</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="210" :y1="120" :x2="290" :y2="50" color="#fb7185" :width="1.8" />
    <ScArrow :x1="210" :y1="130" :x2="290" :y2="100" color="#93a6bd" :width="1.8" />
    <ScArrow :x1="210" :y1="140" :x2="290" :y2="150" color="#93a6bd" :width="1.8" />
    <ScArrow :x1="210" :y1="150" :x2="290" :y2="200" color="#93a6bd" :width="1.8" />
    <ScArrow :x1="210" :y1="160" :x2="290" :y2="250" color="#93a6bd" :width="1.8" />
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="300" y="20" width="580" height="42" rx="10" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="320" y="46" fill="#fecaca" style="font-size:13px" font-weight="700">1 · Crashed node  ← actual death</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="300" y="74" width="580" height="42" rx="10" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="320" y="100" fill="#d5e0ee" style="font-size:13px">2 · Dropped / delayed network packet</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="300" y="128" width="580" height="42" rx="10" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="320" y="154" fill="#d5e0ee" style="font-size:13px">3 · Heavy CPU load delaying the heartbeat thread</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="300" y="182" width="580" height="42" rx="10" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="320" y="208" fill="#d5e0ee" style="font-size:13px">4 · Garbage Collection pause freezing the process</text>
  </g>
  <g class="sc-in" style="--d:.42s">
    <rect x="300" y="236" width="580" height="42" rx="10" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="320" y="262" fill="#d5e0ee" style="font-size:13px">5 · VM paused by the host hypervisor</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

درس اصلی این اسلاید: سکوت مساوی مرگ نیست. یه heartbeat گم‌شده می‌تونه از پنج ریشه‌ی خیلی متفاوت بیاد. و فقط یکی از اون‌ها crash واقعی نوده.

بسته ممکنه توی شبکه گم یا دیر بشه. بار سنگین CPU می‌تونه ترد heartbeat رو به تأخیر بندازه. توقف طولانی Garbage Collection فرایند رو موقتاً منجمد می‌کنه. توی محیط ابری، hypervisor می‌تونه VM رو موقتاً مکث کنه. نود از دید مهمان زنده‌ست، ولی از دید مانیتور ناپدید شده.

توی همه‌ی این حالت‌ها نود ممکنه واقعاً سالم مونده باشه. فقط پیام نرسیده یا دیر رسیده. به همین دلیل تشخیص شکست با heartbeat باید با احتیاط طراحی بشه.

</div>
-->

---
layout: default
class: sc
section: Limitation
---

<div class="sc-kicker">Limitation</div>

# The Core Limitation: Inference, Not Fact

<div class="sc-lead">A missing heartbeat tells us we <b>haven't heard</b> from a node — not <b>why</b>. Detection is about <b>suspicion</b>, not certainty.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="30" width="340" height="190" rx="16" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="210" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">WHAT WE OBSERVE</text>
    <text x="210" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="700">Silence</text>
    <text x="210" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:13px">no recent heartbeat</text>
    <text x="210" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:12px">last_seen too old</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="420" y="80" width="80" height="90" rx="12" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="460" y="115" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="800">Uncertainty</text>
    <text x="460" y="138" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="800">Boundary</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="540" y="30" width="340" height="190" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="710" y="70" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">PHYSICAL REALITY</text>
    <text x="710" y="120" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">crashed? · delayed?</text>
    <text x="710" y="150" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">GC? · hypervisor pause?</text>
    <text x="710" y="190" text-anchor="middle" fill="#fda4af" style="font-size:12px" font-weight="700">unknown from silence alone</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

این محدودیت پایه‌ای تشخیص شکسته. یه heartbeat گم‌شده فقط می‌گه از نود چیزی نشنیدیم. نمی‌گه چرا. مرز عدم‌قطعیت بین مشاهده‌ی سکوت و وضعیت فیزیکی واقعی نود قرار داره.

به همین دلیل باید تشخیص شکست رو به‌عنوان مدل سوءظن ببینید، اثبات مرگ نه. سیستم توزیع‌شده وقتی سکوت می‌بینه، باید «مشکوک» بشه. با قطعیت اعلام نکنه نود مرده و فوری پرهزیزه‌ترین مسیر بازیابی رو اجرا کنه.

این بازتعریف، پایه‌ی الگوی Suspect State توی اسلاید بعدیه. اول سوءظن، بعد اقدام سنگین.

</div>
-->

---
layout: default
class: sc
section: Suspect
---

<div class="sc-kicker">Lifecycle</div>

# The Suspect State Pattern

<div class="sc-lead">Four states soften the leap from silence to expensive recovery.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="20" y="80" width="180" height="100" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="110" y="125" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Healthy</text>
    <text x="110" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:11px">heartbeats arriving</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="210" :y1="130" :x2="250" :y2="130" color="#f4c14a" :width="2.4" />
    <text x="230" y="112" text-anchor="middle" fill="#fde68a" style="font-size:10px">few misses</text>
    <rect x="260" y="80" width="180" height="100" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="350" y="120" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Suspect</text>
    <text x="350" y="148" text-anchor="middle" fill="#93a6bd" style="font-size:11px">stop new work</text>
    <text x="350" y="168" text-anchor="middle" fill="#93a6bd" style="font-size:11px">hold off recovery</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="450" :y1="130" :x2="490" :y2="130" color="#fb7185" :width="2.4" />
    <text x="470" y="112" text-anchor="middle" fill="#fda4af" style="font-size:10px">longer timeout</text>
    <rect x="500" y="80" width="180" height="100" rx="14" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="2" />
    <text x="590" y="125" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Failed</text>
    <text x="590" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:11px">begin recovery</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="690" :y1="130" :x2="730" :y2="130" color="#7dd3fc" :width="2.4" />
    <text x="710" y="112" text-anchor="middle" fill="#bae6fd" style="font-size:10px">responds again</text>
    <rect x="740" y="80" width="160" height="100" rx="14" fill="rgba(125,211,252,0.14)" stroke="#7dd3fc" stroke-width="2" />
    <text x="820" y="120" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Recovering</text>
    <text x="820" y="148" text-anchor="middle" fill="#93a6bd" style="font-size:11px">verify · catch up</text>
    <text x="820" y="168" text-anchor="middle" fill="#93a6bd" style="font-size:11px">then Healthy</text>
  </g>
  <g class="sc-in" style="--d:.35s">
    <text x="460" y="240" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Avoids premature failovers during transient glitches</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

الگوی چهارحالته این‌طور کار می‌کنه. Healthy وقتی heartbeatها می‌رسن. بعد از چند miss، وارد Suspect می‌شیم. کار جدید نمی‌فرستیم، ولی هنوز بازیابی پرهزینه رو شروع نمی‌کنیم. اگه سکوت از timeout بلندتر گذشت، Failed می‌شه و بازیابی آغاز می‌شه. وقتی نود دوباره جواب داد، وارد Recovering می‌شه، چک‌ها و catch-up رو اجرا می‌کنه، و بعد دوباره Healthy می‌شه.

حالت میانی Suspect حیاتیه. جلوی failover زودهنگام در برابر اختلال‌های گذرا رو می‌گیره. هزینه رو دو مرحله‌ای می‌کنید. اول ایزوله از کار جدید، بعد اقدام سنگین. این همون جواب عملی به عدم‌قطعیت اسلاید قبله.

</div>
-->

---
layout: default
class: sc
section: Recovering
---

<div class="sc-kicker">Lifecycle · Recovering</div>

# Safe Reintegration: The Recovering State

<div class="sc-lead">A revived node cannot be trusted immediately — verify, catch up, then admit full traffic.</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="40" width="180" height="160" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="120" y="100" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Failed</text>
    <text x="120" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:12px">silent past</text>
    <text x="120" y="158" text-anchor="middle" fill="#93a6bd" style="font-size:12px">longer timeout</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="225" :y1="120" :x2="275" :y2="120" color="#7dd3fc" :width="2.4" />
    <text x="250" y="100" text-anchor="middle" fill="#bae6fd" style="font-size:10px">HB returns</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="290" y="40" width="340" height="160" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="460" y="80" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Recovering</text>
    <text x="460" y="118" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">1 · Verify state</text>
    <text x="460" y="148" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">2 · Catch up backlogs / replication</text>
    <text x="460" y="178" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">3 · Pass readiness checks</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <ScArrow :x1="645" :y1="120" :x2="695" :y2="120" color="#34d399" :width="2.4" />
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="710" y="40" width="180" height="160" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="800" y="110" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Healthy</text>
    <text x="800" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">full traffic</text>
    <text x="800" y="168" text-anchor="middle" fill="#93a6bd" style="font-size:12px">trusted again</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

وقتی نودی که Failed شده دوباره جواب می‌ده، نباید فوری بهش اعتماد کامل کنید. ممکنه عقب‌افتادگی حالت داشته باشه، صف‌های قدیمی، یا داده‌ی ناقص. اعتماد آنی بعد از اتصال مجدد خطرناکه.

توی حالت Recovering، سیستم وضعیت رو تأیید می‌کنه، backlog و تکثیر رو catch up می‌کنه، و چک‌های آمادگی رو اجرا می‌کنه. بعد تازه ترافیک کامل رو برمی‌گردونه. این همون پله بین «دوباره شنیدیم» و «دوباره قابل‌اعتماده».

بدون این مرحله، یه نود نیمه‌آماده می‌تونه فوری زیر بار بره و دوباره مشکل بسازه. یا بدتر، داده‌ی کهنه رو دوباره وارد سیستم کنه.

</div>
-->

---
layout: default
class: sc
section: Scale
---

<div class="sc-kicker">Scaling</div>

# Scaling Heartbeats: Central vs. All-to-All

<div class="sc-lead"><b>Central:</b> O(N) messages, single bottleneck · <b>All-to-All:</b> O(N²) — 1,000 nodes ≈ 1M messages / interval</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="20" y="16" width="420" height="220" rx="16" fill="rgba(52,211,153,0.08)" stroke="#34d399" />
    <text x="230" y="48" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">CENTRAL MONITOR · O(N)</text>
    <ScGlyph kind="app" :x="230" :y="120" :scale="0.55" label="Monitor" :labelSize="11" state="hot" />
    <ScGlyph kind="worker" :x="90" :y="190" :scale="0.38" label="" state="ok" />
    <ScGlyph kind="worker" :x="160" :y="190" :scale="0.38" label="" state="ok" />
    <ScGlyph kind="worker" :x="300" :y="190" :scale="0.38" label="" state="ok" />
    <ScGlyph kind="worker" :x="370" :y="190" :scale="0.38" label="" state="ok" />
    <ScArrow :x1="100" :y1="175" :x2="200" :y2="140" color="#34d399" :width="1.5" />
    <ScArrow :x1="170" :y1="175" :x2="210" :y2="145" color="#34d399" :width="1.5" />
    <ScArrow :x1="300" :y1="175" :x2="250" :y2="145" color="#34d399" :width="1.5" />
    <ScArrow :x1="360" :y1="175" :x2="260" :y2="140" color="#34d399" :width="1.5" />
    <text x="230" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:11px">~1,000 msgs / interval · SPOF + load</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="480" y="16" width="420" height="220" rx="16" fill="rgba(251,113,133,0.08)" stroke="#fb7185" />
    <text x="690" y="48" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">ALL-TO-ALL · O(N²)</text>
    <circle cx="600" cy="110" r="14" fill="rgba(165,180,252,0.4)" stroke="#a5b4fc" />
    <circle cx="780" cy="110" r="14" fill="rgba(165,180,252,0.4)" stroke="#a5b4fc" />
    <circle cx="600" cy="190" r="14" fill="rgba(165,180,252,0.4)" stroke="#a5b4fc" />
    <circle cx="780" cy="190" r="14" fill="rgba(165,180,252,0.4)" stroke="#a5b4fc" />
    <circle cx="690" cy="150" r="14" fill="rgba(165,180,252,0.4)" stroke="#a5b4fc" />
    <line x1="600" y1="110" x2="780" y2="110" stroke="#fb7185" stroke-width="1.2" opacity="0.7" />
    <line x1="600" y1="110" x2="600" y2="190" stroke="#fb7185" stroke-width="1.2" opacity="0.7" />
    <line x1="600" y1="110" x2="780" y2="190" stroke="#fb7185" stroke-width="1.2" opacity="0.7" />
    <line x1="600" y1="110" x2="690" y2="150" stroke="#fb7185" stroke-width="1.2" opacity="0.7" />
    <line x1="780" y1="110" x2="600" y2="190" stroke="#fb7185" stroke-width="1.2" opacity="0.7" />
    <line x1="780" y1="110" x2="780" y2="190" stroke="#fb7185" stroke-width="1.2" opacity="0.7" />
    <line x1="780" y1="110" x2="690" y2="150" stroke="#fb7185" stroke-width="1.2" opacity="0.7" />
    <line x1="600" y1="190" x2="780" y2="190" stroke="#fb7185" stroke-width="1.2" opacity="0.7" />
    <line x1="600" y1="190" x2="690" y2="150" stroke="#fb7185" stroke-width="1.2" opacity="0.7" />
    <line x1="780" y1="190" x2="690" y2="150" stroke="#fb7185" stroke-width="1.2" opacity="0.7" />
    <text x="690" y="220" text-anchor="middle" fill="#fda4af" style="font-size:11px" font-weight="700">1,000 nodes → ~1,000,000 msgs</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

توی مقیاس هزار نود، ریاضی مهم می‌شه. مانیتور مرکزی تقریباً هزار پیام توی هر interval می‌گیره. ساده‌ست، ولی همون یه مانیتور گلوگاه و single point of failureـه و بار سنگینی روی یه نقطه می‌افته.

All-to-all بدتره. هر نود به هر نود دیگه heartbeat می‌فرسته. رشد پیام‌ها O(N²)ـه. برای هزار نود، حدود یه میلیون پیام توی هر بازه. این برای کلاستر بزرگ عملاً مقیاس‌پذیر نیست. شبکه و CPU زیر انفجار پیام می‌ترکن.

پس به رویکرد سوم نیاز داریم: gossip.

</div>
-->

---
layout: default
class: sc
section: Gossip
---

<div class="sc-kicker">Scaling · Gossip</div>

# Scaling with Gossip Protocols

<div class="sc-lead">Decentralized &amp; scalable: increment a counter, exchange tables with a few random peers — information diffuses across rounds.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g v-click class="sc-in" style="--d:.05s">
    <rect x="20" y="20" width="280" height="220" rx="14" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="160" y="50" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Round 0 · Node A</text>
    <text x="50" y="90" fill="#5eead4" style="font-size:12px" class="sc-mono">A: 41</text>
    <text x="50" y="120" fill="#93a6bd" style="font-size:12px" class="sc-mono">B: 37</text>
    <text x="50" y="150" fill="#93a6bd" style="font-size:12px" class="sc-mono">C: 40</text>
    <text x="50" y="180" fill="#93a6bd" style="font-size:12px" class="sc-mono">D: 35</text>
    <text x="160" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:11px">local table</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="320" :y1="130" :x2="370" :y2="130" color="#34d399" :width="2.2" />
    <text x="345" y="112" text-anchor="middle" fill="#a7f3d0" style="font-size:10px">share</text>
    <rect x="390" y="20" width="220" height="220" rx="14" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="500" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Peer B merge</text>
    <text x="420" y="100" fill="#d5e0ee" style="font-size:12px" class="sc-mono">A: 41 ← new</text>
    <text x="420" y="130" fill="#5eead4" style="font-size:12px" class="sc-mono">B: 38</text>
    <text x="420" y="160" fill="#d5e0ee" style="font-size:12px" class="sc-mono">C: 40</text>
    <text x="420" y="190" fill="#d5e0ee" style="font-size:12px" class="sc-mono">D: 36 ← new</text>
    <text x="500" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:11px">few random peers</text>
  </g>
  <g v-click class="sc-in" style="--d:.05s">
    <ScArrow :x1="630" :y1="130" :x2="680" :y2="130" color="#7dd3fc" :width="2.2" />
    <rect x="700" y="20" width="200" height="220" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" />
    <text x="800" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Diffuse</text>
    <text x="800" y="120" text-anchor="middle" fill="#d5e0ee" style="font-size:13px">Across rounds</text>
    <text x="800" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">low msgs / node</text>
    <text x="800" y="190" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">slight view lag</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

توی gossip، هر نود شمارنده‌ی خودش رو افزایش می‌ده، جدولی از شمارنده‌های هم‌تایان نگه می‌داره، و دوره‌ای با چند هم‌تای تصادفی جدول رو رد و بدل می‌کنه. اطلاعات توی چند دور توی کلاستر پخش می‌شه. مثل شایعه‌ای که پخش می‌شه، ولی با ساختار مشخص.

سربار فقط چند پیام برای هر نود توی هر دوره. نه هزار پیام به یه مرکز، و نه یه میلیون پیام همه به همه. بهای این کارایی: نودها ممکنه موقتاً دید کمی متفاوت از زنده‌بودن کلاستر داشته باشن. این واگرایی کوتاه‌مدت، معامله‌ی عمدی مقیاس‌پذیریه.

Gossip تشخیص سلامت رو غیرمتمرکز و مقیاس‌پذیر می‌کنه. بدون انفجار پیام all-to-all و بدون تک‌نقطه‌ی شکست مانیتور مرکزی.

</div>
-->

---
layout: default
class: sc
section: Payload
---

<div class="sc-kicker">Payload</div>

# What a Heartbeat Can Carry

<div class="sc-lead">Beyond liveness: CPU / memory, queue depth, disk capacity, and sequence numbers.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="80" y="20" width="760" height="220" rx="16" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="120" y="55" fill="#f4c14a" style="font-size:13px" font-weight="700" class="sc-mono">{</text>
    <text x="150" y="85" fill="#5eead4" style="font-size:14px" class="sc-mono">"id": "worker-3",</text>
    <text x="150" y="115" fill="#5eead4" style="font-size:14px" class="sc-mono">"seq": 1842,</text>
    <text x="150" y="145" fill="#a7f3d0" style="font-size:14px" class="sc-mono">"cpu_pct": 62,</text>
    <text x="150" y="175" fill="#a7f3d0" style="font-size:14px" class="sc-mono">"queue_len": 17,</text>
    <text x="150" y="205" fill="#a7f3d0" style="font-size:14px" class="sc-mono">"disk_free": "42GB"</text>
    <text x="120" y="230" fill="#f4c14a" style="font-size:13px" font-weight="700" class="sc-mono">}</text>
    <rect x="520" y="70" width="280" height="130" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="660" y="110" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">seq → order / drops</text>
    <text x="660" y="140" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">metrics → scheduling</text>
    <text x="660" y="170" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">&amp; load balancing</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

Heartbeat فقط «زنده هستم» نیست. می‌تونه وضعیت نود رو هم حمل کنه. درصد CPU و حافظه، تعداد تسک‌های منتظر توی صف — که به زمان‌بند کمک می‌کنه load balance کنه — و فضای دیسک آزاد.

Sequence numberهای یکنواخت‌افزاینده هم مهم‌ان. با اون‌ها می‌شه heartbeatهای گم‌شده، تکراری، یا بی‌ترتیب رو تشخیص داد. اگه seq بپره، می‌فهمید چیزی توی مسیر از دست رفته. اگه عقب برگرده، احتمال تکرار یا بی‌ترتیبیه.

این‌طور، پیام زنده‌مانی به ورودی زمان‌بندی و تعادل بار تبدیل می‌شه. به شرطی که سبک بمونه، که موضوع اسلاید بعدیه.

</div>
-->

---
layout: default
class: sc
section: Lean
---

<div class="sc-kicker">Payload · Caution</div>

# Keep Payloads Lean

<div class="sc-lead">Extra bytes scale fast: 1,000 nodes × frequent intervals = significant bandwidth. Send essentials only.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <text x="80" y="40" fill="#93a6bd" style="font-size:12px">Relative bandwidth (schematic)</text>
    <rect x="80" y="60" width="120" height="40" rx="8" fill="rgba(52,211,153,0.35)" />
    <text x="140" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">64 B</text>
    <rect x="80" y="120" width="280" height="40" rx="8" fill="rgba(244,193,74,0.35)" />
    <text x="220" y="145" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">256 B · ×4</text>
    <rect x="80" y="180" width="560" height="40" rx="8" fill="rgba(251,113,133,0.35)" />
    <text x="360" y="205" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">1 KB · ×16 — across 1,000 nodes, every interval</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="680" y="70" width="200" height="140" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="780" y="130" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Essentials</text>
    <text x="780" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:12px">only</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

باید مراقب پر کردن heartbeat با تله‌متری اضافه باشیم. بایت‌های اضافه خیلی زود مقیاس می‌شن. هزار نود ضربدر فاصله‌های پرتکرار، پهنای باند قابل‌توجهی می‌سازه. اگه هر پیام یه کیلوبایت بشه، توی مقیاس کلاستر هزینه جدی‌ـه.

Heartbeat باید سبک بمونه. ضروریات رو بفرستید، همه‌ی متریک‌های ممکن رو نه. اگه شبکه رو با پیام‌های «سلامت» شلوغ کنید، همون شبکه‌ای رو مختل می‌کنید که قراره پایشش کنید. تله‌متری سنگین رو به مسیر جدا بسپارید. heartbeat رو لاغر نگه دارید.

</div>
-->

---
layout: default
class: sc
section: Illusion
---

<div class="sc-kicker">Real Health</div>

# Heartbeats vs. Real Health: Background Threads

<div class="sc-lead">Heartbeat thread alive ≠ node can do work. Infinite loops, blocked DB pools, and stuck workers can hide behind perfect pulses.</div>

<svg viewBox="0 0 920 255" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="60" y="20" width="800" height="210" rx="16" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="460" y="55" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="800">Same Process</text>
    <rect x="100" y="80" width="320" height="120" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" />
    <text x="260" y="125" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Background HB thread</text>
    <text x="260" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">sending happily ✓</text>
    <rect x="500" y="80" width="320" height="120" rx="12" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="660" y="125" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Main Worker thread</text>
    <text x="660" y="155" text-anchor="middle" fill="#fda4af" style="font-size:12px">deadlocked / infinite loop ✗</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

فرستادن heartbeat ثابت نمی‌کنه نود کار مفید می‌کنه. دام کلاسیک: یه ترد پس‌زمینه مرتب heartbeat می‌فرسته، در حالی که ترد اصلی توی حلقه‌ی بی‌نهایت گیر کرده، یا روی DB بلاک شده، یا ورکرها قفل شدن.

از دید مانیتور، نبض کامله. پس نود «سالم» به نظر می‌رسه. از دید کاربر، درخواست‌ها جواب نمی‌گیرن. سلامت ظاهریِ ترد پس‌زمینه، ظرفیت واقعی کار رو پنهان می‌کنه.

پس چک سلامت باید ظرفیت کار واقعی رو منعکس کنه، فقط اجرای یه ترد جانبی رو نه. توی اسلاید بعدی دو نمونه‌ی واقعی می‌بینیم: Kafka و Kubernetes.

</div>
-->

---
layout: default
class: sc
section: Case Studies
---

<div class="sc-kicker">Case Studies</div>

# Case Studies: Kafka and Kubernetes

<div class="sc-lead">Real systems separate “still messaging” from “still useful.”</div>

<div class="grid grid-cols-2 gap-4 mt-3">
  <div class="sc-card sc-in" style="--d:.08s">
    <div class="sc-card-title" style="color:#a7f3d0">Kafka consumers</div>
    <div class="sc-card-sub mt-2">
      Heartbeats in the background keep group membership.<br><br>
      But <code>max.poll.interval.ms</code> tracks time since last poll.<br><br>
      Exceed it → evicted — even with active heartbeats.
    </div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s">
    <div class="sc-card-title" style="color:#bae6fd">Kubernetes probes</div>
    <div class="sc-card-sub mt-2">
      <b>Node heartbeat</b> — still sending? → suspect node<br><br>
      <b>Liveness</b> — restart this container?<br><br>
      <b>Readiness</b> — ready for traffic? → stop routing if not
    </div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

Kafka این دام رو صریح حل کرده. consumer توی پس‌زمینه heartbeat می‌فرسته تا توی گروه بمونه، ولی Kafka زمان از آخرین poll رو هم با max.poll.interval.ms می‌پاید. اگه از این حد بگذره، مصرف‌کننده اخراج می‌شه. حتی اگه heartbeatها هنوز فعال باشن. یعنی «عضو گروه بودن» از «در حال پردازش پیام بودن» جدا شده.

Kubernetes هم لایه‌ها رو جدا می‌کنه. heartbeat نود می‌پرسه هنوز پیام می‌فرسته؟ و ممکنه نود رو مشکوک کنه. Liveness probe می‌پرسه آیا کانتینر باید ری‌استارت بشه. Readiness probe می‌پرسه آیا آماده‌ی دریافت ترافیکه. اگه نه، routing رو قطع می‌کنه، بدون اینکه لزوماً ری‌استارت کنه.

درس مشترک: نبض، زنده‌مانی فرایند، و ظرفیت پذیرش کار، سه چیز متفاوت‌ان.

</div>
-->

---
layout: default
class: sc
section: Guidelines
---

<div class="sc-kicker">Guidelines</div>

# Practical Guidelines: Jitter and Cost-Based Timeouts

<div class="sc-lead">Timeout × cost of being wrong · add jitter so monitors are not stampeded.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <text x="40" y="30" fill="#93a6bd" style="font-size:12px">Without jitter — synchronized herd</text>
    <line x1="40" y1="70" x2="440" y2="70" stroke="#2a3f5c" stroke-width="2" />
    <circle cx="120" cy="70" r="8" fill="#fb7185" />
    <circle cx="200" cy="70" r="8" fill="#fb7185" />
    <circle cx="280" cy="70" r="8" fill="#fb7185" />
    <circle cx="360" cy="70" r="8" fill="#fb7185" />
    <text x="240" y="105" text-anchor="middle" fill="#fda4af" style="font-size:11px">spike on monitor</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <text x="500" y="30" fill="#93a6bd" style="font-size:12px">With jitter — randomized pulses</text>
    <line x1="500" y1="70" x2="880" y2="70" stroke="#2a3f5c" stroke-width="2" />
    <circle cx="540" cy="70" r="8" fill="#34d399" />
    <circle cx="620" cy="55" r="8" fill="#34d399" />
    <circle cx="700" cy="85" r="8" fill="#34d399" />
    <circle cx="800" cy="60" r="8" fill="#34d399" />
    <text x="690" y="115" text-anchor="middle" fill="#a7f3d0" style="font-size:11px">smoothed load</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="40" y="145" width="400" height="85" rx="12" fill="rgba(52,211,153,0.1)" stroke="#34d399" />
    <text x="240" y="180" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">LB removal · cheap &amp; reversible</text>
    <text x="240" y="208" text-anchor="middle" fill="#93a6bd" style="font-size:12px">short timeout OK</text>
  </g>
  <g class="sc-in" style="--d:.36s">
    <rect x="480" y="145" width="400" height="85" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="680" y="180" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">DB primary promotion · risky</text>
    <text x="680" y="208" text-anchor="middle" fill="#93a6bd" style="font-size:12px">wait longer · extra checks</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

سه تا قاعده‌ی عملی اینجا جمع می‌شن. اول: timeout چند برابر interval باشه. دوم: timeout رو با هزینه‌ی تصمیم غلط تنظیم کنید. حذف از load balancer ارزون و برگشت‌پذیره. timeout کوتاه قابل‌قبوله. ارتقای primary دیتابیس پرریسکه. بیشتر صبر کنید و چک‌های اضافه بخواه.

سوم: به فاصله‌ها jitter — یعنی تصادفی‌سازی — اضافه کنید تا همه‌ی نودها هم‌زمان به مانیتور ضربه نزنن. بدون jitter، هم‌گام شدن ساعت‌ها باعث thundering herd می‌شه و خود مانیتور زیر موج پیام‌ها از پا می‌افته. بعد نودهای سالم شکست‌خورده به نظر می‌رسن.

بهداشت پیاده‌سازی یعنی همین. زمان‌بندی عاقلانه، هزینه‌محور، و ضدگلّه.

</div>
-->

---
layout: default
class: sc
section: Split-Brain
---

<div class="sc-kicker">Danger</div>

# The Ultimate Danger: False Failovers and Split-Brain

<div class="sc-lead">False failure + unverified failover = <b>split-brain</b>. Gate promotions with <b>quorum + fencing</b>.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="20" width="280" height="200" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="160" y="55" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">PARTITION</text>
    <ScGlyph kind="db" :x="160" :y="130" :scale="0.55" label="Old Primary" :labelSize="11" state="hot" />
    <text x="160" y="195" text-anchor="middle" fill="#fda4af" style="font-size:11px">still accepts writes</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="320" y="20" width="280" height="200" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="460" y="55" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">FALSE FAILOVER</text>
    <ScGlyph kind="db" :x="460" :y="130" :scale="0.55" label="New Primary" :labelSize="11" state="hot" />
    <text x="460" y="195" text-anchor="middle" fill="#fda4af" style="font-size:11px">promoted on silence</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="620" y="20" width="280" height="200" rx="14" fill="rgba(251,113,133,0.14)" stroke="#fb7185" />
    <text x="760" y="55" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">SPLIT-BRAIN</text>
    <text x="760" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">clients write</text>
    <text x="760" y="150" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">conflicting data</text>
    <text x="760" y="190" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="700">to both sides</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اینجا heartbeat به درس جلسه‌ی قبل — split-brain — وصل می‌شه. اگه سکوت رو مرگ قطعی بگیرید و بدون تأیید failover کنید، ممکنه primary قدیمی هنوز زنده باشه و بنویسه، در حالی که primary جدید هم ارتقا پیدا کرده. کلاینت‌ها به هر دو طرف داده‌ی متعارض می‌نویسن. کلاسیک‌ترین تصویر split-brain.

پس heartbeat ازدست‌رفته فقط باید فرایند failover رو شروع کنه، تمومش نکنه. قبل از ارتقا: اکثریت quorum و fencing — مثل lease یا fencing token — لازمه تا رهبر قدیمی نتونه همچنان بنویسه.

سوءظن شروع تحقیقه. اجماع و fencing مجوز ارتقا هستن. بدون این دروازه، آلارم کاذب به فاجعه‌ی دوره‌بری تبدیل می‌شه.

</div>
-->

---
layout: default
class: sc
section: Close
---

<div class="sc-kicker">Conclusion</div>

# Designing Resilient Heartbeats

<div class="sc-lead">Detect silence carefully — verify capacity — gate dangerous actions.</div>

<svg viewBox="0 0 920 245" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <rect x="20" y="20" width="210" height="180" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="125" y="70" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Detect</text>
    <text x="125" y="110" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">silence ≠ death</text>
    <text x="125" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:11px">suspect first</text>
    <text x="125" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:11px">gossip at scale</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="250" y="20" width="210" height="180" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="355" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Verify</text>
    <text x="355" y="110" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">real work capacity</text>
    <text x="355" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:11px">not thread pulses</text>
    <text x="355" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:11px">recovering checks</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="480" y="20" width="210" height="180" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="585" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Act safely</text>
    <text x="585" y="110" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">quorum + fencing</text>
    <text x="585" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:11px">before promote</text>
    <text x="585" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:11px">expect false +ves</text>
  </g>
  <g class="sc-in" style="--d:.38s">
    <rect x="710" y="20" width="190" height="180" rx="14" fill="rgba(167,139,250,0.12)" stroke="#a78bfa" />
    <text x="805" y="85" text-anchor="middle" fill="#ddd6fe" style="font-size:13px" font-weight="800">Tune</text>
    <text x="805" y="125" text-anchor="middle" fill="#d5e0ee" style="font-size:12px">several × interval</text>
    <text x="805" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:11px">cost · jitter</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی حرف heartbeat: سکوت رو تشخیص می‌ده، مرگ رو نه. از حالت Suspect و gossip برای تاب‌آوری توی مقیاس استفاده کنید. ظرفیت واقعی کار رو بررسی کنید، فقط نبض ترد پس‌زمینه رو نه. ارتقاها رو با اجماع و fencing قفل کنید. همیشه برای مثبت کاذب آماده باشید. نودی که مرده علامت خورده ممکنه برگرده.

تعادل نهایی بین تشخیص سریع شکست و پایداری عملیاتیه. سوءظن باید تأیید بشه قبل از مداخله‌های فاجعه‌بار. مرسی که تا آخر همراه بودید.

</div>
-->
