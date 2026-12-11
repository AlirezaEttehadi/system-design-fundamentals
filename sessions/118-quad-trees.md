---
theme: default
title: Quad Trees
info: |
  Quad Trees — System Design Fundamentals, Session 118.
  A Persian-narrated educational video using a nearby-places service with
  100 million worldwide places as the running example. Covers adaptive
  subdivision, region / radius / nearest-neighbor search, capacity and
  max depth, deletions and moving objects, scale, variants, use cases,
  coordinate caution, and when a quadtree fits.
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
  ogTitle: Quad Trees
  ogDescription: Split dense space · Prune regions · Verify exact distance
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 48%">
<div class="sc-kicker">System Design Fundamentals · Session 118</div>
<h1 style="font-size: 3.2rem; line-height: 1.02">Quad Trees</h1>
<div class="mt-3 text-xl muted leading-snug">Split Space Where It Is Busy</div>
<div class="mt-5 text-base" style="color:#eaf0f8; font-weight:700">Nearby places, drivers, and objects</div>
<div class="mt-2 text-lg sc-mono" style="color:#f4c14a; font-weight:800">100 million places</div>
<div class="mt-5 flex flex-col gap-2 text-sm">
<div class="flex items-center gap-2.5">
<span class="sc-chip teal" style="font-size: 0.72rem; padding: 0.14rem 0.6rem">Adapt</span>
<span style="color:#d5e0ee">Deeper only where density rises</span>
</div>
<div class="flex items-center gap-2.5">
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.14rem 0.6rem">Prune</span>
<span style="color:#d5e0ee">Skip whole non-overlapping branches</span>
</div>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <rect x="24" y="24" width="412" height="272" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" stroke-width="1.8" />
  <!-- sparse west -->
  <g class="sc-in" style="--d:.08s">
    <circle cx="70" cy="70" r="3.5" fill="#7dd3fc" opacity="0.7" />
    <circle cx="95" cy="140" r="3.5" fill="#7dd3fc" opacity="0.55" />
    <circle cx="60" cy="220" r="3.5" fill="#7dd3fc" opacity="0.5" />
    <circle cx="120" cy="260" r="3.5" fill="#7dd3fc" opacity="0.45" />
  </g>
  <!-- dense city NE -->
  <g class="sc-in" style="--d:.22s">
    <circle cx="300" cy="90" r="3.2" fill="#f4c14a" /><circle cx="318" cy="78" r="3.2" fill="#f4c14a" />
    <circle cx="336" cy="96" r="3.2" fill="#f4c14a" /><circle cx="352" cy="72" r="3.2" fill="#f4c14a" />
    <circle cx="368" cy="88" r="3.2" fill="#f4c14a" /><circle cx="308" cy="112" r="3.2" fill="#f4c14a" />
    <circle cx="328" cy="120" r="3.2" fill="#f4c14a" /><circle cx="348" cy="108" r="3.2" fill="#f4c14a" />
    <circle cx="370" cy="118" r="3.2" fill="#f4c14a" /><circle cx="390" cy="98" r="3.2" fill="#f4c14a" />
    <circle cx="312" cy="136" r="3.2" fill="#f4c14a" /><circle cx="340" cy="140" r="3.2" fill="#f4c14a" />
    <circle cx="362" cy="132" r="3.2" fill="#f4c14a" /><circle cx="386" cy="128" r="3.2" fill="#f4c14a" />
    <circle cx="400" cy="112" r="3.2" fill="#f4c14a" /><circle cx="322" cy="152" r="3.2" fill="#f4c14a" />
  </g>
  <!-- adaptive quadtree outline -->
  <g class="sc-in" style="--d:.4s" fill="none" stroke="#5eead4" stroke-width="1.6">
    <rect x="24" y="24" width="412" height="272" rx="12" />
    <line x1="230" y1="24" x2="230" y2="296" />
    <line x1="24" y1="160" x2="436" y2="160" />
    <!-- deep NE -->
    <line x1="333" y1="24" x2="333" y2="160" />
    <line x1="230" y1="92" x2="436" y2="92" />
    <line x1="384" y1="24" x2="384" y2="92" />
    <line x1="333" y1="58" x2="436" y2="58" />
    <line x1="384" y1="92" x2="384" y2="160" />
    <line x1="333" y1="126" x2="436" y2="126" />
  </g>
  <g class="sc-in" style="--d:.55s">
    <text x="120" y="310" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">Sparse · shallow</text>
    <text x="340" y="310" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Dense city · deeper</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام، خوش اومدید به جلسه‌ی ⁨Quad Trees⁩. مثال جاری ما یه سرویس مکان‌های نزدیکه. حدود ⁨100 million⁩ مکان تو سراسر جهان. سؤال آشناست. نزدیک من چه جاهایی هست؟ راننده‌ها کجان؟ اشیای بازی با هم برخورد می‌کنن؟

اگه برای هر جستجو همه‌ی نقطه‌ها رو یکی‌یکی چک کنید، با این مقیاس جلو نمی‌رید. ایده‌ی اصلی امروز اینه. فضا رو فقط جایی که شلوغه ریزتر کنید. این‌ور پراکنده و کم‌عمقه، اون‌ور شهر شلوغ عمق گرفته. تو ادامه می‌بینیم این درخت چطور رشد می‌کنه، چطور جستجو رو کوتاه می‌کنه، و کجا هزینه‌ی نگهداری‌ش بالا می‌ره.

</div>
-->

---
layout: default
class: sc
section: Motivation
---

<div class="sc-kicker">Motivation</div>
<h1 style="font-size:2rem">Why a Fixed Grid Can Waste Work</h1>
<div class="sc-lead">One cell size fights uneven place density.</div>

<svg viewBox="0 0 920 290" class="sc-svg">
  <!-- large cells -->
  <g>
    <rect x="20" y="20" width="420" height="250" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="230" y="48" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Large cells</text>
    <line x1="230" y1="64" x2="230" y2="250" stroke="#2a3f5c" stroke-width="1.5" />
    <line x1="40" y1="157" x2="420" y2="157" stroke="#2a3f5c" stroke-width="1.5" />
    <!-- downtown dense in one cell -->
    <rect x="230" y="64" width="190" height="93" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" />
    <g fill="#f4c14a">
      <circle cx="260" cy="90" r="3.2"/><circle cx="280" cy="100" r="3.2"/><circle cx="300" cy="86" r="3.2"/>
      <circle cx="320" cy="108" r="3.2"/><circle cx="340" cy="92" r="3.2"/><circle cx="360" cy="104" r="3.2"/>
      <circle cx="275" cy="120" r="3.2"/><circle cx="310" cy="130" r="3.2"/><circle cx="350" cy="122" r="3.2"/>
      <circle cx="290" cy="140" r="3.2"/><circle cx="330" cy="138" r="3.2"/><circle cx="370" cy="135" r="3.2"/>
    </g>
    <g fill="#7dd3fc" opacity="0.7">
      <circle cx="90" cy="100" r="3"/><circle cx="130" cy="200" r="3"/><circle cx="280" cy="210" r="3"/>
    </g>
    <text x="230" y="278" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Large cells → many city candidates</text>
  </g>
  <!-- small cells -->
  <g>
    <rect x="480" y="20" width="420" height="250" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="690" y="48" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Small cells</text>
    <g stroke="#2a3f5c" stroke-width="1">
      <line x1="585" y1="64" x2="585" y2="250"/><line x1="690" y1="64" x2="690" y2="250"/><line x1="795" y1="64" x2="795" y2="250"/>
      <line x1="500" y1="110" x2="880" y2="110"/><line x1="500" y1="157" x2="880" y2="157"/><line x1="500" y1="204" x2="880" y2="204"/>
    </g>
    <g fill="#f4c14a">
      <circle cx="720" cy="88" r="3"/><circle cx="740" cy="96" r="3"/><circle cx="760" cy="84" r="3"/>
      <circle cx="730" cy="130" r="3"/><circle cx="755" cy="138" r="3"/>
    </g>
    <g fill="#7dd3fc" opacity="0.55">
      <circle cx="530" cy="88" r="3"/><circle cx="620" cy="180" r="3"/><circle cx="840" cy="230" r="3"/>
    </g>
    <text x="540" y="145" fill="#93a6bd" style="font-size:11px" font-weight="700">empty</text>
    <text x="645" y="192" fill="#93a6bd" style="font-size:11px" font-weight="700">empty</text>
    <text x="810" y="145" fill="#93a6bd" style="font-size:11px" font-weight="700">empty</text>
    <text x="690" y="278" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Small cells → many empty rural cells</text>
  </g>
</svg>

<!--
<div dir="rtl">

