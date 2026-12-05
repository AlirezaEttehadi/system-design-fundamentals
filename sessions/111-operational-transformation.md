---
theme: default
title: Operational Transformation
info: |
  Operational Transformation — System Design Fundamentals, Session 111.
  A Persian-narrated educational video covering concurrent document editing,
  why naive sync strategies fail, insert/delete operations, the cat and hello
  examples, the transform function, TP1 and TP2, central-server revisions,
  client pending/buffer flow, rich text, cursors and undo, real-world OT uses,
  OT versus CRDTs, trade-offs, and when to use a well-tested library.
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
  ogTitle: Operational Transformation
  ogDescription: How concurrent edits stay consistent
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 111</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Collaborative Systems</div>
<h1 style="font-size: 2.35rem; line-height: 1.08">Operational<br><span style="color:#f4c14a">Transformation</span></h1>
<div class="mt-4 text-xl muted leading-snug">How concurrent edits<br>stay consistent</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 320" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="20" y="40" width="150" height="100" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="2" />
    <text x="95" y="78" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Alice</text>
    <text x="95" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:12px">local edit now</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="290" y="40" width="150" height="100" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="2" />
    <text x="365" y="78" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Bob</text>
    <text x="365" y="108" text-anchor="middle" fill="#93a6bd" style="font-size:12px">local edit now</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <line x1="95" y1="140" x2="230" y2="200" stroke="#2a3f5c" stroke-width="2" />
    <line x1="365" y1="140" x2="230" y2="200" stroke="#2a3f5c" stroke-width="2" />
    <rect x="145" y="200" width="170" height="70" rx="16" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="2.2" />
    <text x="230" y="232" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Server</text>
    <text x="230" y="255" text-anchor="middle" fill="#93a6bd" style="font-size:12px">then synchronize</text>
  </g>
  <g class="sc-in" style="--d:.4s">
    <rect x="90" y="285" width="280" height="28" rx="8" fill="rgba(52,211,153,0.12)" stroke="rgba(52,211,153,0.4)" />
    <text x="230" y="304" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Same document · concurrent edits</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام و خوش آمدید به جلسه‌ی صد و یازدهم از مجموعه‌ی ⁨System Design Fundamentals⁩. موضوع این ویدیو ⁨Operational Transformation⁩ یا همان ⁨OT⁩ است: چطور ویرایش‌های هم‌زمان روی یک سند، بدون از دست رفتن نیت کاربران، سازگار می‌مانند.

ایده‌ی مرکزی ساده است: هر کلاینت تغییر خودش را فوراً محلی اعمال می‌کند تا تایپ کردن حس تأخیر ندهد؛ وقتی عملیات کاربر دیگر می‌رسد، ⁨OT⁩ آن را طوری تنظیم می‌کند که تغییراتِ از قبل اعمال‌شده را در نظر بگیرد. در حدود دوازده تا پانزده دقیقه‌ی آینده از مسئله‌ی ویرایش مشارکتی شروع می‌کنیم، مثال‌های ⁨cat⁩ و ⁨hello⁩ را می‌بینیم، سپس ⁨TP1⁩، ⁨TP2⁩، نقش سرور مرکزی، و مقایسه‌ی ⁨OT⁩ با ⁨CRDT⁩ را مرور می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Problem
---

<div class="sc-kicker">Problem</div>

# The Collaborative Editing Problem

<div class="sc-lead">Local responsiveness creates a synchronization challenge.</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.2rem; color:#99f6e4">Alice edits locally</div>
    <div class="sc-card-sub mt-2">Typing appears immediately</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:1rem; border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.2rem; color:#fde68a">Bob edits locally</div>
    <div class="sc-card-sub mt-2">Same expectation on his copy</div>
  </div>
</div>

<svg viewBox="0 0 920 170" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.2s">
    <rect x="40" y="20" width="240" height="60" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="160" y="56" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="700">Network delay</text>
    <text x="295" y="56" fill="#93a6bd" style="font-size:22px">→</text>
    <rect x="330" y="20" width="260" height="60" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="460" y="56" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="700">Different document states</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="120" y="105" width="300" height="50" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="270" y="136" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Preserve intent</text>
    <rect x="460" y="105" width="300" height="50" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" />
    <text x="610" y="136" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Same final document</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

کاربر انتظار دارد تایپ‌کردنش فوراً روی صفحه دیده شود—نه اینکه منتظر سرور بماند. اما به‌روزرسانی‌ها از شبکه عبور می‌کنند؛ بنابراین وقتی عملیات کاربر دیگر می‌رسد، ممکن است بر اساس نسخه‌ی قدیمی‌تری از سند ساخته شده باشد.

سیستم باید دو چیز را هم‌زمان حفظ کند: نیت هر ویرایش، و توافق نهایی همه‌ی کپی‌ها. این همان تنش اصلی ویرایش مشارکتی است—پاسخ‌دهی محلی در برابر همگام‌سازی دیرهنگام.

</div>
-->

---
layout: default
class: sc
section: Alternatives
---

<div class="sc-kicker">Alternatives</div>

# Simple Approaches and Their Problems

<div class="sc-lead">Basic synchronization strategies have important limitations.</div>

<table class="sc-table mt-3 sc-in" style="--d:.08s; font-size:1.1rem">
  <thead>
    <tr>
      <th>Approach</th>
      <th>Problem</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td style="color:#99f6e4">Lock the document</td>
      <td>Only one person edits at a time</td>
    </tr>
    <tr>
      <td style="color:#fde68a">Last write wins</td>
      <td>One user can overwrite another’s work</td>
    </tr>
    <tr>
      <td style="color:#c7d2fe">Send operations</td>
      <td>Concurrent operations can still be incorrect</td>
    </tr>
  </tbody>
</table>

<div class="sc-grid-3 mt-4" style="gap:0.75rem">
  <div class="sc-card sc-in" style="--d:.16s; padding:0.9rem; text-align:center">
    <div class="sc-card-title" style="font-size:1.1rem">Lock</div>
    <div class="sc-card-sub mt-2">Serial editing</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.9rem; text-align:center; border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.1rem; color:#fde68a">Replace document</div>
    <div class="sc-card-sub mt-2">Last write wins</div>
  </div>
  <div class="sc-card sc-in" style="--d:.24s; padding:0.9rem; text-align:center; border-color: rgba(165,180,252,0.4)">
    <div class="sc-card-title" style="font-size:1.1rem; color:#c7d2fe">Operation message</div>
    <div class="sc-card-sub mt-2">Better start · still incomplete</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