چرا یه شبکه‌ی ثابت با اندازه‌ی یکسان سلول، وقتی مکان‌ها نامتوازنن، کار رو هدر می‌ده؟ اگه سلول‌ها بزرگ باشن، یه سلول شهری پر از نقطه می‌شه و جستجو کاندیدای زیادی میاره که بعد باید فیلتر بشن. اگه سلول‌ها رو خیلی ریز کنید، تو روستا و بیابان سلول‌های خالی زیادی می‌سازید که فقط هزینه و پیچیدگی ایندکس رو زیاد می‌کنن.

این‌ور کاندیدای زیاد تو شهره، اون‌ور سلول خالی زیاد تو مناطق خلوت. انگیزه‌ی ⁨quadtree⁩ همینه‌ست. ناحیه‌هایی که واقعاً به جزئیات نیاز دارن رو تطبیقی تقسیم کنیم، نه اینکه یه اندازه‌ی ثابت رو به کل جهان تحمیل کنیم.

</div>
-->

---
layout: default
class: sc
section: Structure
---

<div class="sc-kicker">Structure</div>
<h1 style="font-size:2rem">A Region Becomes Four Children</h1>
<div class="sc-lead">Root = whole area · Points live in leaves · Leaf capacity</div>

<svg viewBox="0 0 920 285" class="sc-svg">
  <g>
    <rect x="40" y="30" width="360" height="230" rx="10" fill="rgba(21,35,56,0.92)" stroke="#5eead4" stroke-width="2.2" />
    <text x="220" y="58" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Root = whole area</text>
    <line x1="220" y1="70" x2="220" y2="250" stroke="#2a3f5c" stroke-width="2" />
    <line x1="50" y1="160" x2="390" y2="160" stroke="#2a3f5c" stroke-width="2" />
    <text x="135" y="120" text-anchor="middle" fill="#bae6fd" style="font-size:22px" font-weight="800">NW</text>
    <text x="305" y="120" text-anchor="middle" fill="#bae6fd" style="font-size:22px" font-weight="800">NE</text>
    <text x="135" y="210" text-anchor="middle" fill="#bae6fd" style="font-size:22px" font-weight="800">SW</text>
    <text x="305" y="210" text-anchor="middle" fill="#bae6fd" style="font-size:22px" font-weight="800">SE</text>
  </g>
  <g>
    <rect x="460" y="40" width="420" height="210" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="670" y="78" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Tree view</text>
    <rect x="600" y="96" width="140" height="36" rx="8" fill="rgba(94,234,212,0.14)" stroke="#5eead4" />
    <text x="670" y="120" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Root</text>
    <line x1="670" y1="132" x2="670" y2="156" stroke="#64748b" />
    <line x1="520" y1="156" x2="820" y2="156" stroke="#64748b" />
    <line x1="520" y1="156" x2="520" y2="172" stroke="#64748b" />
    <line x1="620" y1="156" x2="620" y2="172" stroke="#64748b" />
    <line x1="720" y1="156" x2="720" y2="172" stroke="#64748b" />
    <line x1="820" y1="156" x2="820" y2="172" stroke="#64748b" />
    <rect x="480" y="172" width="80" height="32" rx="7" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="520" y="193" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">NW</text>
    <rect x="580" y="172" width="80" height="32" rx="7" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="620" y="193" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">NE</text>
    <rect x="680" y="172" width="80" height="32" rx="7" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="720" y="193" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">SW</text>
    <rect x="780" y="172" width="80" height="32" rx="7" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
    <text x="820" y="193" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">SE</text>
    <text x="670" y="230" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Leaves store points · Leaf capacity</text>
  </g>
</svg>

<!--
<div dir="rtl">

یه ⁨quadtree⁩ فضای دوبعدی رو به‌صورت بازگشتی به چهار ربع مساوی تقسیم می‌کنه. ریشه کل ناحیه رو نمایندگی می‌کنه. چهار فرزند ثابت ما تو این درس همیشه با جهت‌گیری شمال‌بالا: ⁨NW⁩، ⁨NE⁩، ⁨SW⁩، ⁨SE⁩.

نقطه‌ها تو برگ‌ها ذخیره می‌شن، نه تو گره‌های داخلی. هر برگ یه ظرفیت داره. وقتی تعداد نقطه‌ها از اون ظرفیت بیشتر بشه، برگ شکافته می‌شه. اسم ⁨quadtree⁩ از همین «چهار فرزند» میاد. اسلاید بعدی می‌بینیم پر شدن یه برگ تا ظرفیت چهار نقطه چطور پیش می‌ره.

</div>
-->

---
layout: default
class: sc
section: Growth
---

<div class="sc-kicker">Growth</div>
<h1 style="font-size:2rem">Insert Until a Leaf Is Full</h1>
<div class="sc-lead">Capacity = <span class="sc-mono">4</span> · Still a single leaf</div>

<svg viewBox="0 0 920 280" class="sc-svg">
  <rect x="180" y="20" width="560" height="200" rx="12" fill="rgba(21,35,56,0.92)" stroke="#5eead4" stroke-width="2.2" />
  <text x="460" y="52" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Root leaf</text>
  <g v-click="1">
    <circle cx="300" cy="110" r="9" fill="#f4c14a" />
    <text x="300" y="114" text-anchor="middle" fill="#0a141f" style="font-size:11px" font-weight="800">1</text>
  </g>
  <g v-click="2">
    <circle cx="420" cy="140" r="9" fill="#f4c14a" />
    <text x="420" y="144" text-anchor="middle" fill="#0a141f" style="font-size:11px" font-weight="800">2</text>
  </g>
  <g v-click="3">
    <circle cx="540" cy="100" r="9" fill="#f4c14a" />
    <text x="540" y="104" text-anchor="middle" fill="#0a141f" style="font-size:11px" font-weight="800">3</text>
  </g>
  <g v-click="4">
    <circle cx="620" cy="150" r="9" fill="#f4c14a" />
    <text x="620" y="154" text-anchor="middle" fill="#0a141f" style="font-size:11px" font-weight="800">4</text>
  </g>
  <g>
    <rect x="300" y="240" width="320" height="32" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text v-click.hide="1" x="460" y="261" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800" class="sc-mono">0 / 4</text>
    <text v-click="1" v-click.hide="2" x="460" y="261" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800" class="sc-mono">1 / 4</text>
    <text v-click="2" v-click.hide="3" x="460" y="261" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800" class="sc-mono">2 / 4</text>
    <text v-click="3" v-click.hide="4" x="460" y="261" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800" class="sc-mono">3 / 4</text>
    <text v-click="4" x="460" y="261" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800" class="sc-mono">4 / 4</text>
  </g>
</svg>

<!--
<div dir="rtl">

ظرفیت برگ رو چهار بگیرید. همون مثال آموزشی فصل. درج اول تا چهارم همگی داخل همین برگ ریشه می‌مونن، چون هنوز جا هست. شمارنده از ⁨0⁩ / ⁨4⁩ می‌ره تا ⁨4⁩ / ⁨4⁩.

نکته‌ی ظریف: رسیدن به ظرفیت یعنی برگ پره، نه لزوماً اینکه از ظرفیت گذشته. شکافتن وقتی رخ می‌ده که نقطه‌ی بعدی دیگه جا نداشته باشه. اسلاید بعدی همون نقطه‌ی پنجم رو میاره.

</div>
-->

---
layout: default
class: sc
section: Growth
---

<div class="sc-kicker">Growth</div>
<h1 style="font-size:2rem">The Fifth Point Triggers a Split</h1>
<div class="sc-lead"><span class="sc-mono">5th point → split → redistribute</span></div>

<svg viewBox="0 0 920 285" class="sc-svg">
  <rect x="40" y="20" width="400" height="240" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
  <text x="240" y="48" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Before</text>
  <circle cx="120" cy="100" r="8" fill="#f4c14a" />
  <circle cx="200" cy="150" r="8" fill="#f4c14a" />
  <circle cx="300" cy="90" r="8" fill="#f4c14a" />
  <circle cx="340" cy="170" r="8" fill="#f4c14a" />
  <g v-click="1">
    <circle cx="260" cy="200" r="9" fill="#fb7185" stroke="#fecaca" stroke-width="2" />
    <text x="240" y="240" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">5th point arrives</text>
  </g>
  <g v-click="2">
    <rect x="480" y="20" width="400" height="240" rx="12" fill="rgba(21,35,56,0.92)" stroke="#5eead4" stroke-width="2" />
    <text x="680" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">After split</text>
    <line x1="680" y1="58" x2="680" y2="250" stroke="#2a3f5c" stroke-width="2" />
    <line x1="490" y1="154" x2="870" y2="154" stroke="#2a3f5c" stroke-width="2" />
    <text x="585" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">NW</text>
    <text x="775" y="80" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">NE</text>
    <text x="585" y="178" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">SW</text>
    <text x="775" y="178" text-anchor="middle" fill="#93a6bd" style="font-size:12px" font-weight="700">SE</text>
    <circle cx="560" cy="110" r="8" fill="#f4c14a" />
    <circle cx="620" cy="200" r="8" fill="#f4c14a" />
    <circle cx="760" cy="100" r="8" fill="#f4c14a" />
    <circle cx="800" cy="200" r="8" fill="#f4c14a" />
    <circle cx="740" cy="220" r="8" fill="#fb7185" />
    <text x="680" y="270" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Root becomes internal · points redistributed</text>
  </g>
</svg>

<!--
<div dir="rtl">

نقطه‌ی پنجم ظرفیت رو رد می‌کنه. قانون شکافتن: برگ فعلی به چهار ربع مساوی تقسیم می‌شه، ریشه به یه گره‌ی داخلی تبدیل می‌شه، و همه‌ی نقطه‌های موجود، به‌همراه نقطه‌ی جدید، بر اساس موقعیت‌شون بین فرزندها پخش می‌شن.

قبلش پنج نقطه تو یه برگن. بعدش چهار ربع و پخش نقطه‌ها. هیچ نقطه‌ای تو گره‌ی داخلی نمی‌مونه. فقط مسیر و مرز ناحیه اونجا تعریف می‌شه. این همون موتور رشد درخته.

</div>
-->

---
layout: default
class: sc
section: Growth
---

<div class="sc-kicker">Growth</div>
<h1 style="font-size:1.95rem">Dense Areas Grow Deeper</h1>
<div class="sc-lead">Busy region: split again · Sparse region: stay shallow</div>

<svg viewBox="0 0 920 285" class="sc-svg">
  <rect x="60" y="20" width="800" height="240" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
  <line x1="460" y1="20" x2="460" y2="260" stroke="#2a3f5c" stroke-width="2" />
  <line x1="60" y1="140" x2="860" y2="140" stroke="#2a3f5c" stroke-width="2" />
  <!-- SW sparse leaf -->
  <text x="260" y="180" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">SW · sparse leaf</text>
  <circle cx="180" cy="190" r="5" fill="#7dd3fc" />
  <circle cx="300" cy="220" r="5" fill="#7dd3fc" />
  <!-- NE deep -->
  <g v-click="1">
    <line x1="660" y1="20" x2="660" y2="140" stroke="#5eead4" stroke-width="1.8" />
    <line x1="460" y1="80" x2="860" y2="80" stroke="#5eead4" stroke-width="1.8" />
    <text x="760" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">Busy region: split again</text>
  </g>
  <g v-click="2">
    <line x1="760" y1="20" x2="760" y2="80" stroke="#f4c14a" stroke-width="1.8" />
    <line x1="660" y1="50" x2="860" y2="50" stroke="#f4c14a" stroke-width="1.8" />
    <g fill="#f4c14a">
      <circle cx="700" cy="35" r="4"/><circle cx="720" cy="42" r="4"/><circle cx="740" cy="32" r="4"/>
      <circle cx="780" cy="38" r="4"/><circle cx="800" cy="44" r="4"/><circle cx="820" cy="34" r="4"/>
      <circle cx="690" cy="65" r="4"/><circle cx="715" cy="70" r="4"/><circle cx="790" cy="62" r="4"/>
    </g>
    <text x="260" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Sparse region: stay shallow</text>
    <text x="660" y="210" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">NE keeps subdividing</text>
  </g>
</svg>

<!--
<div dir="rtl">

عمق درخت تطبیقی‌ـه. جایی که نقطه زیاده، مثل ربع شمال‌شرقی شلوغ، دوباره و دوباره شکافته می‌شه. جایی که خلوتـه، مثل جنوب‌غرب، برگ کم‌عمق می‌مونه و سلول‌های خالی بی‌دلیل ساخته نمی‌شن.

همین خاصیت جواب مستقیم به مشکل شبکه‌ی ثابتـه. جزئیات رو فقط جایی می‌خرید که تراکم داده واقعاً اون رو می‌طلبه. برای سرویس ⁨100 million⁩ مکان، شهرهای بزرگ عمیق‌تر از اقیانوس‌ها و بیابان‌ها می‌شن.

</div>
-->

---
layout: default
class: sc
section: Lookup
---

<div class="sc-kicker">Lookup</div>
<h1 style="font-size:1.9rem">Find the Leaf for a Location</h1>
<div class="sc-lead">Start at root → compare with center → choose quadrant → repeat to leaf</div>

<svg viewBox="0 0 920 285" class="sc-svg">
  <rect x="40" y="20" width="420" height="240" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
  <line x1="250" y1="20" x2="250" y2="260" stroke="#2a3f5c" stroke-width="2" />
  <line x1="40" y1="140" x2="460" y2="140" stroke="#2a3f5c" stroke-width="2" />
  <line x1="355" y1="20" x2="355" y2="140" stroke="#5eead4" stroke-width="1.6" />
  <line x1="250" y1="80" x2="460" y2="80" stroke="#5eead4" stroke-width="1.6" />
  <text x="145" y="90" text-anchor="middle" fill="#64748b" style="font-size:14px" font-weight="700">NW</text>
  <text x="145" y="210" text-anchor="middle" fill="#64748b" style="font-size:14px" font-weight="700">SW</text>
  <text x="355" y="210" text-anchor="middle" fill="#64748b" style="font-size:14px" font-weight="700">SE</text>
  <g v-click="1">
    <rect x="250" y="20" width="210" height="120" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-width="2" />
    <text x="355" y="48" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">choose NE</text>
  </g>
  <g v-click="2">
    <rect x="355" y="20" width="105" height="60" fill="rgba(94,234,212,0.18)" stroke="#5eead4" stroke-width="2.4" />
    <circle cx="400" cy="48" r="7" fill="#7dd3fc" stroke="#eaf0f8" stroke-width="2" />
    <text x="400" y="95" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">leaf</text>
  </g>
  <g>
    <rect x="500" y="40" width="380" height="200" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="690" y="78" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Path</text>
    <text x="690" y="118" text-anchor="middle" fill="#eaf0f8" style="font-size:16px" font-weight="700">Root</text>
    <text x="690" y="148" text-anchor="middle" fill="#93a6bd" style="font-size:18px">↓</text>
    <text x="690" y="178" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">NE</text>
    <text x="690" y="208" text-anchor="middle" fill="#93a6bd" style="font-size:18px">↓</text>
    <text x="690" y="238" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">NE of NE · leaf</text>
  </g>
</svg>

<!--
<div dir="rtl">

برای پیدا کردن برگ مربوط به یه مختصات، از ریشه شروع می‌کنید، مختصات رو با مرکز ناحیه مقایسه می‌کنید، یه ربع رو انتخاب می‌کنید، و همین کار رو تا رسیدن به برگ تکرار می‌کنید. درج هم دقیقاً همین مسیر رو طی می‌کنه و نقطه رو تو برگ مقصد می‌ذاره. اگه ظرفیت پر باشه، شکافتن رخ می‌ده.

برای حدود ⁨100 million⁩ مکان، منبع عمق تقریبی درخت رو حدود ⁨12⁩ تا ⁨20⁩ سطح تخمین می‌زنه. بسته به توزیع نقطه‌ها. این یه برآورد آموزشی‌ـه، نه یه عدد ثابت برای همه‌ی پیاده‌سازی‌ها.

</div>
-->

---
layout: default
class: sc
section: Region Search
---

<div class="sc-kicker">Region Search</div>
<h1 style="font-size:1.9rem">Region Search Prunes Whole Branches</h1>
<div class="sc-lead">Overlaps? No → skip branch · Overlaps? Yes → inspect children</div>

<svg viewBox="0 0 920 285" class="sc-svg">
  <rect x="40" y="20" width="520" height="250" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
  <line x1="300" y1="20" x2="300" y2="270" stroke="#2a3f5c" stroke-width="2" />
  <line x1="40" y1="145" x2="560" y2="145" stroke="#2a3f5c" stroke-width="2" />
  <line x1="430" y1="20" x2="430" y2="145" stroke="#2a3f5c" stroke-width="1.5" />
  <line x1="300" y1="82" x2="560" y2="82" stroke="#2a3f5c" stroke-width="1.5" />
  <!-- query rectangle -->
  <rect x="250" y="50" width="200" height="120" rx="4" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2.6" stroke-dasharray="7 4" />
  <text x="350" y="42" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Query region</text>
  <g v-click="1">
    <!-- pruned SW SE -->
    <line x1="80" y1="170" x2="250" y2="250" stroke="#fb7185" stroke-width="3" />
    <line x1="250" y1="170" x2="80" y2="250" stroke="#fb7185" stroke-width="3" />
    <line x1="340" y1="170" x2="520" y2="250" stroke="#fb7185" stroke-width="3" />
    <line x1="520" y1="170" x2="340" y2="250" stroke="#fb7185" stroke-width="3" />
    <text x="165" y="210" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">skip</text>
    <text x="430" y="210" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">skip</text>
  </g>
  <g v-click="2">
    <rect x="300" y="20" width="130" height="62" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
    <rect x="430" y="20" width="130" height="62" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
    <rect x="300" y="82" width="130" height="63" fill="rgba(94,234,212,0.16)" stroke="#5eead4" stroke-width="2" />
    <circle cx="340" cy="50" r="4" fill="#34d399" />
    <circle cx="480" cy="55" r="4" fill="#34d399" />
    <circle cx="360" cy="110" r="4" fill="#34d399" />
    <circle cx="200" cy="90" r="4" fill="#64748b" />
    <text x="350" y="268" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="700">Inspect overlapping leaves only</text>
  </g>
  <g>
    <rect x="600" y="50" width="280" height="190" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="740" y="90" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Traversal rule</text>
    <text x="740" y="130" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="700">No overlap → prune</text>
    <text x="740" y="168" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="700">Overlap → descend</text>
    <text x="740" y="206" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="600">Leaf → test points</text>
  </g>