سه راه‌حل ساده محدودیت‌های مهمی دارند. قفل کردن سند اجازه می‌دهد فقط یک نفر در هر لحظه ویرایش کند؛ ویرایش هم‌زمان از بین می‌رود. ⁨Last write wins⁩ ممکن است کار یک کاربر را با نسخه‌ی دیگری جایگزین کند. فرستادن عملیات به‌جای کل سند بعد از هر کلید، شروع بهتری است—اما به‌تنهایی مشکل ویرایش‌های هم‌زمان را حل نمی‌کند.

در اسلاید بعد می‌بینیم چرا موقعیت کاراکترها در عملیات می‌تواند کهنه شود.

</div>
-->

---
layout: default
class: sc
section: Operations
---

<div class="sc-kicker">Operations</div>

# Edits as Operations

<div class="sc-lead">Text edits can be represented as small insert and delete operations.</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.2rem; color:#99f6e4">Insert</div>
    <div class="sc-mono mt-3" style="font-size:1.15rem; color:#fde68a">character + position</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:1rem; border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.2rem; color:#fde68a">Delete</div>
    <div class="sc-mono mt-3" style="font-size:1.15rem; color:#fde68a">position</div>
  </div>
</div>

<svg viewBox="0 0 920 180" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.2s">
    <text x="80" y="40" fill="#93a6bd" style="font-size:14px">Document positions</text>
    <rect x="80" y="60" width="70" height="70" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="115" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:22px" font-weight="800" class="sc-mono">c</text>
    <text x="115" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">0</text>
    <rect x="165" y="60" width="70" height="70" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="200" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:22px" font-weight="800" class="sc-mono">a</text>
    <text x="200" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">1</text>
    <rect x="250" y="60" width="70" height="70" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="285" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size:22px" font-weight="800" class="sc-mono">t</text>
    <text x="285" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:12px">2</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="420" y="45" width="440" height="100" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="640" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">Example: insert "h" at position 1</text>
    <text x="640" y="118" text-anchor="middle" fill="#93a6bd" style="font-size:14px">Positions refer to a specific document state</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

به‌جای فرستادن کل سند، ویرایشگر می‌تواند تغییرات را به‌صورت عملیات فشرده بیان کند: درج یک کاراکتر در یک موقعیت، یا حذف کاراکتر در یک موقعیت.

نکته‌ی حیاتی این است که موقعیت به وضعیت سند در لحظه‌ی ساخت عملیات اشاره دارد. اگر قبل از رسیدن عملیات، سند عوض شده باشد، همان عدد ممکن است دیگر کاراکتر مورد نظر را نشان ندهد. همین کهنگی موقعیت‌ها، ریشه‌ی مشکل ویرایش هم‌زمان است.

</div>
-->

---
layout: default
class: sc
section: Divergence
---

<div class="sc-kicker">Divergence</div>

# Concurrent Edits on “cat”

<div class="sc-lead">Untransformed operations can target the wrong character.</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <text x="460" y="28" text-anchor="middle" fill="#93a6bd" style="font-size:15px">Start: <tspan fill="#eaf0f8" font-weight="800" class="sc-mono">cat</tspan></text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="40" y="50" width="400" height="200" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
    <text x="240" y="85" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Alice</text>
    <text x="240" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">insert "h" at 1 → <tspan fill="#fde68a" font-weight="800" class="sc-mono">chat</tspan></text>
    <text x="240" y="160" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">applies delete at 2 → <tspan fill="#fecaca" font-weight="800" class="sc-mono">cht</tspan></text>
    <text x="240" y="205" text-anchor="middle" fill="#fda4af" style="font-size:13px">t was intended · got a instead</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="480" y="50" width="400" height="200" rx="16" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" />
    <text x="680" y="85" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Bob</text>
    <text x="680" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">delete at 2 → <tspan fill="#fde68a" font-weight="800" class="sc-mono">ca</tspan></text>
    <text x="680" y="160" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">applies insert at 1 → <tspan fill="#fecaca" font-weight="800" class="sc-mono">cha</tspan></text>
    <text x="680" y="205" text-anchor="middle" fill="#fda4af" style="font-size:13px">Result: copies differ</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مثال منبع را قدم‌به‌قدم مرور کنیم. سند با ⁨cat⁩ شروع می‌شود. آلیس در موقعیت ۱ حرف ⁨h⁩ را درج می‌کند و سندش می‌شود ⁨chat⁩. باب در موقعیت ۲ حذف می‌کند تا ⁨t⁩ را بردارد و سندش می‌شود ⁨ca⁩.

بدون تبدیل، وقتی حذف باب روی سند آلیس اعمال شود، موقعیت ۲ دیگر ⁨t⁩ نیست—حالا کاراکتر دیگری است؛ آلیس به ⁨cht⁩ می‌رسد. باب هم درج آلیس را در موقعیت ۱ اعمال می‌کند و به ⁨cha⁩ می‌رسد. دو کپی از هم جدا می‌شوند.

</div>
-->

---
layout: default
class: sc
section: Idea
---

<div class="sc-kicker">Idea</div>

# What OT Changes

<div class="sc-lead">OT transforms an incoming operation so it still matches its original intent.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="20" width="280" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="180" y="50" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Bob's original</text>
    <text x="180" y="72" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" class="sc-mono">delete at 2</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="340" y="20" width="280" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="480" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Alice's local change</text>
    <text x="480" y="72" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" class="sc-mono">insert at 1</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <text x="650" y="58" fill="#93a6bd" style="font-size:22px">→</text>
    <rect x="680" y="20" width="200" height="70" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="780" y="50" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Transformed</text>
    <text x="780" y="72" text-anchor="middle" fill="#eaf0f8" style="font-size:14px" class="sc-mono">delete at 3</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="160" y="120" width="600" height="110" rx="16" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="460" y="160" text-anchor="middle" fill="#93a6bd" style="font-size:14px">Insertion shifts intended t: position 2 → 3</text>
    <text x="460" y="200" text-anchor="middle" fill="#a7f3d0" style="font-size:18px" font-weight="800">Preserve both edits · Converge on <tspan class="sc-mono" fill="#fde68a">cha</tspan></text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨OT⁩ عملیات باب را بدون تغییر اعمال نمی‌کند. چون آلیس قبل از آن موقعیت درج کرده، حذف را طوری جابه‌جا می‌کند که هنوز همان کاراکترِ مورد نظر باب حذف شود و درج آلیس هم بماند. هر دو کپی به ⁨cha⁩ می‌رسند.

به‌گفته‌ی منبع، ⁨OT⁩ در سال ۱۹۸۹ توسط ⁨Clarence Ellis⁩ و ⁨Simon Gibbs⁩ در کارشان روی ⁨GROVE⁩ معرفی شد. جزئیات تاریخی بیشتری لازم نیست—ایده‌ی اصلی همان تنظیم عملیات ورودی برای حفظ نیت است.

</div>
-->

---
layout: default
class: sc
section: Transform
---

<div class="sc-kicker">Transform</div>

# The Transform Function

<div class="sc-lead">A transform function adjusts one operation against another concurrent operation.</div>

<div class="sc-card sc-in mt-1" style="--d:.08s; padding:0.85rem 1.1rem; text-align:center">
  <div class="sc-mono" style="font-size:1.35rem; color:#fde68a">transform(A, B)</div>
  <div class="sc-card-sub mt-2">A and B start from the same document state · Adjust A so it can apply after B</div>
</div>

<svg viewBox="0 0 920 190" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.16s">
    <rect x="20" y="20" width="280" height="150" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="160" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Insert before</text>
    <text x="160" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">your position</text>
    <text x="160" y="135" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">→ shift right</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="320" y="20" width="280" height="150" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="460" y="60" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Delete before</text>
    <text x="460" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">your position</text>
    <text x="460" y="135" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">→ shift left</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="620" y="20" width="280" height="150" rx="16" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" />
    <text x="760" y="60" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Change later</text>
    <text x="760" y="95" text-anchor="middle" fill="#eaf0f8" style="font-size:15px">in the document</text>
    <text x="760" y="135" text-anchor="middle" fill="#c7d2fe" style="font-size:16px" font-weight="800">usually no shift</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تابع ⁨transform⁩ را عملی ببینیم: دو عملیات که از یک وضعیت مشترک سند ساخته شده‌اند را می‌گیرد و موقعیت یکی را طوری عوض می‌کند که بعد از دیگری قابل اعمال باشد.

قواعد ساده‌ی منبع این‌اند: اگر درج قبل از موقعیت هدف باشد، موقعیت را به راست جابه‌جا کن؛ اگر حذف قبل از آن باشد، به چپ ببر؛ اگر تغییر دیرتر در سند رخ داده، معمولاً نیازی به جابه‌جایی نیست. این‌ها موارد پایه‌ی درج و حذف را توصیف می‌کنند.

</div>
-->

---
layout: default
class: sc
section: Transform
---

<div class="sc-kicker">Transform</div>

# Transforming the “cat” Example

<div class="sc-lead">Transforming each operation makes both clients reach the same document.</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <text x="460" y="24" text-anchor="middle" fill="#93a6bd" style="font-size:14px">Start: <tspan fill="#eaf0f8" font-weight="800" class="sc-mono">cat</tspan></text>
  </g>

  <g v-click class="sc-in" style="--d:.08s">
    <rect x="40" y="45" width="400" height="90" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="240" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Alice: insert "h" at 1</text>
    <text x="240" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" class="sc-mono">→ chat</text>
    <rect x="480" y="45" width="400" height="90" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="680" y="80" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Bob: delete at 2</text>
    <text x="680" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" class="sc-mono">→ ca</text>
  </g>

  <g v-click class="sc-in" style="--d:.08s">
    <rect x="40" y="155" width="400" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="240" y="189" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="700">Transforms delete → delete at 3</text>
    <rect x="480" y="155" width="400" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="680" y="189" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="700">Transforms insert → insert at 1</text>
  </g>

  <g v-click class="sc-in" style="--d:.08s">
    <rect x="200" y="230" width="520" height="42" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="460" y="257" text-anchor="middle" fill="#a7f3d0" style="font-size:16px" font-weight="800">Both end at: <tspan class="sc-mono" fill="#fde68a">cha</tspan></text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

هر دو مسیر را ببینیم، نه فقط نتیجه‌ی نهایی. در سمت آلیس، حذف باب به راست شیفت می‌شود چون آلیس قبل از آن درج کرده—حذف از موقعیت ۲ به ۳ می‌رود. در سمت باب، درج آلیس در موقعیت ۱ می‌ماند چون باب بعد از آن نقطه حذف کرده.

با اعمال عملیات تبدیل‌شده، هر دو سند به ⁨cha⁩ می‌رسند. تبدیل، نیت هر دو ویرایش را حفظ می‌کند.

</div>
-->

---
layout: default
class: sc
section: Transform
---

<div class="sc-kicker">Transform</div>

# Another Position Example: “hello”

<div class="sc-lead">A deletion before an insertion point shifts that insertion left.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <text x="460" y="28" text-anchor="middle" fill="#93a6bd" style="font-size:15px">Start: <tspan fill="#eaf0f8" font-weight="800" class="sc-mono">hello</tspan></text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <rect x="40" y="50" width="400" height="130" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="240" y="90" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Alice</text>
    <text x="240" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">insert "!" at 5</text>
    <text x="240" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Bob's delete stays at 0</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="480" y="50" width="400" height="130" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="680" y="90" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Bob</text>
    <text x="680" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">delete at 0</text>
    <text x="680" y="155" text-anchor="middle" fill="#c7d2fe" style="font-size:13px">Transform insert: 5 → 4</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="200" y="205" width="520" height="50" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="460" y="237" text-anchor="middle" fill="#a7f3d0" style="font-size:16px" font-weight="800">Both end at: <tspan class="sc-mono" fill="#fde68a">ello!</tspan></text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

این مثال قواعد موقعیت را تقویت می‌کند. آلیس در انتهای ⁨hello⁩ علامت تعجب درج می‌کند—موقعیت ۵. باب کاراکتر اول را حذف می‌کند—موقعیت ۰.

چون حذف باب قبل از نقطه‌ی درج آلیس است، روی کپی باب درج از ۵ به ۴ شیفت می‌شود. روی کپی آلیس، حذف باب قبل از درج اوست و در موقعیت ۰ می‌ماند. هر دو به ⁨ello!⁩ می‌رسند.