</svg>

<!--
<div dir="rtl">

جستجوی ناحیه‌ای از ریشه شروع می‌شه. اگه یه ربع با مستطیل جستجو هم‌پوشانی نداشته باشه، کل اون شاخه حذف می‌شه. لازم نیست فرزندهاش رو ببینید. اگه هم‌پوشانی داشته باشه، به فرزندها می‌رید. فقط تو برگ‌های هم‌پوشان، نقطه‌ها رو یکی‌یکی با مستطیل چک می‌کنید.

ربع‌های پایین با ضربدر قرمز ⁨prune⁩ می‌شن و فقط برگ‌های طلایی‌پوش بررسی می‌شن. این هرس شاخه‌ای همون دلیلی‌ـه که ایندکس مکانی از اسکن کامل سریع‌تره.

</div>
-->

---
layout: default
class: sc
section: Radius Search
---

<div class="sc-kicker">Radius Search</div>
<h1 style="font-size:1.9rem">Radius Search: Box First</h1>
<div class="sc-lead"><span class="sc-mono">1 km</span> radius → bounding square → candidates</div>

<svg viewBox="0 0 920 285" class="sc-svg">
  <rect x="80" y="20" width="760" height="250" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
  <!-- square -->
  <rect x="260" y="50" width="200" height="200" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-width="2.4" />
  <text x="360" y="42" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Bounding square · 1 km each side</text>
  <!-- circle -->
  <circle cx="360" cy="150" r="100" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="2.6" stroke-dasharray="7 4" />
  <circle cx="360" cy="150" r="7" fill="#7dd3fc" stroke="#eaf0f8" stroke-width="2" />
  <text x="360" y="178" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">User</text>
  <!-- tree regions intersecting square -->
  <g stroke="#64748b" fill="none" stroke-width="1.2">
    <rect x="220" y="40" width="120" height="100" />
    <rect x="340" y="40" width="140" height="100" />
    <rect x="220" y="140" width="120" height="120" />
    <rect x="340" y="140" width="140" height="120" />
  </g>
  <g fill="#f4c14a">
    <circle cx="300" cy="120" r="5" />
    <circle cx="400" cy="130" r="5" />
    <circle cx="330" cy="190" r="5" />
  </g>
  <!-- corner false positive -->
  <circle cx="440" cy="70" r="6" fill="#fb7185" />
  <text x="470" y="74" fill="#fecaca" style="font-size:12px" font-weight="700">corner candidate</text>
  <text x="620" y="150" fill="#93a6bd" style="font-size:14px" font-weight="700">Tree returns</text>
  <text x="620" y="172" fill="#fde68a" style="font-size:15px" font-weight="800">candidates, not finals</text>
</svg>

<!--
<div dir="rtl">

برای جستجوی شعاعی ⁨1 km⁩، اول یه مربع محدودکننده می‌سازیم که از کاربر تو هر چهار جهت یه کیلومتر امتداد داره. کار با مربع برای هم‌پوشانی با ناحیه‌های درخت ساده‌تر از کار مستقیم با دایره‌ست. درخت همه‌ی برگ‌هایی رو که با این مربع برخورد دارن بررسی می‌کنه و مجموعه‌ی کاندیدا رو برمی‌گردونه.

نقطه‌ی صورتی گوشه‌ی مربع رو ببینید. داخل مربعه، ولی ممکنه از دایره بیرون باشه. پس خروجی این مرحله کاندیداست، نه جواب نهایی. اسلاید بعدی فاصله‌ی دقیق رو اعمال می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Radius Search
---

<div class="sc-kicker">Radius Search</div>
<h1 style="font-size:1.85rem">Exact Distance Removes Corner False Positives</h1>
<div class="sc-lead">Candidate set → Exact distance → Keep ≤ <span class="sc-mono">1 km</span></div>

<svg viewBox="0 0 920 285" class="sc-svg">
  <rect x="80" y="20" width="500" height="250" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
  <rect x="180" y="50" width="200" height="200" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" stroke-width="2.2" />
  <circle cx="280" cy="150" r="100" fill="rgba(94,234,212,0.08)" stroke="#5eead4" stroke-width="2.4" stroke-dasharray="6 4" />
  <circle cx="280" cy="150" r="7" fill="#7dd3fc" />
  <g v-click="1">
    <circle cx="250" cy="130" r="8" fill="#34d399" />
    <text x="250" y="112" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">Accept</text>
    <line x1="280" y1="150" x2="250" y2="130" stroke="#34d399" stroke-width="1.5" />
  </g>
  <g v-click="2">
    <circle cx="360" cy="70" r="8" fill="#fb7185" />
    <text x="390" y="66" fill="#fecaca" style="font-size:12px" font-weight="800">Reject · &gt; 1 km</text>
    <line x1="280" y1="150" x2="360" y2="70" stroke="#fb7185" stroke-width="1.5" stroke-dasharray="4 3" />
  </g>
  <g>
    <rect x="620" y="50" width="260" height="190" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="750" y="90" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Filter pipeline</text>
    <text x="750" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="700">1. Candidate set</text>
    <text x="750" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:18px">↓</text>
    <text x="750" y="198" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="700">2. Exact distance</text>
    <text x="750" y="230" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">3. Keep ≤ 1 km</text>
  </g>
</svg>

<!--
<div dir="rtl">

کاندیداهای نزدیک گوشه‌ی مربع ممکنه از شعاع ⁨1 km⁩ دورتر باشن. برای هر کاندیدا، نه برای همه‌ی مکان‌های جهان، فاصله‌ی دقیق رو حساب می‌کنید و فقط کسایی رو نگه می‌دارید که کوچک‌تر یا مساوی یه کیلومترن.

نقطه‌ی سبز داخل دایره ⁨Accept⁩ ـه. گوشه‌ی صورتی ⁨Reject⁩. فقط به رنگ تکیه نکنید. برچسب ⁨Accept⁩ و ⁨Reject⁩ رو هم بگید تا روی ویدیو واضح بمونه. این الگو رو دوباره می‌بینیم. ایندکس کاندیدا می‌سازه، هندسه‌ی دقیق جواب رو قطعی می‌کنه.

</div>
-->

---
layout: default
class: sc
section: Nearest Neighbor
---

<div class="sc-kicker">Nearest Neighbor</div>
<h1 style="font-size:1.75rem">Find the 10 Nearest Without Choosing a Radius</h1>
<div class="sc-lead">Priority queue · Keep 10 best · Stop when no unexplored region can beat #10</div>

<svg viewBox="0 0 920 285" class="sc-svg">
  <rect x="40" y="20" width="480" height="250" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
  <circle cx="200" cy="140" r="7" fill="#7dd3fc" />
  <text x="200" y="124" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="700">User</text>
  <!-- regions by distance -->
  <rect x="140" y="80" width="70" height="55" rx="4" fill="rgba(94,234,212,0.2)" stroke="#5eead4" stroke-width="2" />
  <text x="175" y="112" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="800">near</text>
  <g v-click="1">
    <rect x="230" y="60" width="90" height="80" rx="4" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" stroke-width="2" />
    <text x="275" y="104" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="800">next</text>
    <circle cx="250" cy="90" r="4" fill="#34d399" />
    <circle cx="280" cy="100" r="4" fill="#34d399" />
    <circle cx="300" cy="85" r="4" fill="#34d399" />
  </g>
  <g v-click="2">
    <circle cx="200" cy="140" r="95" fill="none" stroke="#fb7185" stroke-width="2" stroke-dasharray="6 4" />
    <text x="200" y="250" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Stop · nearest unexplored &gt; #10</text>
    <rect x="360" y="160" width="100" height="70" rx="4" fill="rgba(100,116,139,0.2)" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3" />
    <text x="410" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:11px" font-weight="700">too far</text>
  </g>
  <g>
    <rect x="560" y="30" width="320" height="230" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="720" y="65" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Priority queue</text>
    <text x="720" y="100" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">nearest region first</text>
    <text x="720" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Keep 10 best places</text>
    <text x="720" y="180" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="600">Expand outward</text>
    <text x="720" y="220" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Stop vs current #10</text>
  </g>