</div>
-->

---
layout: default
class: sc
section: Edge Cases
---

<div class="sc-kicker">Edge Cases</div>

# Same-Position Inserts

<div class="sc-lead">Concurrent inserts at the same position need a consistent tie-breaker.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="20" width="400" height="80" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="240" y="68" text-anchor="middle" fill="#99f6e4" style="font-size:16px" font-weight="800">Alice inserts "x" at 1</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <rect x="480" y="20" width="400" height="80" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="680" y="68" text-anchor="middle" fill="#fde68a" style="font-size:16px" font-weight="800">Bob inserts "y" at 1</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="80" y="130" width="340" height="90" rx="14" fill="rgba(248,113,113,0.08)" stroke="rgba(248,113,113,0.35)" />
    <text x="250" y="170" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="700">Possible orderings</text>
    <text x="250" y="200" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" class="sc-mono">…x y…  or  …y x…</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="500" y="130" width="340" height="90" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
    <text x="670" y="170" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Consistent tie-breaker</text>
    <text x="670" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:14px">e.g. compare user IDs</text>
  </g>
</svg>

<div class="sc-chip gold mt-2 sc-in" style="--d:.38s">Same order on every copy</div>

<!--
<div dir="rtl" lang="fa">

وقتی دو کاربر در یک موقعیت درج می‌کنند، هر دو ترتیب کاراکترها می‌تواند منطقی باشد—اما همه‌ی کپی‌ها باید یک ترتیب را انتخاب کنند. ⁨OT⁩ می‌تواند از یک ⁨tie-breaker⁩ ثابت استفاده کند، مثلاً مقایسه‌ی ⁨user ID⁩ها.

منبع فقط به‌عنوان مثال می‌گوید ممکن است آلیس اولویت داشته باشد؛ ترتیب خاصی را به‌عنوان قانون عمومی ادعا نمی‌کنیم. مهم این است که روی هر کپی همان ترتیب نهایی به‌دست آید.

</div>
-->

---
layout: default
class: sc
section: Edge Cases
---

<div class="sc-kicker">Edge Cases</div>

# Duplicate Deletes

<div class="sc-lead">A delete targeting an already-deleted character should become a no-op.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="60" y="30" width="360" height="90" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="240" y="70" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Alice deletes character X</text>
    <text x="240" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Character already gone</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <rect x="500" y="30" width="360" height="90" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="680" y="70" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Bob also deletes character X</text>
    <text x="680" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Same intended target</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <rect x="180" y="150" width="560" height="80" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
    <text x="460" y="185" text-anchor="middle" fill="#a7f3d0" style="font-size:16px" font-weight="800">Transform Bob's delete → no-op</text>
    <text x="460" y="212" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Do not delete the next character</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اگر هر دو کاربر همان کاراکتر را حذف کنند، حذف دوم نباید اشتباهاً کاراکتر همسایه را بردارد. تابع ⁨transform⁩ می‌تواند آن حذف تکراری را به ⁨no-op⁩ تبدیل کند—عملیاتی که چیزی را تغییر نمی‌دهد.

بدون این قاعده، یک حذفِ از قبل انجام‌شده می‌تواند روی کاراکتر بعدی بلغزد و نیت کاربر را خراب کند.

</div>
-->

---
layout: default
class: sc
section: Correctness
---

<div class="sc-kicker">Correctness</div>

# Correctness: TP1

<div class="sc-lead">TP1 requires two concurrent operations to converge whichever is applied first.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="360" y="10" width="200" height="45" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="460" y="39" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="700">Same start</text>
  </g>

  <g v-click class="sc-in" style="--d:.08s">
    <line x1="400" y1="55" x2="200" y2="100" stroke="#2a3f5c" stroke-width="2" />
    <rect x="40" y="100" width="320" height="70" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="200" y="130" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Path 1</text>
    <text x="200" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">apply A → transform B against A</text>
  </g>

  <g v-click class="sc-in" style="--d:.08s">
    <line x1="520" y1="55" x2="720" y2="100" stroke="#2a3f5c" stroke-width="2" />
    <rect x="560" y="100" width="320" height="70" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="720" y="130" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Path 2</text>
    <text x="720" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">apply B → transform A against B</text>
  </g>

  <g v-click class="sc-in" style="--d:.08s">
    <line x1="200" y1="170" x2="400" y2="210" stroke="#2a3f5c" stroke-width="2" />
    <line x1="720" y1="170" x2="520" y2="210" stroke="#2a3f5c" stroke-width="2" />
    <rect x="280" y="210" width="360" height="50" rx="14" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="460" y="242" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">TP1: same final document · e.g. <tspan class="sc-mono" fill="#fde68a">cha</tspan></text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

⁨TP1⁩ می‌گوید دو مسیر باید به یک سند نهایی برسند: یکی اول ⁨A⁩ را اعمال می‌کند و بعد ⁨B⁩ تبدیل‌شده را؛ دیگری اول ⁨B⁩ را اعمال می‌کند و بعد ⁨A⁩ تبدیل‌شده را.

این همان چیزی است که در مثال ⁨cat⁩ دیدیم—هر ترتیب اعمال، با تبدیل درست، به ⁨cha⁩ می‌رسد. ⁨TP1⁩ شرط همگرایی برای دو عملیات هم‌زمان است.

</div>
-->

---
layout: default
class: sc
section: Correctness
---

<div class="sc-kicker">Correctness</div>

# Correctness: TP2

<div class="sc-lead">Multiple transformation paths make decentralized OT harder.</div>

<div class="sc-chips mt-2" style="gap:0.55rem">
  <div class="sc-chip teal sc-in" style="--d:.08s">Multiple users</div>
  <div class="sc-chip gold sc-in" style="--d:.12s">Different arrival orders</div>
  <div class="sc-chip sc-in" style="--d:.16s">Different transformation paths</div>
</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.22s">
    <circle cx="120" cy="40" r="22" fill="rgba(94,234,212,0.15)" stroke="#5eead4" stroke-width="2" />
    <text x="120" y="45" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">A</text>
    <circle cx="300" cy="40" r="22" fill="rgba(244,193,74,0.15)" stroke="#f4c14a" stroke-width="2" />
    <text x="300" y="45" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">B</text>
    <circle cx="480" cy="40" r="22" fill="rgba(165,180,252,0.15)" stroke="#a5b4fc" stroke-width="2" />
    <text x="480" y="45" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">C</text>
    <path d="M140 55 L280 120" stroke="#2a3f5c" stroke-width="2" fill="none" />
    <path d="M300 62 L300 120" stroke="#2a3f5c" stroke-width="2" fill="none" />
    <path d="M460 55 L320 120" stroke="#2a3f5c" stroke-width="2" fill="none" />
    <path d="M140 55 L200 160" stroke="#5eead4" stroke-width="1.5" fill="none" stroke-dasharray="4 3" />
    <path d="M460 55 L520 160" stroke="#a5b4fc" stroke-width="1.5" fill="none" stroke-dasharray="4 3" />
    <rect x="200" y="120" width="200" height="45" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="300" y="148" text-anchor="middle" fill="#eaf0f8" style="font-size:13px" font-weight="700">Many paths</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="560" y="70" width="320" height="110" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="720" y="110" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">TP2 keeps paths consistent</text>
    <text x="720" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Harder to satisfy</text>
    <text x="720" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Central ordering can simplify</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

با چند عملیات هم‌زمان، عملیات‌ها ممکن است از مسیرهای تبدیل متفاوتی عبور کنند—ترتیب رسیدن پیام‌ها یکی نیست. بعضی الگوریتم‌های ⁨OT⁩ غیرمتمرکز برای سازگاری این مسیرها به ⁨TP2⁩ نیاز دارند.

⁨TP2⁩ سخت‌تر برآورده می‌شود؛ منبع اشاره می‌کند که بعضی الگوریتم‌های اولیه در موارد لبه‌ای شکست خوردند. تعریف رسمی‌تر از این توضیح لازم نیست. در عمل، ترتیب‌دهی مرکزی می‌تواند تعداد این حالت‌ها را کم کند—موضوع اسلاید بعد.

</div>
-->

---
layout: default
class: sc
section: Server
---

<div class="sc-kicker">Server</div>

# Central Server and Revisions

<div class="sc-lead">A central server establishes one authoritative operation order.</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="20" width="200" height="70" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" />
    <text x="140" y="50" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="800">Client</text>
    <text x="140" y="72" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">op + base revision</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <text x="270" y="58" fill="#93a6bd" style="font-size:20px">→</text>
    <rect x="300" y="10" width="320" height="260" rx="16" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="2" />
    <text x="460" y="45" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Central server</text>
    <text x="460" y="85" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">1. One operation order</text>
    <text x="460" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">2. Transform since base revision</text>
    <text x="460" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">3. Apply operation</text>
    <text x="460" y="190" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">4. Assign new revision</text>
    <text x="460" y="225" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">5. Broadcast update</text>
    <text x="460" y="255" text-anchor="middle" fill="#93a6bd" style="font-size:12px" class="sc-mono">r1 → r2 → r3 → …</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <text x="650" y="58" fill="#93a6bd" style="font-size:20px">→</text>
    <rect x="680" y="20" width="200" height="70" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" />
    <text x="780" y="50" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Other clients</text>
    <text x="780" y="72" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">receive update</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

گردش کار سرور این‌گونه است: کلاینت عملیاتی می‌فرستد و مشخص می‌کند روی کدام ⁨revision⁩ پایه ساخته شده. اگر نسبت به سند فعلی سرور قدیمی باشد، سرور آن را در برابر تغییرات میانی تبدیل می‌کند، اعمال می‌کند، ⁨revision⁩ جدید می‌دهد، و به‌روزرسانی را برای بقیه پخش می‌کند.

یک ترتیب مشترک، تعداد حالت‌هایی را که کلاینت‌ها باید برای ترتیب تبدیل مدیریت کنند کم می‌کند—و به همین دلیل پیاده‌سازی‌های عملی ⁨OT⁩ اغلب به سرور مرکزی تکیه دارند.

</div>
-->

---
layout: default
class: sc
section: Client
---

<div class="sc-kicker">Client</div>

# What the Client Does While You Type

<div class="sc-lead">Clients remain responsive while tracking pending and buffered edits.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
  <g v-click class="sc-in" style="--d:.08s">
    <rect x="40" y="15" width="260" height="70" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="170" y="45" text-anchor="middle" fill="#99f6e4" style="font-size:14px" font-weight="800">Apply locally immediately</text>
    <text x="170" y="68" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Send operation</text>
  </g>

  <g v-click class="sc-in" style="--d:.08s">
    <rect x="330" y="15" width="260" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="460" y="45" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Pending</text>
    <text x="460" y="68" text-anchor="middle" fill="#93a6bd" style="font-size:12px">sent · waiting for ack</text>
    <rect x="620" y="15" width="260" height="70" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="750" y="45" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Buffer</text>
    <text x="750" y="68" text-anchor="middle" fill="#93a6bd" style="font-size:12px">not sent yet</text>
  </g>

  <g v-click class="sc-in" style="--d:.08s">
    <rect x="80" y="115" width="760" height="130" rx="16" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="460" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size:15px" font-weight="700">Remote edit: transform against pending + buffer</text>
    <text x="460" y="190" text-anchor="middle" fill="#93a6bd" style="font-size:14px">Adjust outstanding local edits</text>
    <text x="460" y="220" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="700">Send buffered changes after acknowledgment</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

چرخه‌ی کلاینت را به ترتیب ببینیم. ویرایش کاربر فوراً محلی ظاهر می‌شود. کلاینت عملیات را می‌فرستد و منتظر تأیید می‌ماند؛ ویرایش‌های بعدی ممکن است در ⁨buffer⁩ بمانند یا ترکیب شوند. بسیاری از پیاده‌سازی‌ها در هر لحظه فقط یک عملیات تأییدنشده نگه می‌دارند—این یک الگوی رایج است، نه قانون جهانی.

وقتی عملیات راه دور می‌رسد، کلاینت آن را در برابر ⁨pending⁩ و ⁨buffer⁩ محلی تبدیل می‌کند و ویرایش‌های معوق خودش را هم تنظیم می‌کند. بعد از ⁨acknowledgment⁩، تغییرات بافرشده قابل ارسال‌اند.

</div>
-->

---
layout: default
class: sc
section: Rich Text
---

<div class="sc-kicker">Rich Text</div>

# Beyond Plain Text