</svg>

<!--
<div dir="rtl">

برای پیدا کردن ۱۰ رستوران نزدیک، لازم نیست از قبل شعاع انتخاب کنید. یه صف اولویت از ناحیه‌ها نگه می‌دارید که بر اساس کمینه‌ی فاصله‌ی ممکن مرتب شده. نزدیک‌ترین ناحیه اول بررسی می‌شه. همزمان بهترین ۱۰ مکان رو نگه می‌دارید.

شرط توقف اینه. وقتی نزدیک‌ترین ناحیه‌ی هنوز بررسی‌نشده از دهمین نتیجه‌ی فعلی دورتر باشه، هیچ نقطه‌ای تو اون ناحیه نمی‌تونه وارد جمع ۱۰تایی بشه. پس متوقف می‌شید. تو شهر ممکنه خیلی زود تو یه محدوده‌ی کوچک تموم بشه. تو روستا ممکنه دورتر گسترش پیدا کنه. جستجو خودش رو با تراکم وفق می‌ده.

</div>
-->

---
layout: default
class: sc
section: Edge Cases
---

<div class="sc-kicker">Edge Cases</div>
<h1 style="font-size:1.85rem">Same-Location Points Need a Maximum Depth</h1>
<div class="sc-lead">Same coordinates → same child · <span class="sc-mono">max_depth</span> prevents endless splitting</div>

<svg viewBox="0 0 920 285" class="sc-svg">
  <g>
    <rect x="60" y="20" width="420" height="240" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="270" y="48" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Without max_depth</text>
    <line x1="270" y1="60" x2="270" y2="240" stroke="#2a3f5c" />
    <line x1="80" y1="150" x2="460" y2="150" stroke="#2a3f5c" />
    <g v-click="1">
      <line x1="365" y1="60" x2="365" y2="150" stroke="#fb7185" stroke-width="1.5" />
      <line x1="270" y1="105" x2="460" y2="105" stroke="#fb7185" stroke-width="1.5" />
      <line x1="412" y1="60" x2="412" y2="105" stroke="#fb7185" stroke-width="1.5" />
      <line x1="365" y1="82" x2="460" y2="82" stroke="#fb7185" stroke-width="1.5" />
    </g>
    <g fill="#f4c14a">
      <circle cx="430" cy="70" r="4"/><circle cx="434" cy="72" r="4"/><circle cx="428" cy="74" r="4"/>
      <circle cx="432" cy="68" r="4"/><circle cx="436" cy="70" r="4"/>
    </g>
    <text x="270" y="270" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Coincident points follow one path forever</text>
  </g>
  <g v-click="2">
    <rect x="520" y="20" width="360" height="240" rx="12" fill="rgba(21,35,56,0.92)" stroke="#5eead4" stroke-width="2" />
    <text x="700" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">With max_depth</text>
    <rect x="580" y="90" width="240" height="100" rx="10" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="700" y="130" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Terminal leaf</text>
    <text x="700" y="158" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">May exceed capacity</text>
    <text x="700" y="220" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Stop splitting · hold the pile</text>
  </g>
</svg>

<!--
<div dir="rtl">

اگه چند نقطه مختصات کاملاً یکسان داشته باشن، هر شکافتن اون‌ها رو دوباره به همون فرزند می‌فرسته. چون نسبت به مرکز همیشه یه طرفن. بدون سقف عمق، شکافتن می‌تونه بی‌نهایت ادامه پیدا کنه.

راه‌حل منبع: یه ⁨max_depth⁩ تعریف کنید. وقتی به اون عمق رسیدی، دیگه نشکنید. برگ پایانی می‌تونه بیش از ظرفیت معمولی نقطه نگه داره. این یه محافظ عملیاتی‌ـه، نه نقض ایده‌ی ظرفیت. فقط می‌گه برای نقطه‌های منطبق، هندسه دیگه کمکی نمی‌کنه.

</div>
-->

---
layout: default
class: sc
section: Tuning
---

<div class="sc-kicker">Tuning</div>
<h1 style="font-size:1.9rem">Leaf Capacity Is a Trade-Off</h1>
<div class="sc-lead">Small vs large leaves · Start in the tens or hundreds</div>

<div class="sc-grid-2 mt-3" style="gap:1rem; align-items:stretch">
  <div class="sc-card" style="padding:1.1rem; border-color:rgba(251,113,133,0.4)">
    <div class="sc-card-title" style="color:#fecaca">Capacity = 4</div>
    <div class="sc-card-sub mt-3">More nodes · deeper tree · more memory</div>
    <svg viewBox="0 0 280 120" class="sc-svg mt-3">
      <rect x="110" y="8" width="60" height="22" rx="5" fill="rgba(94,234,212,0.15)" stroke="#5eead4" />
      <line x1="80" y1="40" x2="200" y2="40" stroke="#64748b" />
      <line x1="80" y1="30" x2="80" y2="40" stroke="#64748b" />
      <line x1="140" y1="30" x2="140" y2="40" stroke="#64748b" />
      <line x1="200" y1="30" x2="200" y2="40" stroke="#64748b" />
      <rect x="50" y="44" width="50" height="18" rx="4" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
      <rect x="115" y="44" width="50" height="18" rx="4" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
      <rect x="180" y="44" width="50" height="18" rx="4" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
      <line x1="140" y1="62" x2="140" y2="78" stroke="#64748b" />
      <line x1="100" y1="78" x2="180" y2="78" stroke="#64748b" />
      <rect x="80" y="80" width="40" height="16" rx="3" fill="rgba(244,193,74,0.15)" stroke="#f4c14a" />
      <rect x="130" y="80" width="40" height="16" rx="3" fill="rgba(244,193,74,0.15)" stroke="#f4c14a" />
      <rect x="180" y="80" width="40" height="16" rx="3" fill="rgba(244,193,74,0.15)" stroke="#f4c14a" />
      <text x="140" y="114" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Many small leaves</text>
    </svg>
  </div>
  <div class="sc-card" style="padding:1.1rem; border-color:rgba(94,234,212,0.4)">
    <div class="sc-card-title" style="color:#99f6e4">Capacity = 50–100</div>
    <div class="sc-card-sub mt-3">Fewer nodes · more points to inspect per leaf</div>
    <svg viewBox="0 0 280 120" class="sc-svg mt-3">
      <rect x="110" y="20" width="60" height="24" rx="5" fill="rgba(94,234,212,0.15)" stroke="#5eead4" />
      <line x1="90" y1="56" x2="190" y2="56" stroke="#64748b" />
      <line x1="90" y1="44" x2="90" y2="56" stroke="#64748b" />
      <line x1="140" y1="44" x2="140" y2="56" stroke="#64748b" />
      <line x1="190" y1="44" x2="190" y2="56" stroke="#64748b" />
      <rect x="55" y="60" width="70" height="28" rx="5" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
      <rect x="145" y="60" width="70" height="28" rx="5" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
      <text x="90" y="78" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">≈100 pts</text>
      <text x="180" y="78" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">≈100 pts</text>
      <text x="140" y="114" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Larger leaves · fewer nodes</text>
    </svg>
  </div>
</div>

<!--
<div dir="rtl">

ظرفیت برگ یه ⁨trade-off⁩ ـه. ظرفیت کوچک مثل چهار، گره‌های بیشتر، درخت عمیق‌تر و حافظه‌ی بیشتر می‌سازه. ظرفیت بزرگ‌تر، گره‌های کمتر می‌ده ولی تو هر برگ باید نقطه‌های بیشتری رو بازرسی کنید.

منبع می‌گه شروع از ده‌ها یا صدها، بسته به داده و الگوی کوئری، معقوله. مثال آموزشی ظرفیت صد: برای ⁨100 million⁩ مکان ممکنه به چند میلیون برگ برسید، چون همه‌ی برگ‌ها پر نیستن. و چک کردن تا صد نقطه تو یه برگ نسبتاً ارزون توصیف شده. این رو به‌عنوان تضمین یا بنچمارک ارائه ندید. فقط شهود مقیاس از فصله.

</div>
-->

---
layout: default
class: sc
section: Updates
---

<div class="sc-kicker">Updates</div>
<h1 style="font-size:1.95rem">Deletions Can Merge Siblings</h1>
<div class="sc-lead">Delete from leaf · If four siblings fit → merge</div>