<div class="sc-lead">Rich-text features multiply the transformation cases.</div>

<div class="sc-chips mt-2" style="gap:0.5rem; flex-wrap:wrap">
  <div class="sc-chip sc-in" style="--d:.06s">Formatting</div>
  <div class="sc-chip sc-in" style="--d:.08s">Headings</div>
  <div class="sc-chip sc-in" style="--d:.1s">Lists</div>
  <div class="sc-chip sc-in" style="--d:.12s">Tables</div>
  <div class="sc-chip sc-in" style="--d:.14s">Comments</div>
  <div class="sc-chip sc-in" style="--d:.16s">Images</div>
</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-3">
  <g class="sc-in" style="--d:.22s">
    <rect x="40" y="20" width="400" height="160" rx="16" fill="rgba(251,113,133,0.1)" stroke="#fb7185" />
    <text x="240" y="70" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Overlapping operations</text>
    <text x="240" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">delete paragraph</text>
    <text x="240" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">vs. format text inside it</text>
  </g>
  <g class="sc-in" style="--d:.3s">
    <rect x="480" y="20" width="400" height="160" rx="16" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="680" y="80" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">10 operation types</text>
    <text x="680" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:16px">→ roughly <tspan fill="#fde68a" font-weight="800">100</tspan> ordered pairs</text>
    <text x="680" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Design and testing burden</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

ویرایشگرهای متن غنی فقط با کاراکتر سروکار ندارند. قالب‌بندی بازه‌ها، شکستن پاراگراف، فهرست، جدول، توضیح و تصویر همگی به قواعد تبدیل برای تعاملشان نیاز دارند.

منبع مثال تقریبی می‌زند: حدود ده نوع عملیات می‌تواند حدود صد جفت مرتب بسازد. این عدد دقیقِ یک پروتکل خاص نیست—نشان‌دهنده‌ی بار طراحی و تست است. مثلاً حذف یک پاراگراف در برابر قالب‌بندی متن داخل همان پاراگراف باید تعریف مشخصی داشته باشد.

</div>
-->

---
layout: default
class: sc
section: UI State
---

<div class="sc-kicker">UI State</div>

# Cursors, Selections, and Undo

<div class="sc-lead">The editor must transform user interface state and reversal operations too.</div>

<svg viewBox="0 0 920 260" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="40" y="20" width="420" height="220" rx="16" fill="rgba(94,234,212,0.08)" stroke="#5eead4" />
    <text x="250" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Positions in the UI</text>
    <text x="250" y="105" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Cursors depend on positions</text>
    <text x="250" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Selections must shift</text>
    <text x="250" y="175" text-anchor="middle" fill="#eaf0f8" style="font-size:14px">Remote edits can move positions</text>
    <text x="180" y="210" fill="#fde68a" style="font-size:18px" class="sc-mono">|hello|</text>
    <text x="300" y="210" fill="#93a6bd" style="font-size:14px">→ after insert</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="500" y="20" width="380" height="220" rx="16" fill="rgba(244,193,74,0.08)" stroke="#f4c14a" />
    <text x="690" y="60" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Undo timeline</text>
    <text x="690" y="110" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">1. Your earlier edit</text>
    <text x="690" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">2. Someone else's change</text>
    <text x="690" y="180" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">3. Undo must account for later edits</text>
    <text x="690" y="215" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Avoid undoing someone else's work</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

همگام‌سازی فقط محتوای سند نیست. نشانگر و انتخاب هم بر اساس موقعیت‌اند؛ درج و حذف راه دور ممکن است آن‌ها را جابه‌جا کند.

⁨Undo⁩ هم پیچیده‌تر است: اگر بعد از ویرایش شما دیگران سند را عوض کرده باشند، برگرداندن ویرایش قبلی نباید اشتباهاً کار آن‌ها را خنثی کند. رابط کاربری و تاریخچه‌ی معکوس هم نیاز به تبدیل دارند.

</div>
-->

---
layout: default
class: sc
section: In Practice
---

<div class="sc-kicker">In Practice</div>

# Where OT Is Used

<div class="sc-lead">Several collaborative tools have used OT or related transformed-operation approaches.</div>

<div class="sc-grid-2 mt-2" style="gap:0.85rem">
  <div class="sc-card sc-in" style="--d:.08s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.2rem; color:#99f6e4">Google Docs</div>
    <div class="sc-card-sub mt-2">OT-based approach</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:1rem; border-color: rgba(244,193,74,0.4)">
    <div class="sc-card-title" style="font-size:1.2rem; color:#fde68a">Google Wave</div>
    <div class="sc-card-sub mt-2">Relied heavily on OT</div>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:1rem; border-color: rgba(165,180,252,0.4)">
    <div class="sc-card-title" style="font-size:1.2rem; color:#c7d2fe">Etherpad</div>
    <div class="sc-card-sub mt-2">Similar changeset approach</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:1rem; border-color: rgba(52,211,153,0.4)">
    <div class="sc-card-title" style="font-size:1.2rem; color:#a7f3d0">ShareDB</div>
    <div class="sc-card-sub mt-2">OT for JSON documents and text</div>
  </div>
</div>

<div class="sc-chips mt-4">
  <div class="sc-chip teal sc-in" style="--d:.28s">Immediate local edits</div>
  <div class="sc-chip gold sc-in" style="--d:.32s">Server establishes shared order</div>
</div>

<!--
<div dir="rtl" lang="fa">

منبع این مثال‌ها را می‌آورد: ⁨Google Docs⁩ رویکرد مبتنی بر ⁨OT⁩ دارد، ⁨Google Wave⁩ به‌شدت به ⁨OT⁩ متکی بود، ⁨Etherpad⁩ رویکرد مشابهی با ⁨changeset⁩ دارد، و ⁨ShareDB⁩ از ⁨OT⁩ برای اسناد ⁨JSON⁩ و متن پشتیبانی می‌کند.

ایده‌ی سطح بالا مشترک است—ویرایش محلی فوری و ترتیب مشترک از طریق سرور—بدون اینکه پیاده‌سازی‌هایشان را یکسان فرض کنیم.

</div>
-->

---
layout: default
class: sc
section: Comparison
---

<div class="sc-kicker">Comparison</div>

# OT and CRDTs

<div class="sc-lead">The approaches refer to edits and reconcile them differently.</div>

<table class="sc-table mt-2 sc-in" style="--d:.08s; font-size:1.05rem">
  <thead>
    <tr>
      <th>Aspect</th>
      <th>OT</th>
      <th>CRDT</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>How edits refer to text</td>
      <td style="color:#99f6e4">Positions</td>
      <td style="color:#fde68a">Stable IDs</td>
    </tr>
    <tr>
      <td>Concurrent changes</td>
      <td style="color:#99f6e4">Transform operations</td>
      <td style="color:#fde68a">Merge using IDs</td>
    </tr>
    <tr>
      <td>Typical setup</td>
      <td style="color:#99f6e4">Central server</td>
      <td style="color:#fde68a">Offline / peer-to-peer sync</td>
    </tr>
    <tr>
      <td>Extra metadata</td>
      <td style="color:#99f6e4">Relatively compact</td>
      <td style="color:#fde68a">More metadata per element</td>
    </tr>
  </tbody>
</table>

<div class="sc-chip gold mt-3 sc-in" style="--d:.2s">Neither approach is always better</div>

<!--
<div dir="rtl" lang="fa">

مقایسه‌ی منبع این است: ⁨OT⁩ معمولاً ویرایش متن را با موقعیت بیان می‌کند و وقتی تغییرات قبلی آن موقعیت‌ها را جابه‌جا کنند، عملیات را تبدیل می‌کند. بسیاری از ⁨CRDT⁩های متن از شناسه‌های پایدار استفاده می‌کنند تا ⁨replica⁩ها بدون آن تبدیلِ موقعیتی ادغام شوند.

منبع معماری‌های رایج و ⁨metadata⁩ را هم در تضاد می‌گذارد، اما هیچ‌کدام را همیشه بهتر نمی‌داند؛ انتخاب به نیازهای برنامه و پیچیدگی پیاده‌سازی بستگی دارد.

</div>
-->

---
layout: default
class: sc
section: Trade-offs
---

<div class="sc-kicker">Trade-offs</div>

# OT’s Advantages and Challenges

<div class="sc-lead">Responsive editing and compact representation—with careful transformation logic.</div>

<div class="sc-grid-2 mt-2" style="gap:0.9rem">
  <div class="sc-card good sc-in" style="--d:.08s; padding:1.1rem">
    <div class="sc-card-title" style="font-size:1.25rem; color:#a7f3d0">Advantages</div>
    <ul class="sc-list pros mt-3">
      <li class="item" style="font-size:1.05rem">Immediate local response</li>
      <li class="item" style="font-size:1.05rem">Can preserve user intent</li>
      <li class="item" style="font-size:1.05rem">No per-character metadata requirement</li>
    </ul>
  </div>
  <div class="sc-card bad sc-in" style="--d:.16s; padding:1.1rem">
    <div class="sc-card-title" style="font-size:1.25rem; color:#fecaca">Challenges</div>
    <ul class="sc-list cons mt-3">
      <li class="item" style="font-size:1.05rem">Complex transformation rules</li>
      <li class="item" style="font-size:1.05rem">Central-server reliance</li>
      <li class="item" style="font-size:1.05rem">Long offline periods are difficult</li>
    </ul>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

مزایا و محدودیت‌ها را متعادل ببینیم. تغییرات محلی فوراً دیده می‌شوند و قواعد تبدیلِ خوب می‌توانند نیت کاربر را حفظ کنند. در مقایسه با بسیاری از ⁨CRDT⁩های متن، ⁨OT⁩ برای هر کاراکتر به ⁨metadata⁩ اضافه نیاز ندارد.

اما منطق تبدیل پیچیده است، پیاده‌سازی‌ها معمولاً به سرور مرکزی متکی‌اند، و دوره‌های طولانی آفلاین می‌تواند همگام‌سازی را سخت کند. عبارت «بدون نیاز اجباری به ⁨metadata⁩ به ازای هر کاراکتر» با مقایسه‌ی منبع هم‌خوان است—نه اینکه ⁨OT⁩ هرگز دادهٔ کمکی نداشته باشد.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Decision</div>

# When to Use OT

<div class="sc-lead">OT fits real-time collaboration where users are usually connected to a central server.</div>

<div class="sc-grid-2 mt-2" style="gap:0.9rem">
  <div class="sc-card good sc-in" style="--d:.08s; padding:1.1rem">
    <div class="sc-card-title" style="font-size:1.25rem; color:#a7f3d0">Good fit</div>
    <ul class="sc-list pros mt-3">
      <li class="item" style="font-size:1.05rem">Document editors</li>
      <li class="item" style="font-size:1.05rem">Shared code editors</li>
      <li class="item" style="font-size:1.05rem">Collaborative note-taking</li>
      <li class="item" style="font-size:1.05rem">Users usually connected</li>
    </ul>
  </div>
  <div class="sc-card sc-in" style="--d:.16s; padding:1.1rem; border-color: rgba(244,193,74,0.45)">
    <div class="sc-card-title" style="font-size:1.25rem; color:#fde68a">Consider CRDTs when</div>
    <ul class="sc-list mt-3" style="gap:0.55rem">
      <li class="item" style="font-size:1.05rem; background:rgba(244,193,74,0.08)">Long offline editing</li>
      <li class="item" style="font-size:1.05rem; background:rgba(244,193,74,0.08)">Direct device-to-device sync</li>
      <li class="item" style="font-size:1.05rem; background:rgba(244,193,74,0.08)">No central server</li>
    </ul>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

⁨OT⁩ برای برنامه‌های مشارکتی بلادرنگ با سرور مرکزی و کاربرانی که معمولاً متصل‌اند خوب کار می‌کند: ویرایشگر سند، ویرایشگر کد اشتراکی، و یادداشت‌برداری گروهی.

اگر ویرایش طولانی آفلاین یا همگام‌سازی مستقیم دستگاه‌به‌دستگاه نیاز اصلی باشد، ⁨CRDT⁩ ممکن است مناسب‌تر باشد. این یک قاعده‌ی مطلق نیست—به فرض‌های اتصال و معماری شما بستگی دارد.

</div>
-->

---
layout: default
class: sc
section: Practice
---

<div class="sc-kicker">Practice</div>

# Use a Well-Tested Library

<div class="sc-lead">Synchronization logic is safer to adopt from a well-tested implementation.</div>