<svg viewBox="0 0 920 285" class="sc-svg">
  <g>
    <rect x="40" y="30" width="400" height="220" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="240" y="58" text-anchor="middle" fill="#93a6bd" style="font-size:13px" font-weight="700">Four sibling leaves</text>
    <line x1="240" y1="70" x2="240" y2="230" stroke="#2a3f5c" stroke-width="2" />
    <line x1="60" y1="150" x2="420" y2="150" stroke="#2a3f5c" stroke-width="2" />
    <circle cx="140" cy="110" r="6" fill="#f4c14a" />
    <circle cx="320" cy="100" r="6" fill="#f4c14a" />
    <g v-click="1">
      <circle cx="160" cy="190" r="6" fill="#64748b" opacity="0.35" />
      <circle cx="300" cy="200" r="6" fill="#64748b" opacity="0.35" />
      <text x="240" y="248" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Delete points</text>
    </g>
  </g>
  <g v-click="2">
    <rect x="500" y="30" width="380" height="220" rx="12" fill="rgba(21,35,56,0.92)" stroke="#5eead4" stroke-width="2" />
    <text x="690" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Merged parent leaf</text>
    <circle cx="620" cy="140" r="8" fill="#f4c14a" />
    <circle cx="760" cy="150" r="8" fill="#f4c14a" />
    <text x="690" y="210" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">Combined count ≤ capacity</text>
  </g>
</svg>

<!--
<div dir="rtl">

حذف مثل درج، اول برگ حاوی نقطه رو پیدا می‌کنه و نقطه رو از اون برمی‌داره. بعد اگه چهار برگ خواهر و برادر با هم اون‌قدر نقطه داشته باشن که داخل ظرفیت یه برگ جا بشن، می‌تونید اون‌ها رو ادغام کنید و دوباره به یه برگ والد تبدیل بشن.

ادغام درخت رو بعد از کاهش تراکم جمع‌وجور نگه می‌داره. بدون ادغام، ساختار بعد از حذف‌های زیاد بیش از حد ریز و پرهزینه می‌مونه. این نیمه‌ی متقارن شکافتـنه. رشد وقتی شلوغ می‌شه، جمع شدن وقتی خلوت می‌شه.

</div>
-->

---
layout: default
class: sc
section: Updates
---

<div class="sc-kicker">Updates</div>
<h1 style="font-size:1.8rem">Moving Objects Make Maintenance Harder</h1>
<div class="sc-lead">Same leaf · Different leaf · Ignore GPS noise · Drop stale drivers</div>

<svg viewBox="0 0 920 285" class="sc-svg">
  <rect x="40" y="20" width="520" height="250" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
  <line x1="300" y1="20" x2="300" y2="270" stroke="#2a3f5c" stroke-width="2" />
  <line x1="40" y1="145" x2="560" y2="145" stroke="#2a3f5c" stroke-width="2" />
  <g v-click="1">
    <circle cx="180" cy="90" r="10" fill="#7dd3fc" />
    <circle cx="210" cy="100" r="6" fill="rgba(125,211,252,0.35)" />
    <text x="180" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">Same leaf → update coords</text>
  </g>
  <g v-click="2">
    <path d="M180 200 C 220 180, 260 220, 360 210" fill="none" stroke="#f4c14a" stroke-width="2.2" />
    <polygon points="360,210 348,204 348,216" fill="#f4c14a" />
    <circle cx="180" cy="200" r="8" fill="#64748b" />
    <circle cx="380" cy="210" r="10" fill="#f4c14a" />
    <text x="280" y="250" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Different leaf → remove + insert</text>
  </g>
  <g>
    <rect x="600" y="30" width="280" height="230" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" />
    <text x="740" y="65" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Ops shortcuts</text>
    <text x="740" y="105" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">ID → leaf map</text>
    <text x="740" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Ignore tiny GPS noise</text>
    <text x="740" y="175" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Drop stale drivers</text>
    <text x="740" y="210" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Rebuild periodically</text>
    <text x="740" y="240" text-anchor="middle" fill="#93a6bd" style="font-size:12px">or simpler fixed grid</text>
  </g>
</svg>

<!--
<div dir="rtl">

اشیای متحرک، مثل راننده‌هایی که هر چند ثانیه موقعیت می‌فرستن، نگهداری رو سخت می‌کنن. اگه راننده داخل همون برگ بمونه، کافیه مختصات رو درجا به‌روز کنید. اگه از مرز برگ رد بشه، باید حذف از برگ قبلی و درج تو برگ جدید انجام بشه. و این می‌تونه زنجیره‌ای از شکافتن و ادغام راه بندازه.

یه نقشه‌ی اختیاری از ⁨ID⁩ راننده به برگ، پیدا کردن برگ فعلی رو سریع‌تر می‌کنه. حرکت‌های خیلی کوچیک ناشی از نویز ⁨GPS⁩ رو می‌تونید نادیده بگیرید. راننده‌هایی که دیگه گزارش نمی‌دن رو باید از ایندکس حذف کنید. گاهی بازسازی دوره‌ای کل درخت، یا حتی انتخاب یه شبکه‌ی ساده‌تر مثل ⁨Geohash⁩ برای به‌روزرسانی‌های خیلی مکرر، عملی‌تره. این رو از درس ⁨Geohash⁩ وارد نمی‌کنیم. فقط به‌عنوان گزینه‌ی ساده‌تر شبکه‌ی ثابت از خود فصل.

</div>
-->

---
layout: default
class: sc
section: Scale
---

<div class="sc-kicker">Scale</div>
<h1 style="font-size:1.85rem">A Nearby Search Service at Scale</h1>
<div class="sc-lead">Database → in-memory index · Quadtree: IDs + coordinates · Fetch details</div>

<svg viewBox="0 0 920 285" class="sc-svg">
  <rect x="40" y="70" width="180" height="100" rx="12" fill="rgba(21,35,56,0.95)" stroke="#f4c14a" />
  <text x="130" y="115" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Places DB</text>
  <text x="130" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">full details</text>
  <text x="250" y="125" fill="#93a6bd" style="font-size:22px">→</text>
  <rect x="280" y="55" width="240" height="130" rx="12" fill="rgba(21,35,56,0.95)" stroke="#5eead4" stroke-width="2" />
  <text x="400" y="95" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">In-memory quadtree</text>
  <text x="400" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" font-weight="700">IDs + coordinates</text>
  <text x="400" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">compact location index</text>
  <text x="550" y="125" fill="#93a6bd" style="font-size:22px">→</text>
  <rect x="590" y="40" width="140" height="70" rx="10" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
  <text x="660" y="70" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Nearby query</text>
  <text x="660" y="92" text-anchor="middle" fill="#93a6bd" style="font-size:12px">returns IDs</text>
  <text x="750" y="125" fill="#93a6bd" style="font-size:22px">→</text>
  <rect x="780" y="70" width="120" height="100" rx="12" fill="rgba(21,35,56,0.95)" stroke="#fb7185" />
  <text x="840" y="115" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Cache / DB</text>
  <text x="840" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">place details</text>
  <text x="460" y="240" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Startup load · query path resolves IDs to details</text>
  <text x="460" y="268" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">~100M places may fit in a few GB · estimate, not a guarantee</text>
</svg>

<!--
<div dir="rtl">

تو مقیاس سرویس، معمولاً موقع راه‌اندازی مکان‌ها رو از ⁨database⁩ می‌خونید و یه ایندکس تو حافظه می‌سازید. داخل ⁨quadtree⁩ داده رو جمع‌وجور نگه می‌دارید. شناسه و مختصات. جزئیات کامل مکان، نام، آدرس، امتیاز، تو ذخیره‌ی معمولی یا ⁨cache⁩ می‌مونه.

کوئری نزدیک، شناسه‌ها رو برمی‌گردونه. بعد با اون شناسه‌ها جزئیات رو از ⁨cache⁩ یا ⁨database⁩ می‌گیرید. منبع تخمین می‌زنه که صد میلیون مکان، بسته به پیاده‌سازی، ممکنه تو چند گیگابایت جا بشه. این رو به‌عنوان رقم حافظه‌ی جهانی تکرار نکنید. فقط شهود مقیاس فصله.

</div>
-->

---
layout: default
class: sc
section: Scale
---

<div class="sc-kicker">Scale</div>
<h1 style="font-size:1.85rem">Replicas, Regions, and Boundary Queries</h1>
<div class="sc-lead">Replicate the tree · Partition by region; query every overlapping server</div>

<svg viewBox="0 0 920 285" class="sc-svg">
  <g>
    <rect x="40" y="30" width="280" height="100" rx="12" fill="rgba(21,35,56,0.95)" stroke="#5eead4" />
    <text x="180" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Replica A</text>
    <text x="180" y="98" text-anchor="middle" fill="#93a6bd" style="font-size:12px">full tree copy</text>
    <rect x="40" y="150" width="280" height="100" rx="12" fill="rgba(21,35,56,0.95)" stroke="#5eead4" />
    <text x="180" y="190" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Replica B</text>
    <text x="180" y="218" text-anchor="middle" fill="#93a6bd" style="font-size:12px">full tree copy</text>
  </g>
  <g>
    <rect x="380" y="30" width="500" height="220" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
    <text x="630" y="58" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Regional partitions</text>
    <rect x="420" y="80" width="160" height="140" rx="8" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="500" y="150" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Dense city</text>
    <text x="500" y="172" text-anchor="middle" fill="#93a6bd" style="font-size:11px">smaller region</text>
    <rect x="610" y="80" width="240" height="140" rx="8" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="2" />
    <text x="730" y="150" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Rural</text>
    <text x="730" y="172" text-anchor="middle" fill="#93a6bd" style="font-size:11px">larger region</text>
    <!-- boundary query -->
    <rect x="540" y="110" width="120" height="70" rx="4" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2" stroke-dasharray="5 3" />
    <text x="600" y="250" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Boundary query → both servers</text>
  </g>
</svg>

<!--
<div dir="rtl">

مقیاس افقی دو شکل رایج داره. اول: کپی کامل درخت روی چند نمونه سرویس برای تحمل بار خوندن. دوم: پارتیشن‌بندی جغرافیایی. هر سرور مسئول یه ناحیه‌ست.

اگه ناحیه‌ی جستجو روی مرز پارتیشن بیفته، باید همه‌ی سرورهایی رو که ناحیه‌شون با جستجو هم‌پوشانی داره صدا بزنید و نتیجه‌ها رو ادغام کنید. پارتیشن‌ها لازم نیست هم‌اندازه باشن. شهر پرترافیک می‌تونه ناحیه‌ی کوچیک‌تر بگیره و روستا ناحیه‌ی بزرگ‌تر. هدف متعادل کردن ترافیکه، نه مساحت روی نقشه.

</div>
-->

---
layout: default
class: sc
section: Variants
---

<div class="sc-kicker">Variants</div>
<h1 style="font-size:1.95rem">Variants of Quad Trees</h1>

<div class="sc-grid-2 mt-3" style="gap:0.75rem">
  <div class="sc-card" style="padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#99f6e4">Region / PR quadtree</div>
    <div class="sc-card-sub mt-2">Center-split equal quadrants · leaves store points</div>
  </div>
  <div class="sc-card" style="padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#fde68a">Point quadtree</div>
    <div class="sc-card-sub mt-2">Split depends on inserted points and order</div>
  </div>
  <div class="sc-card" style="padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#bae6fd">Octree</div>
    <div class="sc-card-sub mt-2">3D cubes · eight children</div>
  </div>
  <div class="sc-card" style="padding:0.85rem 1rem">
    <div class="sc-card-title" style="font-size:1.15rem; color:#fecaca">Loose quadtree</div>
    <div class="sc-card-sub mt-2">Slightly overlapping child regions · moving objects</div>
  </div>
</div>

<svg viewBox="0 0 920 120" class="sc-svg mt-2">
  <!-- region -->
  <rect x="40" y="10" width="90" height="90" fill="none" stroke="#5eead4" stroke-width="1.8" />
  <line x1="85" y1="10" x2="85" y2="100" stroke="#5eead4" /><line x1="40" y1="55" x2="130" y2="55" stroke="#5eead4" />
  <text x="85" y="118" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="700">Region/PR</text>
  <!-- point -->
  <rect x="200" y="10" width="90" height="90" fill="none" stroke="#f4c14a" stroke-width="1.8" />
  <line x1="245" y1="10" x2="245" y2="100" stroke="#f4c14a" /><line x1="200" y1="48" x2="290" y2="48" stroke="#f4c14a" />
  <circle cx="245" cy="48" r="4" fill="#f4c14a" />
  <text x="245" y="118" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="700">Point</text>
  <!-- octree hint -->
  <rect x="400" y="20" width="70" height="70" fill="none" stroke="#7dd3fc" stroke-width="1.8" />
  <path d="M400 20 L430 5 L500 5 L470 20 Z" fill="none" stroke="#7dd3fc" />
  <path d="M470 20 L500 5 L500 75 L470 90 Z" fill="none" stroke="#7dd3fc" />
  <text x="450" y="118" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="700">Octree</text>
  <!-- loose -->
  <rect x="600" y="18" width="70" height="70" fill="none" stroke="#fb7185" stroke-width="1.6" />
  <rect x="630" y="28" width="70" height="70" fill="none" stroke="#fb7185" stroke-width="1.6" stroke-dasharray="4 3" />
  <text x="650" y="118" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">Loose overlap</text>
</svg>

<!--
<div dir="rtl">

اون‌چه تا اینجا ساختیم ⁨region quadtree⁩ ـه. وقتی برگ‌ها نقطه نگه می‌دارن، بهش ⁨point-region⁩ یا ⁨PR quadtree⁩ هم می‌گن. شکافتن از مرکز به چهار ربع مساوی.

تو ⁨point quadtree⁩ شکل تقسیم به نقطه‌های درج‌شده و ترتیب درج وابسته‌ست. ⁨Octree⁩ نسخه‌ی سه‌بعدی‌ـه. مکعب به هشت فرزند شکافته می‌شه. ⁨Loose quadtree⁩ ناحیه‌های فرزند رو یه کم هم‌پوشان می‌کنه. برای اشیای متحرک و تشخیص برخورد مفیده، چون جابه‌جایی‌های کوچیک کمتر باعث پرش بین برگ‌ها می‌شن.

</div>
-->

---
layout: default
class: sc
section: Use Cases
---

<div class="sc-kicker">Use Cases</div>
<h1 style="font-size:1.95rem">Where Quad Trees Are Used</h1>

<div class="mt-3" style="display:grid; grid-template-columns:repeat(5,1fr); gap:0.55rem">
  <div class="sc-card" style="padding:0.75rem; text-align:center">
    <svg viewBox="0 0 80 50" class="sc-svg"><circle cx="40" cy="25" r="16" fill="none" stroke="#5eead4" stroke-dasharray="3 2"/><circle cx="40" cy="25" r="4" fill="#7dd3fc"/><circle cx="52" cy="18" r="3" fill="#f4c14a"/></svg>
    <div class="sc-card-title" style="font-size:0.95rem; margin-top:0.3rem">Nearby search</div>
  </div>
  <div class="sc-card" style="padding:0.75rem; text-align:center">
    <svg viewBox="0 0 80 50" class="sc-svg"><rect x="18" y="12" width="20" height="20" fill="rgba(251,113,133,0.3)" stroke="#fb7185"/><rect x="32" y="20" width="20" height="20" fill="rgba(244,193,74,0.3)" stroke="#f4c14a"/></svg>
    <div class="sc-card-title" style="font-size:0.95rem; margin-top:0.3rem">Collision detection</div>
  </div>
  <div class="sc-card" style="padding:0.75rem; text-align:center">
    <svg viewBox="0 0 80 50" class="sc-svg"><rect x="10" y="5" width="60" height="40" fill="none" stroke="#7dd3fc"/><line x1="40" y1="5" x2="40" y2="45" stroke="#7dd3fc"/><line x1="10" y1="25" x2="70" y2="25" stroke="#7dd3fc"/></svg>
    <div class="sc-card-title" style="font-size:0.95rem; margin-top:0.3rem">Map tiles / quadkey</div>
  </div>
  <div class="sc-card" style="padding:0.75rem; text-align:center">
    <svg viewBox="0 0 80 50" class="sc-svg"><rect x="15" y="8" width="50" height="34" rx="4" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/><text x="40" y="30" text-anchor="middle" fill="#99f6e4" style="font-size:10px" font-weight="800">SP-GiST</text></svg>
    <div class="sc-card-title" style="font-size:0.95rem; margin-top:0.3rem">Spatial indexes</div>
  </div>
  <div class="sc-card" style="padding:0.75rem; text-align:center">
    <svg viewBox="0 0 80 50" class="sc-svg"><rect x="12" y="8" width="56" height="34" fill="none" stroke="#f4c14a"/><rect x="40" y="8" width="28" height="17" fill="rgba(244,193,74,0.25)" stroke="#f4c14a"/></svg>
    <div class="sc-card-title" style="font-size:0.95rem; margin-top:0.3rem">Image compression</div>
  </div>
</div>

<!--
<div dir="rtl">

پنج کاربرد فصل رو مرور کنید. جستجوی نزدیک برای سرویس مکان و راننده. تشخیص برخورد تو بازی‌ها برای اشیای نزدیک یا هم‌پوشان. کاشی‌های نقشه با تقسیم بازگشتی. تو ⁨Bing Maps⁩ مسیر ربع‌ها به صورت ⁨quadkey⁩ ذخیره می‌شه. تو ⁨PostgreSQL⁩، ایندکس‌های نقطه‌ای مبتنی بر ⁨quadtree⁩ تو خانواده‌ی ⁨SP-GiST⁩ اومدن. همون‌طور که منبع گفته. تو فشرده‌سازی تصویر، ناحیه‌های یکنواخت درشت می‌مونن و ناحیه‌های پرجزئیات ریزتر شکافته می‌شن. همون ایده‌ی جزئیات فقط جایی که لازمه.