<svg viewBox="0 0 920 220" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.08s">
    <rect x="260" y="10" width="400" height="50" rx="14" fill="rgba(244,193,74,0.14)" stroke="#f4c14a" />
    <text x="460" y="42" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Need collaborative editing?</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <line x1="460" y1="60" x2="460" y2="95" stroke="#2a3f5c" stroke-width="2" />
    <rect x="180" y="95" width="560" height="55" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2" />
    <text x="460" y="130" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Choose a well-tested library where possible</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="80" y="175" width="760" height="40" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" />
    <text x="460" y="201" text-anchor="middle" fill="#93a6bd" style="font-size:13px">Avoid rebuilding synchronization from scratch</text>
  </g>
</svg>

<div class="sc-chips mt-3" style="gap:0.55rem">
  <div class="sc-chip sc-in" style="--d:.3s">Transformation rules</div>
  <div class="sc-chip sc-in" style="--d:.34s">Ordering</div>
  <div class="sc-chip sc-in" style="--d:.38s">Acknowledgments</div>
  <div class="sc-chip gold sc-in" style="--d:.42s">Edge cases</div>
</div>

<!--
<div dir="rtl" lang="fa">

توصیه‌ی عملی منبع روشن است: چه ⁨OT⁩ را انتخاب کنید چه رویکرد دیگری، معمولاً امن‌تر است از یک کتابخانه‌ی خوب‌آزموده‌شده استفاده کنید تا اینکه منطق همگام‌سازی را از صفر بسازید.

قواعد تبدیل، ترتیب‌دهی، تأییدها و موارد لبه‌ای جزئیات ظریفی دارند. نام کتابخانه‌ی اضافه‌ای معرفی نمی‌کنیم—پیام همان است: تا جایی که ممکن است از پیاده‌سازی آزموده استفاده کنید.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Summary</div>

# Summary

<div class="sc-lead">Apply locally · transform incoming ops · shared order in common setups.</div>

<svg viewBox="0 0 920 110" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.08s">
    <rect x="10" y="25" width="150" height="50" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" />
    <text x="85" y="55" text-anchor="middle" fill="#99f6e4" style="font-size:13px" font-weight="700">Local edit</text>
    <text x="170" y="55" fill="#93a6bd" style="font-size:18px">→</text>
    <rect x="195" y="25" width="140" height="50" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" />
    <text x="265" y="55" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="700">Operation</text>
    <text x="345" y="55" fill="#93a6bd" style="font-size:18px">→</text>
    <rect x="370" y="25" width="140" height="50" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" />
    <text x="440" y="55" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="700">Transform</text>
    <text x="520" y="55" fill="#93a6bd" style="font-size:18px">→</text>
    <rect x="545" y="25" width="120" height="50" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" />
    <text x="605" y="55" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="700">Apply</text>
    <text x="675" y="55" fill="#93a6bd" style="font-size:18px">→</text>
    <rect x="700" y="25" width="200" height="50" rx="12" fill="rgba(52,211,153,0.14)" stroke="#34d399" stroke-width="2" />
    <text x="800" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Shared document</text>
  </g>
</svg>

<div class="sc-chips mt-3" style="gap:0.5rem; flex-wrap:wrap">
  <div class="sc-chip teal sc-in" style="--d:.16s">Central server · shared order</div>
  <div class="sc-chip gold sc-in" style="--d:.2s">TP1: two-operation convergence</div>
  <div class="sc-chip sc-in" style="--d:.24s">TP2: harder multi-op paths</div>
  <div class="sc-chip bad sc-in" style="--d:.28s; white-space:normal">Responsive editing vs. sync complexity</div>
</div>

<!--
<div dir="rtl" lang="fa">

جمع‌بندی مدل ذهنی: هر کلاینت تغییرات محلی را فوراً اعمال می‌کند؛ عملیات ورودی طوری تبدیل می‌شوند که تغییراتِ از قبل اعمال‌شده را حساب کنند. ⁨TP1⁩ همگرایی دو عملیات هم‌زمان را بیان می‌کند؛ ⁨TP2⁩ برای مسیرهای تبدیل چندعملیاتی سخت‌تر است.

در بسیاری از پیاده‌سازی‌های عملی، سرور مرکزی یک ترتیب مشترک می‌سازد و همگام‌سازی را ساده‌تر می‌کند—اما همکاری آفلاین و نظیر‌به‌نظیر را چالش‌برانگیزتر می‌کند. بده‌بستان اصلی همان پاسخ‌دهی در برابر پیچیدگی همگام‌سازی است.

</div>
-->

---
layout: default
class: sc
section: Closing
---

<div class="sc-kicker">Closing</div>

# Design Question

<div class="sc-lead" style="font-size:1.35rem; color:#fde68a; font-weight:700">Will users usually stay connected to a central server?</div>

<svg viewBox="0 0 920 230" class="sc-svg mt-2">
  <g class="sc-in" style="--d:.1s">
    <rect x="40" y="20" width="270" height="180" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="2" />
    <text x="175" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:15px" font-weight="800">Connectivity</text>
    <text x="175" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">Usually online</text>
    <text x="175" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:13px">to a central server?</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="325" y="20" width="270" height="180" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2" />
    <text x="460" y="80" text-anchor="middle" fill="#fde68a" style="font-size:15px" font-weight="800">Offline needs</text>
    <text x="460" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">How much offline</text>
    <text x="460" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:13px">collaboration is required?</text>
  </g>
  <g class="sc-in" style="--d:.26s">
    <rect x="610" y="20" width="270" height="180" rx="16" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="2" />
    <text x="745" y="80" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Team capacity</text>
    <text x="745" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:13px">What sync complexity</text>
    <text x="745" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:13px">can the team support?</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

در پایان، این سؤال‌های معماری را برای برنامه‌ی خودتان بپرسید: کاربران معمولاً به یک سرور مرکزی متصل می‌مانند؟ چقدر همکاری آفلاین لازم است؟ تیم چقدر پیچیدگی همگام‌سازی را می‌تواند پشتیبانی کند؟

⁨OT⁩ و ⁨CRDT⁩ مسائل مرتبط ویرایش مشارکتی را به روش‌های متفاوت حل می‌کنند. منبع ادعا نمی‌کند یکی همیشه بهتر است—انتخاب به فرض‌های اتصال، نیاز آفلاین، و پیچیدگی قابل‌قبول پیاده‌سازی بستگی دارد.

</div>
-->