</div>
-->

---
layout: default
class: sc
section: Implementation
---

<div class="sc-kicker">Implementation</div>
<h1 style="font-size:1.75rem">Implementation Mechanics and Coordinate Caution</h1>

<div class="sc-grid-2 mt-2" style="gap:0.85rem; align-items:start">
  <div style="display:flex; flex-direction:column; gap:0.5rem">
    <div class="sc-card" style="padding:0.7rem 1rem">
      <div class="sc-card-title" style="font-size:1.05rem">Store to capacity → split → redistribute</div>
    </div>
    <div class="sc-card" style="padding:0.7rem 1rem">
      <div class="sc-card-title" style="font-size:1.05rem">Stop at <span class="sc-mono">max_depth</span></div>
    </div>
    <div class="sc-card" style="padding:0.7rem 1rem">
      <div class="sc-card-title" style="font-size:1.05rem">Radius = bounding box + exact distance</div>
    </div>
  </div>
  <div class="sc-card" style="padding:1rem; border-color:rgba(244,193,74,0.5); background:rgba(244,193,74,0.08)">
    <div class="sc-card-title" style="color:#fde68a">Coordinate caution</div>
    <div class="mt-3" style="display:flex; flex-direction:column; gap:0.55rem; font-size:1.02rem; color:#eaf0f8; font-weight:600">
      <div>Degrees are not meters</div>
      <div>Local projection for small searches</div>
      <div>Spherical index or geospatial DB type for global geography</div>
    </div>
  </div>
</div>

<!--
<div dir="rtl">

مکانیک پیاده‌سازی آموزشی فصل رو بدون بازسازی کد ⁨TypeScript⁩ جمع کنید. تا ظرفیت ذخیره کنید، بشکنید و ⁨redistribute⁩ کنید. تو ⁨max_depth⁩ متوقف شید. برای شعاع، اول جعبه‌ی محدودکننده، بعد فاصله‌ی دقیق.

هشدار مختصات رو جدی بگیرید. درجه‌های ⁨latitude⁩ و ⁨longitude⁩ متر یکنواخت نیستن. فاصله‌ی طول جغرافیایی نزدیک قطب‌ها کوچیک‌تر می‌شه. برای خیلی از جستجوهای محلی کوچک، منبع یه تصویر تخت مختصات محلی رو پیشنهاد می‌کنه. برای جغرافیا تو مقیاس جهانی، ایندکس کروی یا نوع ⁨geospatial⁩ دیتابیس مناسب‌تره. این رو با اختراع ⁨API⁩ یا بنچمارک قاطی نکنید. فقط محدودیت واحد رو بگید.

</div>
-->

---
layout: default
class: sc
section: Fit
---

<div class="sc-kicker">Choosing an Index</div>
<h1 style="font-size:1.7rem">When a Quadtree Fits — and When It Does Not</h1>

<div class="mt-3" style="display:grid; grid-template-columns:1fr 1fr; gap:0.65rem">
  <div class="sc-card" style="padding:0.85rem 1rem; border-color:rgba(94,234,212,0.4)">
    <div class="sc-card-title" style="color:#99f6e4">Quadtree</div>
    <div class="sc-card-sub mt-2">Strength: uneven points, in-memory nearby</div>
    <div class="muted mt-2" style="font-size:0.9rem">Limit: frequent moves · shapes less convenient</div>
  </div>
  <div class="sc-card" style="padding:0.85rem 1rem; border-color:rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="color:#fde68a">Geohash</div>
    <div class="sc-card-sub mt-2">Strength: simpler fixed grid, frequent updates</div>
    <div class="muted mt-2" style="font-size:0.9rem">Limit: even-ish density preferred · boundaries</div>
  </div>
  <div class="sc-card" style="padding:0.85rem 1rem; border-color:rgba(251,113,133,0.4)">
    <div class="sc-card-title" style="color:#fecaca">R-tree</div>
    <div class="sc-card-sub mt-2">Strength: rectangles, polygons, overlap</div>
    <div class="muted mt-2" style="font-size:0.9rem">Limit: heavier than a point-only tree</div>
  </div>
  <div class="sc-card" style="padding:0.85rem 1rem; border-color:rgba(125,211,252,0.4)">
    <div class="sc-card-title" style="color:#bae6fd">S2 / H3</div>
    <div class="sc-card-sub mt-2">Strength: more globally consistent cells</div>
    <div class="muted mt-2" style="font-size:0.9rem">Limit: more complexity</div>
  </div>
</div>

<!--
<div dir="rtl">

تصمیم رو کاربردی بگیرید. ⁨Quadtree⁩ وقتی نقطه‌ها نامتوازنن و جستجوی نزدیک تو حافظه می‌خواید خوب می‌شینه. ولی به‌روزرسانی مکرر و ایندکس شکل‌ها کمتر راحتن. ⁨Geohash⁩ گزینه‌ی شبکه‌ی ثابت ساده‌تر برای توزیع یکنواخت‌تر و به‌روزرسانی‌های پرتکراره. ⁨R-tree⁩ برای مستطیل، چندضلعی و هم‌پوشانیه. ⁨S2⁩ و ⁨H3⁩ پوشش سلولی جهانی یکدست‌تری می‌دن ولی پیچیده‌ترن.

اگه از قبل ⁨PostGIS⁩ یا دیتابیس مکانی دیگه‌ای دارید، شاید اصلاً به ⁨quadtree⁩ سفارشی نیاز نباشه. از ایندکس آماده‌ی همون سیستم استفاده کنید.

</div>
-->

---
layout: default
class: sc
section: Recap
---

<div class="sc-kicker">Recap</div>
<h1 style="font-size:1.75rem">Split Dense Regions · Prune · Verify Distance</h1>
<div class="sc-lead">Which setting bounds split depth? What changes when points move often?</div>

<svg viewBox="0 0 920 250" class="sc-svg">
  <rect x="40" y="20" width="280" height="200" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
  <text x="180" y="48" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">1. Split dense</text>
  <line x1="180" y1="60" x2="180" y2="200" stroke="#2a3f5c" />
  <line x1="60" y1="130" x2="300" y2="130" stroke="#2a3f5c" />
  <line x1="240" y1="60" x2="240" y2="130" stroke="#5eead4" />
  <line x1="180" y1="95" x2="300" y2="95" stroke="#5eead4" />
  <g fill="#f4c14a"><circle cx="210" cy="78" r="3"/><circle cx="260" cy="80" r="3"/><circle cx="275" cy="110" r="3"/></g>
  <rect x="340" y="20" width="280" height="200" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
  <text x="480" y="48" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">2. Prune branches</text>
  <rect x="390" y="70" width="100" height="80" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-dasharray="5 3" />
  <line x1="420" y1="170" x2="500" y2="200" stroke="#fb7185" stroke-width="2" />
  <line x1="500" y1="170" x2="420" y2="200" stroke="#fb7185" stroke-width="2" />
  <text x="480" y="195" text-anchor="middle" fill="#fecaca" style="font-size:11px" font-weight="700">skip</text>
  <rect x="640" y="20" width="240" height="200" rx="12" fill="rgba(21,35,56,0.92)" stroke="#2a3f5c" />
  <text x="760" y="48" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">3. Exact matches</text>
  <circle cx="760" cy="120" r="50" fill="none" stroke="#5eead4" stroke-dasharray="5 3" />
  <circle cx="740" cy="110" r="6" fill="#34d399" />
  <circle cx="800" cy="90" r="6" fill="#fb7185" />
  <text x="760" y="195" text-anchor="middle" fill="#93a6bd" style="font-size:11px">keep ≤ radius</text>
</svg>

<!--
<div dir="rtl">

جمع‌بندی. فضا رو جایی که شلوغه بشکنید. شاخه‌های بدون هم‌پوشانی رو هرس کنید. کاندیداها رو با فاصله‌ی دقیق غربال کنید. جستجوی نزدیک‌ترین‌ها با صف اولویت و شرط توقف در برابر دهمین نتیجه کار می‌کنه. ظرفیت برگ و ⁨max_depth⁩ دو تا پیچ تنظیم حیاتی‌ان.

یه لحظه خودتون جواب بدید. کدوم تنظیم عمق شکافتن رو محدود می‌کنه؟ وقتی نقطه‌های زیاد جابه‌جا می‌شن چی عوض می‌شه؟

جواب: ⁨max_depth⁩ جلوی شکافتن بی‌پایان برای نقطه‌های منطبق رو می‌گیره. جابه‌جایی مکرر هزینه‌ی به‌روزرسانی رو بالا می‌بره و ممکنه ایندکس ساده‌تر یا بازسازی دوره‌ای رو ترجیح بدید.

مرسی که همراه بودید.

</div>
-->
