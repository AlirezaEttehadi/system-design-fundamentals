---
theme: default
title: Data Formats
info: |
  Data Formats — System Design Fundamentals, Session 24.
  A Persian-narrated educational video covering JSON, XML, Protobuf,
  Avro, MessagePack, and Thrift: trade-offs, schemas, and evolution.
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
  ogTitle: Data Formats
  ogDescription: Choosing the right language between systems
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Foundations · Session 24</div>
<h1 style="font-size: 2.85rem; line-height: 1.05">Data Formats:<br>Choosing the Right<br>Language</h1>
<div class="mt-4 text-lg muted leading-snug">Performance · Readability · Evolution</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip teal" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">JSON</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">XML</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">Protobuf</span>
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Avro</span>
<span class="sc-chip bad" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">MessagePack</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(216,180,254,0.5); color: #e9d5ff">Thrift</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 480 340" class="sc-svg">
<g class="sc-in" style="--d:.06s">
<rect x="18" y="28" width="140" height="88" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.8" />
<text x="88" y="68" text-anchor="middle" fill="#99f6e4" style="font-size: 16px" font-weight="800">JSON</text>
<text x="88" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">text · APIs</text>
</g>
<g class="sc-in" style="--d:.12s">
<rect x="170" y="28" width="140" height="88" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="240" y="68" text-anchor="middle" fill="#bae6fd" style="font-size: 16px" font-weight="800">XML</text>
<text x="240" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">docs · contracts</text>
</g>
<g class="sc-in" style="--d:.18s">
<rect x="322" y="28" width="140" height="88" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="392" y="68" text-anchor="middle" fill="#c7d2fe" style="font-size: 16px" font-weight="800">Protobuf</text>
<text x="392" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">binary · gRPC</text>
</g>
<g class="sc-in" style="--d:.24s">
<rect x="18" y="140" width="140" height="88" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.8" />
<text x="88" y="180" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="800">Avro</text>
<text x="88" y="204" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">streams · schema</text>
</g>
<g class="sc-in" style="--d:.3s">
<rect x="170" y="140" width="140" height="88" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.8" />
<text x="240" y="180" text-anchor="middle" fill="#fda4af" style="font-size: 15px" font-weight="800">MessagePack</text>
<text x="240" y="204" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">JSON-like · compact</text>
</g>
<g class="sc-in" style="--d:.36s">
<rect x="322" y="140" width="140" height="88" rx="14" fill="rgba(216,180,254,0.1)" stroke="#d8b4fe" stroke-width="1.8" />
<text x="392" y="180" text-anchor="middle" fill="#e9d5ff" style="font-size: 16px" font-weight="800">Thrift</text>
<text x="392" y="204" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">RPC + protocols</text>
</g>
<g class="sc-in" style="--d:.48s">
<rect x="60" y="260" width="360" height="48" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="240" y="290" text-anchor="middle" fill="#d5e0ee" style="font-size: 14px" font-weight="600">No universal winner — only trade-offs</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام و خوش اومدید به جلسه‌ی بیست‌وچهارم از مجموعه‌ی ⁨System Design Foundations⁩. موضوع این ویدیو ⁨Data Formats⁩ است: زبانی که سیستم‌ها برای رد و بدل داده انتخاب می‌کنند.

وقتی سرویس‌ها، صف‌ها، یا کلاینت و سرور حرف می‌زنند، باید روی شکل بایت‌ها توافق کنند. ⁨JSON⁩، ⁨XML⁩، ⁨Protobuf⁩، ⁨Avro⁩، ⁨MessagePack⁩ و ⁨Thrift⁩ هر کدام راهی برای همان توافق‌اند. هیچ‌کدام برنده‌ی مطلق نیست؛ تصمیم بین ⁨Performance⁩، خوانایی، و تکامل قرارداد در طول زمان است.

در این جلسه هر فرمت را با کاربرد و هزینه‌اش می‌بینیم، بعد به ⁨Schema Evolution⁩ و معیار انتخاب می‌رسیم. سؤال راهنما: مصرف‌کننده‌ی بعدی هنوز باید چه چیزی را بخواند؟

</div>
-->

---
layout: default
class: sc
section: Motivation
---

<div class="sc-kicker">Motivation</div>

# Why Format Choice Matters

<div class="sc-lead">Every exchanged message is encoded, then decoded.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="30" y="110" width="150" height="90" rx="16" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="105" y="150" text-anchor="middle" fill="#bae6fd" style="font-size: 17px" font-weight="800">Producer</text>
<text x="105" y="176" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Encode</text>
</g>
<g class="sc-in" style="--d:.14s">
<path d="M190 155 H280" stroke="#5eead4" stroke-width="2.4" />
<polygon points="280,150 292,155 280,160" fill="#5eead4" />
<rect x="300" y="105" width="220" height="100" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="1.8" />
<text x="410" y="145" text-anchor="middle" fill="#a7f3d0" style="font-size: 16px" font-weight="800">Encoded message</text>
<text x="410" y="172" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">bytes on the wire / disk</text>
</g>
<g class="sc-in" style="--d:.22s">
<path d="M530 155 H620" stroke="#a5b4fc" stroke-width="2.4" />
<polygon points="620,150 632,155 620,160" fill="#a5b4fc" />
<rect x="640" y="110" width="150" height="90" rx="16" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="715" y="150" text-anchor="middle" fill="#c7d2fe" style="font-size: 17px" font-weight="800">Consumer</text>
<text x="715" y="176" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Decode</text>
</g>
<g class="sc-in" style="--d:.34s">
<rect x="40" y="30" width="170" height="48" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.4" />
<text x="125" y="60" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="700">Speed</text>
<rect x="250" y="30" width="200" height="48" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.4" />
<text x="350" y="60" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="700">Bandwidth &amp; storage</text>
<rect x="490" y="30" width="180" height="48" rx="12" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.4" />
<text x="580" y="60" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="700">Interoperability</text>
<rect x="700" y="30" width="180" height="48" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.4" />
<text x="790" y="60" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="700">Schema evolution</text>
</g>
<g class="sc-in" style="--d:.45s">
<text x="410" y="260" text-anchor="middle" fill="#93a6bd" style="font-size: 15px">Encode ↔ Decode · for every message</text>
</g>
</svg>

<!--
<div dir="rtl">

هر بار که داده بین دو جزء رد و بدل می‌شود، یک ⁨Encode⁩ یا ⁨Serialize⁩ و یک ⁨Decode⁩ یا ⁨Deserialize⁩ رخ می‌دهد. تولیدکننده ساختار بومی را به بایت تبدیل می‌کند؛ مصرف‌کننده همان بایت‌ها را به ساختار قابل‌استفاده برمی‌گرداند. این کار برای تک‌تک پیام‌ها تکرار می‌شود.

انتخاب فرمت روی سرعت، پهنای باند و ذخیره، همکاری بین زبان‌ها، و تکامل شکل داده اثر می‌گذارد. اگر فقط امروز را ببینید شاید ساده‌ترین گزینه کافی به نظر برسد؛ ولی قرارداد داده معمولاً سال‌ها زنده می‌ماند. پس فرمت تصمیم معماری کوتاه‌مدت نیست.

</div>
-->

---
layout: default
class: sc
section: Foundations
---

<div class="sc-kicker">Foundations</div>

# Text vs. Binary

<div class="sc-lead">Readable inspection versus compact, typed encoding.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.85rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 1rem 1.1rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.72rem; padding: 0.1rem 0.55rem">Text</div>
<div class="sc-card-title mt-3" style="font-size: 1.35rem">JSON · XML</div>
<ul class="sc-list pros mt-3" style="gap: 0.45rem">
<li class="item" style="font-size: 1.05rem; padding: 0.45rem 0.8rem 0.45rem 2.2rem !important">Readable</li>
<li class="item" style="font-size: 1.05rem; padding: 0.45rem 0.8rem 0.45rem 2.2rem !important">Self-describing</li>
<li class="item" style="font-size: 1.05rem; padding: 0.45rem 0.8rem 0.45rem 2.2rem !important">Larger on the wire</li>
<li class="item" style="font-size: 1.05rem; padding: 0.45rem 0.8rem 0.45rem 2.2rem !important">Text parsing cost</li>
</ul>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 1rem 1.1rem; border-color: rgba(165,180,252,0.4)">
<div class="sc-chip" style="font-size: 0.72rem; padding: 0.1rem 0.55rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">Binary</div>
<div class="sc-card-title mt-3" style="font-size: 1.35rem">Protobuf · Avro · …</div>
<ul class="sc-list pros mt-3" style="gap: 0.45rem">
<li class="item" style="font-size: 1.05rem; padding: 0.45rem 0.8rem 0.45rem 2.2rem !important">Compact</li>
<li class="item" style="font-size: 1.05rem; padding: 0.45rem 0.8rem 0.45rem 2.2rem !important">Typed with schema*</li>
<li class="item" style="font-size: 1.05rem; padding: 0.45rem 0.8rem 0.45rem 2.2rem !important">Tooling to inspect</li>
<li class="item" style="font-size: 1.05rem; padding: 0.45rem 0.8rem 0.45rem 2.2rem !important">Faster decode paths</li>
</ul>
</div>
</div>
<div class="sc-card sc-in mt-2" style="--d:.3s; padding: 0.55rem 1rem; border-color: rgba(244,193,74,0.35)">
<div style="font-size: 0.92rem; color: #fde68a">* Schema required for some binary formats — not MessagePack.</div>
</div>

<!--
<div dir="rtl">

فرمت‌ها را می‌توان در دو خانواده‌ی کلی دید: متنی و باینری. فرمت‌های متنی مثل ⁨JSON⁩ و ⁨XML⁩ برای انسان خوانا هستند و اغلب خودتوصیف‌اند؛ یعنی نام فیلدها داخل خود پیام می‌آید. همین خوانایی هزینه‌ی حجم بیشتر و پارس متن را دارد.

فرمت‌های باینری معمولاً فشرده‌تر و برای دیکد کردن کارآمدترند، ولی بایت‌های خام را نمی‌توانید مثل متن باز کنید و بفهمید؛ به ابزار و گاهی به ⁨Schema⁩ نیاز دارید. نکته‌ی مهم: همه‌ی باینری‌ها یکسان نیستند. بعضی مثل ⁨Protobuf⁩ و ⁨Avro⁩ به قرارداد صریح وابسته‌اند؛ ⁨MessagePack⁩ اما بدون ⁨Schema⁩ اجباری کار می‌کند و بیشتر شبیه نسخه‌ی فشرده‌ی ⁨JSON⁩ است. پس «باینری» به‌تنهایی کافی نیست؛ باید ببینید قرارداد چطور مدیریت می‌شود.

</div>
-->

---
layout: default
class: sc
section: JSON
---

<div class="sc-kicker">JSON</div>

# JSON: Structure and Parsing

<div class="sc-lead">Six value types — and a character-by-character parse path.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.75rem; align-items: start">
<div>
<div class="sc-chips" style="gap: 0.4rem">
<span class="sc-chip teal" style="font-size: 0.78rem; padding: 0.12rem 0.55rem">String</span>
<span class="sc-chip teal" style="font-size: 0.78rem; padding: 0.12rem 0.55rem">Number</span>
<span class="sc-chip teal" style="font-size: 0.78rem; padding: 0.12rem 0.55rem">Boolean</span>
<span class="sc-chip teal" style="font-size: 0.78rem; padding: 0.12rem 0.55rem">Null</span>
<span class="sc-chip teal" style="font-size: 0.78rem; padding: 0.12rem 0.55rem">Array</span>
<span class="sc-chip teal" style="font-size: 0.78rem; padding: 0.12rem 0.55rem">Object</span>
</div>
<pre class="sc-card sc-mono mt-3" style="font-size: 0.95rem; line-height: 1.45; padding: 0.85rem 1rem; color: #99f6e4; margin: 0">{
  "id": 42,
  "active": true,
  "tags": ["api", "json"]
}</pre>
</div>
<div>
<svg viewBox="0 0 420 250" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="20" width="340" height="42" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.5" />
<text x="210" y="47" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="700">Text characters</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M210 62 V78" stroke="#5eead4" stroke-width="2" />
<rect x="40" y="78" width="340" height="42" rx="10" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="210" y="105" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="700">Tokens</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M210 120 V136" stroke="#7dd3fc" stroke-width="2" />
<rect x="40" y="136" width="340" height="42" rx="10" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="210" y="163" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="700">Structure</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M210 178 V194" stroke="#a5b4fc" stroke-width="2" />
<rect x="40" y="194" width="340" height="42" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.5" />
<text x="210" y="221" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="700">Native values</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

⁨JSON⁩ فقط شش نوع مقدار دارد: ⁨String⁩، ⁨Number⁩، ⁨Boolean⁩، ⁨Null⁩، ⁨Array⁩ و ⁨Object⁩. همین سادگی یکی از دلایل محبوبیتش است؛ تقریباً هر زبانی این مدل را می‌فهمد.

اما پشت سادگی ظاهری، کار پارس وجود دارد. متن باید کاراکتربه‌کاراکتر خوانده شود، به ⁨Token⁩ تبدیل شود، ساختار درخت‌مانند ساخته شود، و در نهایت به مقادیر بومی زبان برسد. رشته‌های ⁨Escape⁩شده، نویسه‌های ⁨Unicode⁩، و اعداد باید با دقت تفسیر شوند. برای پیام‌های کوچک این هزینه معمولاً قابل‌قبول است؛ وقتی حجم و نرخ پیام بالا می‌رود، همین پارس متنی می‌تواند گلوگاه شود. بعداً می‌بینیم کجا این سادگی برنده‌ی واقعی است، و کجا هزینه‌اش دیده می‌شود.

</div>
-->

---
layout: default
class: sc
section: JSON
---

<div class="sc-kicker">JSON</div>

# JSON: Where Simplicity Wins

<div class="sc-lead">A strong default — flexibility still needs validation.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.75rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.9rem 1rem; border-color: rgba(52,211,153,0.4)">
<div class="sc-chip good" style="font-size: 0.72rem; padding: 0.1rem 0.5rem">Where it fits</div>
<div class="mt-3 flex flex-col gap-2">
<div style="font-size: 1.1rem; color: #a7f3d0; font-weight: 700">REST APIs</div>
<div style="font-size: 1.1rem; color: #a7f3d0; font-weight: 700">Human-edited configuration</div>
<div style="font-size: 1.1rem; color: #a7f3d0; font-weight: 700">Logs &amp; debugging</div>
<div style="font-size: 1.1rem; color: #a7f3d0; font-weight: 700">Public APIs</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 0.9rem 1rem; border-color: rgba(251,113,133,0.4)">
<div class="sc-chip bad" style="font-size: 0.72rem; padding: 0.1rem 0.5rem">Trade-offs</div>
<div class="mt-3 flex flex-col gap-2">
<div style="font-size: 1.05rem; color: #fda4af; font-weight: 700">Repeated keys</div>
<div style="font-size: 1.05rem; color: #fda4af; font-weight: 700">No built-in schema checks</div>
<div style="font-size: 1.05rem; color: #fda4af; font-weight: 700">Limited types</div>
<div style="font-size: 1.05rem; color: #fda4af; font-weight: 700">No comments</div>
</div>
</div>
</div>
<div class="sc-card sc-in mt-2" style="--d:.3s; padding: 0.55rem 1rem; border-color: rgba(244,193,74,0.35)">
<div style="font-size: 0.95rem; color: #fde68a">Validate with JSON Schema or OpenAPI when the contract matters.</div>
</div>

<!--
<div dir="rtl">

⁨JSON⁩ اغلب انتخاب پیش‌فرض معقول است: در ⁨REST API⁩ها همه‌جا پشتیبانی می‌شود، برای تنظیمات دستی خواناست، در لاگ و دیباگ سریع دیده می‌شود، و برای ⁨API⁩ عمومی اصطکاک کمی دارد. وقتی همکاری انسان و ابزار عمومی اولویت دارد، همین سادگی برنده است.

ولی انعطاف به‌معنای اعتبارسنجی خودکار نیست. کلیدها تکرار می‌شوند؛ خود فرمت چک ⁨Schema⁩ داخلی ندارد؛ انواعش محدود است؛ و کامنت ندارد. فصل به ⁨JSON Schema⁩ و ⁨OpenAPI⁩ اشاره می‌کند: قرارداد را بیرون از پیام تعریف و اعتبارسنجی کنید. «بدون ⁨Schema⁩ داخلی» یعنی خودتان قرارداد را مدیریت کنید، نه اینکه اعتبارسنجی غیرممکن باشد. حالا به ⁨XML⁩ می‌رسیم.

</div>
-->

---
layout: default
class: sc
section: XML
---

<div class="sc-kicker">XML</div>

# XML: More Than Tags

<div class="sc-lead">A document stack — structure, namespaces, and mature tooling.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="60" y="20" width="800" height="55" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="460" y="42" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">Document</text>
<text x="460" y="62" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Elements + attributes</text>
</g>
<g class="sc-in" style="--d:.14s">
<rect x="60" y="90" width="250" height="70" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.6" />
<text x="185" y="120" text-anchor="middle" fill="#99f6e4" style="font-size: 16px" font-weight="800">Namespaces</text>
<text x="185" y="142" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">avoid name clashes</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="335" y="90" width="250" height="70" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.6" />
<text x="460" y="120" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="800">XSD</text>
<text x="460" y="142" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">schema / validation</text>
</g>
<g class="sc-in" style="--d:.26s">
<rect x="610" y="90" width="250" height="70" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="735" y="120" text-anchor="middle" fill="#c7d2fe" style="font-size: 16px" font-weight="800">XSLT</text>
<text x="735" y="142" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">transform documents</text>
</g>
<g class="sc-in" style="--d:.34s">
<rect x="200" y="180" width="520" height="70" rx="14" fill="rgba(216,180,254,0.1)" stroke="#d8b4fe" stroke-width="1.6" />
<text x="460" y="210" text-anchor="middle" fill="#e9d5ff" style="font-size: 16px" font-weight="800">XPath / XQuery</text>
<text x="460" y="232" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">query into the document tree</text>
</g>
</svg>

<!--
<div dir="rtl">

⁨XML⁩ فقط تگ باز و بسته نیست. سند از ⁨Element⁩ و ⁨Attribute⁩ ساخته می‌شود؛ ⁨Namespace⁩ از برخورد نام‌ها جلوگیری می‌کند؛ ⁨XSD⁩ قرارداد و اعتبارسنجی می‌دهد؛ ⁨XSLT⁩ سند را به شکل دیگری تبدیل می‌کند؛ و ⁨XPath⁩ یا ⁨XQuery⁩ داخل درخت سند جستجو می‌کنند. این پشته‌ی ابزار برای یکپارچه‌سازی‌های سازمانی بالغ و قدرتمند است، ولی پیچیدگی‌اش هم واقعی است.

از نظر حجم، مثال فصل نشان می‌دهد همان داده در ⁨JSON⁩ حدود ⁨312 B⁩ و در ⁨XML⁩ حدود ⁨489 B⁩ بوده است. این یک نمونه‌ی مشخص است، نه نسبت جهانی؛ اندازه‌ی واقعی به ساختار سند و تکرار تگ‌ها بستگی دارد. پیام این است که خوانایی و ابزار غنی، معمولاً با وربوز بودن همراه می‌شود.

</div>
-->

---
layout: default
class: sc
section: XML
---

<div class="sc-kicker">XML</div>

# When XML Still Fits

<div class="sc-lead">Legacy contracts and document workflows keep XML alive.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="30" width="200" height="100" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.7" />
<text x="130" y="75" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">SOAP &amp; legacy</text>
<text x="130" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">contracts</text>
</g>
<g class="sc-in" style="--d:.14s">
<rect x="250" y="30" width="200" height="100" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.7" />
<text x="350" y="75" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">Enterprise</text>
<text x="350" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">integrations</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="470" y="30" width="200" height="100" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.7" />
<text x="570" y="75" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Document-heavy</text>
<text x="570" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">formats</text>
</g>
<g class="sc-in" style="--d:.26s">
<rect x="690" y="30" width="200" height="100" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.7" />
<text x="790" y="75" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Validate &amp;</text>
<text x="790" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">transform</text>
</g>
<g class="sc-in" style="--d:.4s">
<rect x="160" y="170" width="600" height="70" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="460" y="200" text-anchor="middle" fill="#d5e0ee" style="font-size: 15px" font-weight="700">Mature tooling remains — verbosity and parse cost remain too</text>
<text x="460" y="222" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Keep XML where the contract already is XML</text>
</g>
</svg>

<!--
<div dir="rtl">

⁨XML⁩ هنوز در جای درستش زنده است. خیلی از قراردادهای ⁨SOAP⁩ و سیستم‌های قدیمی همین الان روی ⁨XML⁩ کار می‌کنند؛ یکپارچه‌سازی‌های سازمانی ابزار بالغ ⁨XSD⁩ و تبدیل سند دارند؛ فرمت‌های سندمحور به مدل درختی‌اش نزدیک‌اند؛ و وقتی اعتبارسنجی و تبدیل بخشی از جریان کاری است، اکوسیستم ⁨XML⁩ قوی است.

نکته این نیست که برای سرویس جدید همیشه ⁨XML⁩ انتخاب کنید. وربوزیته و پیچیدگی پارس هزینه‌ی واقعی‌اند. اما اگر قرارداد موجود ⁨XML⁩ است، یا تیم و ابزار اطراف همان قرارداد شکل گرفته، تعویض فرمت هزینه‌ی مهاجرت می‌آورد که ممکن است از صرفه‌ی فنی خام بیشتر باشد. حالا به خانواده‌ی باینری با قرارداد صریح می‌رسیم: ⁨Protobuf⁩.

</div>
-->

---
layout: default
class: sc
section: Protobuf
---

<div class="sc-kicker">Protobuf</div>

# Protobuf: Fields Become Tags

<div class="sc-lead">Field number travels on the wire — not the field name.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.7rem; align-items: start">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.85rem 1rem">
<div class="sc-chip" style="font-size: 0.7rem; padding: 0.08rem 0.5rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">.proto</div>
<div class="sc-mono mt-3" style="font-size: 0.92rem; color: #c7d2fe; line-height: 1.55">
message User {<br/>
&nbsp;&nbsp;string name = 1;<br/>
&nbsp;&nbsp;int32 id = 2;<br/>
}
</div>
<div class="sc-card-sub mt-2">Type + name + field number</div>
</div>
<div>
<svg viewBox="0 0 440 240" class="sc-svg">
<g class="sc-in" style="--d:.12s">
<rect x="20" y="20" width="120" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="80" y="52" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">.proto</text>
</g>
<g class="sc-in" style="--d:.2s">
<path d="M150 47 H190" stroke="#5eead4" stroke-width="2" />
<polygon points="190,42 202,47 190,52" fill="#5eead4" />
<rect x="210" y="20" width="140" height="55" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.5" />
<text x="280" y="52" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Generated code</text>
</g>
<g class="sc-in" style="--d:.28s">
<path d="M280 75 V100" stroke="#34d399" stroke-width="2" />
<rect x="180" y="100" width="200" height="55" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.5" />
<text x="280" y="132" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Binary message</text>
</g>
<g class="sc-in" style="--d:.38s">
<rect x="40" y="180" width="360" height="48" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.4" />
<text x="220" y="210" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Wire: field number · varint e.g. 1 → 1 B, 300 → 2 B</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

در ⁨Protobuf⁩ قرارداد را در فایل ⁨.proto⁩ می‌نویسید: برای هر فیلد، نوع، نام، و یک ⁨Field Number⁩. از روی این تعریف، کد تولید می‌شود و پیام روی سیم به شکل باینری فشرده می‌رود. نکته‌ی کلیدی این است که روی سیم نام فیلد سفر نمی‌کند؛ شماره‌ی فیلد و نوع سیم است که هویت داده را مشخص می‌کند.

همین مدل با ⁨gRPC⁩ خیلی جفت می‌شود. اعداد کوچک با ⁨Varint⁩ فشرده کد می‌شوند؛ در مثال فصل، عدد ⁨1⁩ یک بایت و عدد ⁨300⁩ دو بایت می‌گیرد. این یک واقعیت توضیحی است، نه معیار مطلق اندازه‌ی همه‌ی پیام‌ها. نتیجه‌ی عملی: پیام‌ها فشرده‌تر می‌شوند، ولی بدون ⁨Schema⁩ و ابزار مناسب خواندن خام سخت است.

</div>
-->

---
layout: default
class: sc
section: Protobuf
---

<div class="sc-kicker">Protobuf</div>

# Protobuf: Evolving a Contract

<div class="sc-lead">Compatibility has rules — not every edit is safe.</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="330" y="100" width="260" height="80" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.8" />
<text x="460" y="135" text-anchor="middle" fill="#a7f3d0" style="font-size: 16px" font-weight="800">One binary message</text>
<text x="460" y="158" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">tagged by field numbers</text>
</g>
<g class="sc-in" style="--d:.14s">
<rect x="40" y="40" width="220" height="70" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="150" y="70" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Old producer / schema</text>
<text x="150" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">writes known fields</text>
<path d="M260 90 H320" stroke="#7dd3fc" stroke-width="2" />
</g>
<g class="sc-in" style="--d:.2s">
<rect x="660" y="40" width="220" height="70" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="770" y="70" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">New consumer</text>
<text x="770" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">ignores unknown fields</text>
<path d="M600 130 H650" stroke="#a5b4fc" stroke-width="2" />
</g>
<g class="sc-in" style="--d:.28s">
<rect x="40" y="190" width="200" height="58" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.4" />
<text x="140" y="225" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Add → ignored if unknown</text>
</g>
<g class="sc-in" style="--d:.34s">
<rect x="260" y="190" width="200" height="58" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.4" />
<text x="360" y="225" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Remove → reserve number</text>
</g>
<g class="sc-in" style="--d:.4s">
<rect x="480" y="190" width="200" height="58" rx="12" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.4" />
<text x="580" y="225" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">Rename → wire # stays</text>
</g>
<g class="sc-in" style="--d:.46s">
<rect x="700" y="190" width="180" height="58" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.4" />
<text x="790" y="225" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="700">Type change → check</text>
</g>
</svg>

<!--
<div dir="rtl">

تکامل قرارداد در ⁨Protobuf⁩ قانون دارد. اگر فیلدی اضافه کنید، مصرف‌کننده‌ی قدیمی معمولاً فیلد ناشناخته را نادیده می‌گیرد. اگر فیلدی را حذف می‌کنید، شماره‌اش را ⁨Reserve⁩ کنید تا کسی بعداً همان شماره را برای معنی دیگری دوباره استفاده نکند. تغییر نام در کد ممکن است بی‌خطر باشد چون روی سیم همان شماره می‌ماند.

اما تغییر نوع همیشه امن نیست؛ باید سازگاری را صریحاً بررسی کنید. پیام این اسلاید این نیست که «هر تغییری مجاز است»، بلکه این است که سازگاری به شماره‌ی فیلد و رفتار مصرف‌کننده وابسته است. بدون رعایت این قواعد، نسخه‌های قدیمی و جدید پیام یکدیگر را اشتباه تفسیر می‌کنند.

</div>
-->

---
layout: default
class: sc
section: Protobuf
---

<div class="sc-kicker">Protobuf</div>

# When Protobuf Fits

<div class="sc-lead">Speed and compactness — with schema coordination.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="90" width="150" height="80" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.7" />
<text x="115" y="125" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">Service A</text>
<text x="115" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">producer</text>
</g>
<g class="sc-in" style="--d:.14s">
<path d="M200 130 H270" stroke="#a5b4fc" stroke-width="2.2" />
<polygon points="270,125 282,130 270,135" fill="#a5b4fc" />
<rect x="290" y="90" width="160" height="80" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.7" />
<text x="370" y="125" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">gRPC</text>
<text x="370" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">binary RPC</text>
</g>
<g class="sc-in" style="--d:.2s">
<path d="M460 130 H530" stroke="#34d399" stroke-width="2.2" />
<polygon points="530,125 542,130 530,135" fill="#34d399" />
<rect x="550" y="90" width="150" height="80" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.7" />
<text x="625" y="125" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">Service B</text>
<text x="625" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">consumer</text>
</g>
<g class="sc-in" style="--d:.28s">
<rect x="740" y="40" width="150" height="180" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.6" />
<text x="815" y="85" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Tooling</text>
<text x="815" y="115" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">.proto</text>
<text x="815" y="140" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">codegen</text>
<text x="815" y="165" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">schema</text>
<text x="815" y="190" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">discipline</text>
</g>
<g class="sc-in" style="--d:.4s">
<text x="370" y="230" text-anchor="middle" fill="#d5e0ee" style="font-size: 14px" font-weight="600">Internal services · high-volume · bandwidth-sensitive clients</text>
<text x="370" y="255" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Requires schema &amp; tooling · less direct inspectability</text>
</g>
</svg>

<!--
<div dir="rtl">

⁨Protobuf⁩ وقتی می‌درخشد که تماس داخلی سرویس‌ها، حجم پیام بالا، یا محدودیت پهنای باند—مثل کلاینت موبایل یا ⁨IoT⁩—مهم باشد. جفت شدنش با ⁨gRPC⁩ مسیر ⁨RPC⁩ باینری کارآمدی می‌سازد: قرارداد واضح، پیام فشرده، و کد تولیدشده.

هزینه‌اش هم روشن است: باید ⁨Schema⁩ را هماهنگ نگه دارید، ابزار تولید کد داشته باشید، و برای دیباگ به ابزار وابسته باشید چون پیام خام مثل ⁨JSON⁩ خوانا نیست. اگر تیم آماده‌ی این هماهنگی نباشد، سرعت روی سیم به‌تنهایی کافی نیست. در مقابل، ⁨Avro⁩ مدل دیگری برای تکامل قرارداد دارد که برای داده‌های ماندگار خیلی مناسب است.

</div>
-->

---
layout: default
class: sc
section: Avro
---

<div class="sc-kicker">Avro</div>

# Avro: Writer Schema Meets Reader Schema

<div class="sc-lead">Fields map by name — both schemas matter at read time.</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="40" width="200" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.7" />
<text x="140" y="80" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Writer schema</text>
<text x="140" y="105" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">how data was written</text>
</g>
<g class="sc-in" style="--d:.14s">
<rect x="280" y="55" width="180" height="60" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.7" />
<text x="370" y="90" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">Binary data</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="500" y="40" width="200" height="90" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.7" />
<text x="600" y="80" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Reader schema</text>
<text x="600" y="105" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">what reader expects</text>
</g>
<g class="sc-in" style="--d:.28s">
<path d="M240 85 H270" stroke="#f4c14a" stroke-width="2" />
<path d="M460 85 H490" stroke="#a5b4fc" stroke-width="2" />
<rect x="740" y="40" width="150" height="90" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.7" />
<text x="815" y="80" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Resolved</text>
<text x="815" y="105" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">by field name</text>
</g>
<g class="sc-in" style="--d:.4s">
<rect x="80" y="170" width="250" height="70" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="205" y="200" text-anchor="middle" fill="#d5e0ee" style="font-size: 14px" font-weight="700">Defaults for missing fields</text>
<text x="205" y="222" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">reader fills what writer omitted</text>
</g>
<g class="sc-in" style="--d:.46s">
<rect x="360" y="170" width="250" height="70" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="485" y="200" text-anchor="middle" fill="#d5e0ee" style="font-size: 14px" font-weight="700">Skip extra fields</text>
<text x="485" y="222" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">reader ignores unknown extras</text>
</g>
<g class="sc-in" style="--d:.52s">
<rect x="640" y="170" width="250" height="70" rx="12" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.4" />
<text x="765" y="200" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="700">Contrast: Protobuf</text>
<text x="765" y="222" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">identity by field number</text>
</g>
</svg>

<!--
<div dir="rtl">

مدل ⁨Avro⁩ با ⁨Protobuf⁩ فرق دارد. هنگام خواندن، هم ⁨Writer Schema⁩—یعنی قراردادی که داده با آن نوشته شده—و هم ⁨Reader Schema⁩—یعنی قراردادی که مصرف‌کننده انتظار دارد—لازم‌اند. تطبیق فیلدها بر اساس نام انجام می‌شود: اگر فیلدی در داده نباشد ولی در خواننده ⁨Default⁩ داشته باشد، مقدار پیش‌فرض پر می‌شود؛ اگر فیلد اضافی باشد، خواننده می‌تواند ردش کند.

این مدل برای داده‌ی ماندگار خیلی مناسب است، چون سال‌ها بعد هنوز می‌توانید با دانستن ⁨Schema⁩ نویسنده، داده را بازخوانی کنید. برخلاف ⁨Protobuf⁩ که هویت فیلد روی سیم شماره‌ی فیلد است، اینجا نام و دو ⁨Schema⁩ نقش محوری دارند. به همین دلیل مدیریت ⁨Schema⁩ بخشی از طراحی سیستم می‌شود، نه جزئیات فرعی.

</div>
-->

---
layout: default
class: sc
section: Avro
---

<div class="sc-kicker">Avro</div>

# Avro + Schema Registry

<div class="sc-lead">Store the schema once; send a small ID with each message.</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="30" y="110" width="140" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="100" y="150" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">Producer</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M175 130 H230" stroke="#f4c14a" stroke-width="2" />
<polygon points="230,125 242,130 230,135" fill="#f4c14a" />
<rect x="250" y="40" width="170" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="335" y="70" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Schema Registry</text>
<text x="335" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">register → ID</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M175 160 H290" stroke="#34d399" stroke-width="2" />
<polygon points="290,155 302,160 290,165" fill="#34d399" />
<rect x="310" y="140" width="200" height="70" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.6" />
<text x="410" y="170" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Kafka</text>
<text x="410" y="192" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">ID + binary data</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M520 175 H600" stroke="#a5b4fc" stroke-width="2" />
<polygon points="600,170 612,175 600,180" fill="#a5b4fc" />
<rect x="620" y="110" width="140" height="70" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="690" y="150" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Consumer</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<path d="M690 110 V90 H335 V110" stroke="#f4c14a" stroke-width="1.8" stroke-dasharray="6 4" fill="none" />
<text x="520" y="78" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">resolve schema by ID</text>
</g>
<g class="sc-in" style="--d:.4s">
<rect x="200" y="240" width="520" height="40" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.3" />
<text x="460" y="266" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Per-message ID overhead ≈ 4–5 bytes (chapter estimate)</text>
</g>
</svg>

<!--
<div dir="rtl">

در جریان‌های رویدادی مثل ⁨Kafka⁩، معمولاً کل ⁨Schema⁩ را داخل هر پیام نمی‌فرستند. تولیدکننده ⁨Schema⁩ را در ⁨Schema Registry⁩ ثبت می‌کند، یک شناسه می‌گیرد، و همراه داده فقط همان ⁨ID⁩ را می‌فرستد. مصرف‌کننده با ⁨ID⁩، ⁨Writer Schema⁩ را از رجیستری می‌گیرد و داده را می‌خواند.

فصل منبع سربار این شناسه را تقریباً چهار تا پنج بایت در هر پیام برآورد می‌کند—باز هم یک تخمین فصل، نه تضمین برای همه‌ی پیاده‌سازی‌ها. فایده‌ی اصلی این است که قرارداد متمرکز می‌ماند و پیام‌ها فشرده می‌مانند؛ هزینه‌اش هم وابستگی به رجیستری و انضباط ثبت ⁨Schema⁩ است.

</div>
-->

---
layout: default
class: sc
section: Avro
---

<div class="sc-kicker">Avro</div>

# Avro: Compatibility Is a Policy

<div class="sc-lead">Backward and forward are different promises.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.75rem; align-items: start">
<div>
<svg viewBox="0 0 430 230" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="20" width="160" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.6" />
<text x="110" y="52" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">New reader</text>
<path d="M200 47 H250" stroke="#5eead4" stroke-width="2.4" />
<polygon points="250,42 262,47 250,52" fill="#5eead4" />
<rect x="270" y="20" width="140" height="55" rx="12" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="340" y="52" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Old data</text>
<text x="215" y="95" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Backward</text>
</g>
<g class="sc-in" style="--d:.18s">
<rect x="30" y="125" width="160" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="110" y="157" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">Old reader</text>
<path d="M200 152 H250" stroke="#a5b4fc" stroke-width="2.4" />
<polygon points="250,147 262,152 250,157" fill="#a5b4fc" />
<rect x="270" y="125" width="140" height="55" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.6" />
<text x="340" y="157" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">New data</text>
<text x="215" y="210" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="700">Forward</text>
</g>
</svg>
</div>
<div class="sc-card sc-in" style="--d:.22s; padding: 0.9rem 1rem">
<div class="sc-chip gold" style="font-size: 0.72rem; padding: 0.1rem 0.5rem">Safe patterns</div>
<div class="mt-3 flex flex-col gap-3">
<div>
<div style="font-size: 1.05rem; color: #fde68a; font-weight: 700">Defaults enable safe additions</div>
<div class="sc-card-sub">Missing field → fill default</div>
</div>
<div>
<div style="font-size: 1.05rem; color: #fde68a; font-weight: 700">Aliases help renames</div>
<div class="sc-card-sub">Map old names to new names</div>
</div>
<div style="font-size: 0.95rem; color: #fda4af; font-weight: 600; margin-top: 0.3rem">Add without default → not backward compatible</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

سازگاری در ⁨Avro⁩ یک سیاست است، نه خاصیت جادویی. ⁨Backward Compatibility⁩ یعنی کد جدید بتواند داده‌ی قدیمی را بخواند. ⁨Forward Compatibility⁩ یعنی کد قدیمی بتواند داده‌ی جدید را بخواند. این دو جهت یکی نیستند و هر تغییر باید نسبت به جهت موردنیاز سنجیده شود.

⁨Default⁩ها اضافه کردن امن فیلد را ممکن می‌کنند، چون خواننده‌ای که فیلد را ندارد می‌تواند مقدار پیش‌فرض بگذارد. ⁨Alias⁩ها برای تغییر نام کمک می‌کنند. اما طبق منبع، افزودن فیلد بدون ⁨Default⁩ با سازگاری پس‌رو سازگار نیست. پس هر ویرایشی امن نیست؛ سیاست رجیستری و قواعد تغییر را باید عمداً انتخاب کنید.

</div>
-->

---
layout: default
class: sc
section: Avro
---

<div class="sc-kicker">Avro</div>

# When Avro Fits

<div class="sc-lead">Long-lived events need writer schemas that stay recoverable.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="100" width="160" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.7" />
<text x="120" y="135" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Event history</text>
<text x="120" y="158" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Kafka / store</text>
</g>
<g class="sc-in" style="--d:.14s">
<path d="M210 140 H280" stroke="#5eead4" stroke-width="2.2" />
<polygon points="280,135 292,140 280,145" fill="#5eead4" />
<rect x="300" y="40" width="180" height="80" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.6" />
<text x="390" y="75" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">New consumer</text>
<text x="390" y="98" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">reader schema v2</text>
</g>
<g class="sc-in" style="--d:.2s">
<path d="M210 140 H280" stroke="#a5b4fc" stroke-width="2.2" />
<path d="M280 160 H300" stroke="#a5b4fc" stroke-width="2.2" />
<rect x="300" y="160" width="180" height="80" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="390" y="195" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">Old consumer</text>
<text x="390" y="218" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">reader schema v1</text>
</g>
<g class="sc-in" style="--d:.3s">
<rect x="540" y="50" width="340" height="180" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="710" y="90" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Strong fits</text>
<text x="710" y="125" text-anchor="middle" fill="#d5e0ee" style="font-size: 14px">Kafka + Schema Registry</text>
<text x="710" y="155" text-anchor="middle" fill="#d5e0ee" style="font-size: 14px">Hadoop / Spark / Hive</text>
<text x="710" y="185" text-anchor="middle" fill="#d5e0ee" style="font-size: 14px">Long-lived stored data</text>
<text x="710" y="215" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Writer schema required</text>
</g>
</svg>

<!--
<div dir="rtl">

⁨Avro⁩ برای جریان رویداد ⁨Kafka⁩، کار با ⁨Schema Registry⁩، و اکوسیستم داده‌ی بزرگ مثل ⁨Hadoop⁩، ⁨Spark⁩ و ⁨Hive⁩ انتخاب رایجی است. وقتی داده ماه‌ها یا سال‌ها نگه داشته می‌شود و مصرف‌کننده‌های قدیمی و جدید هم‌زمان روی همان تاریخچه کار می‌کنند، داشتن ⁨Writer Schema⁩ قابل بازیابی حیاتی است.

این قدرت رایگان نیست: باید مدیریت ⁨Schema⁩، سیاست سازگاری، و رجیستری را جدی بگیرید. اگر تیم حاضر نیست قرارداد را مثل یک دارایی سیستم نگه دارد، مدل ⁨Avro⁩ بیشتر از آنکه کمک کند اصطکاک می‌سازد. حالا به فرمت باینری بدون ⁨Schema⁩ اجباری می‌رسیم: ⁨MessagePack⁩.

</div>
-->

---
layout: default
class: sc
section: MessagePack
---

<div class="sc-kicker">MessagePack</div>

# MessagePack: JSON-Like, Binary

<div class="sc-lead">Same small values — fewer bytes. No required schema.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<text x="120" y="40" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" font-weight="700">Value</text>
<text x="340" y="40" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">JSON bytes</text>
<text x="560" y="40" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="700">MessagePack</text>
<text x="760" y="40" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" font-weight="700">Idea</text>
</g>
<g class="sc-in" style="--d:.14s">
<rect x="40" y="55" width="840" height="55" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" stroke-width="1.3" />
<text x="120" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size: 16px" font-weight="700" class="sc-mono">true</text>
<text x="340" y="90" text-anchor="middle" fill="#99f6e4" style="font-size: 16px" font-weight="700">4 →</text>
<text x="560" y="90" text-anchor="middle" fill="#fda4af" style="font-size: 16px" font-weight="800">1 B</text>
<text x="760" y="90" text-anchor="middle" fill="#93a6bd" style="font-size: 14px">type prefix</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="40" y="125" width="840" height="55" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" stroke-width="1.3" />
<text x="120" y="160" text-anchor="middle" fill="#eaf0f8" style="font-size: 16px" font-weight="700" class="sc-mono">123</text>
<text x="340" y="160" text-anchor="middle" fill="#99f6e4" style="font-size: 16px" font-weight="700">3 →</text>
<text x="560" y="160" text-anchor="middle" fill="#fda4af" style="font-size: 16px" font-weight="800">1 B</text>
<text x="760" y="160" text-anchor="middle" fill="#93a6bd" style="font-size: 14px">small int packing</text>
</g>
<g class="sc-in" style="--d:.26s">
<rect x="40" y="195" width="840" height="55" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" stroke-width="1.3" />
<text x="120" y="230" text-anchor="middle" fill="#eaf0f8" style="font-size: 16px" font-weight="700" class="sc-mono">[1,2,3]</text>
<text x="340" y="230" text-anchor="middle" fill="#99f6e4" style="font-size: 16px" font-weight="700">7 →</text>
<text x="560" y="230" text-anchor="middle" fill="#fda4af" style="font-size: 16px" font-weight="800">4 B</text>
<text x="760" y="230" text-anchor="middle" fill="#93a6bd" style="font-size: 14px">compact array</text>
</g>
</svg>

<!--
<div dir="rtl">

⁨MessagePack⁩ ساختار شبیه ⁨JSON⁩ دارد، ولی به شکل باینری نوشته می‌شود و ⁨Schema⁩ اجباری ندارد. مقادیر کوچک با پیشوند نوع فشرده می‌شوند: در مثال فصل، ⁨true⁩ از چهار بایت متنی به یک بایت می‌رسد، عدد ⁨123⁩ از سه به یک، و آرایه‌ی ⁨[1,2,3]⁩ از هفت به چهار بایت.

این صرفه‌جویی برای کش یا مسیرهای بلادرنگ جذاب است. اما محدودیت‌های مدیریت تغییر شبیه دنیای بدون قرارداد سخت‌گیرانه‌ی ⁨JSON⁩ می‌ماند؛ و نام فیلدها هنوز در داده می‌آیند. پس ⁨MessagePack⁩ میان‌برِ «کوچک‌تر از ⁨JSON⁩ بدون ساختن اکوسیستم ⁨Schema⁩» است، نه جایگزین کامل ⁨Protobuf⁩ یا ⁨Avro⁩ برای تکامل بلندمدت قرارداد.

</div>
-->

---
layout: default
class: sc
section: Thrift
---

<div class="sc-kicker">Thrift</div>

# Thrift: Serialization + RPC

<div class="sc-lead">One IDL — multiple protocols and generated services.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="95" width="180" height="90" rx="16" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" stroke-width="1.8" />
<text x="130" y="135" text-anchor="middle" fill="#e9d5ff" style="font-size: 17px" font-weight="800">IDL</text>
<text x="130" y="160" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">one definition</text>
</g>
<g class="sc-in" style="--d:.16s">
<path d="M230 120 H300" stroke="#5eead4" stroke-width="2" />
<path d="M230 160 H300" stroke="#a5b4fc" stroke-width="2" />
<rect x="310" y="40" width="220" height="90" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.6" />
<text x="420" y="80" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">Generated services</text>
<text x="420" y="105" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">RPC stubs / handlers</text>
</g>
<g class="sc-in" style="--d:.22s">
<rect x="310" y="160" width="220" height="90" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="420" y="200" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Encoding options</text>
<text x="420" y="225" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">choose a protocol</text>
</g>
<g class="sc-in" style="--d:.32s">
<rect x="580" y="55" width="300" height="170" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="730" y="95" text-anchor="middle" fill="#e9d5ff" style="font-size: 14px" font-weight="800">Protocols</text>
<text x="730" y="130" text-anchor="middle" fill="#d5e0ee" style="font-size: 14px">Binary · Compact</text>
<text x="730" y="160" text-anchor="middle" fill="#d5e0ee" style="font-size: 14px">JSON · SimpleJSON</text>
<text x="730" y="195" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">One framework, many wires</text>
</g>
</svg>

<!--
<div dir="rtl">

⁨Thrift⁩ هم سریالایز می‌کند و هم چارچوب ⁨RPC⁩ می‌دهد. از یک ⁨IDL⁩ سرویس و ساختار داده تعریف می‌کنید، کد تولید می‌شود، و بعد می‌توانید بین پروتکل‌هایی مثل ⁨Binary⁩، ⁨Compact⁩، ⁨JSON⁩ و ⁨SimpleJSON⁩ انتخاب کنید. یعنی یک چارچوب، چند شکل انتقال.

این انعطاف ارزش دارد، ولی هماهنگی هم می‌خواهد: تولیدکننده و مصرف‌کننده باید روی همان پروتکل توافق کنند. اگر در سازمانتان نصب و قرارداد ⁨Thrift⁩ از قبل وجود دارد، ادامه‌ی همان مسیر اغلب عاقلانه‌تر از معرفی پشته‌ی جدید است. انتخاب فرمت فقط مقایسه‌ی میکروبنچمارک نیست؛ اکوسیستم موجود بخشی از تصمیم است.

</div>
-->

---
layout: default
class: sc
section: Performance
---

<div class="sc-kicker">Performance</div>

# Performance: Direction, Not a Promise

<div class="sc-lead">Rough chapter ranges — workload-dependent.</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<text x="40" y="40" fill="#93a6bd" style="font-size: 13px" font-weight="700">Relative size vs JSON (chapter ranges)</text>
</g>
<!-- JSON baseline -->
<g class="sc-in" style="--d:.12s">
<text x="40" y="85" fill="#99f6e4" style="font-size: 14px" font-weight="700">JSON</text>
<rect x="160" y="68" width="400" height="28" rx="8" fill="rgba(94,234,212,0.25)" stroke="#5eead4" stroke-width="1.4" />
<text x="580" y="88" fill="#93a6bd" style="font-size: 13px">1.0× baseline</text>
</g>
<!-- XML -->
<g class="sc-in" style="--d:.18s">
<text x="40" y="135" fill="#bae6fd" style="font-size: 14px" font-weight="700">XML</text>
<rect x="160" y="118" width="560" height="28" rx="8" fill="rgba(125,211,252,0.22)" stroke="#7dd3fc" stroke-width="1.4" />
<text x="740" y="138" fill="#93a6bd" style="font-size: 13px">~1.3–1.5×</text>
</g>
<!-- MessagePack -->
<g class="sc-in" style="--d:.24s">
<text x="40" y="185" fill="#fda4af" style="font-size: 14px" font-weight="700">MessagePack</text>
<rect x="160" y="168" width="260" height="28" rx="8" fill="rgba(251,113,133,0.22)" stroke="#fb7185" stroke-width="1.4" />
<text x="440" y="188" fill="#93a6bd" style="font-size: 13px">~0.5–0.8×</text>
</g>
<!-- Protobuf/Avro/Thrift -->
<g class="sc-in" style="--d:.3s">
<text x="40" y="235" fill="#c7d2fe" style="font-size: 14px" font-weight="700">PB / Avro / Thrift</text>
<rect x="160" y="218" width="140" height="28" rx="8" fill="rgba(165,180,252,0.25)" stroke="#a5b4fc" stroke-width="1.4" />
<text x="320" y="238" fill="#93a6bd" style="font-size: 13px">binary ~0.2–0.4×</text>
</g>
<g class="sc-in" style="--d:.4s">
<text x="460" y="270" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="600">Rough chapter ranges · not a benchmark of your system</text>
</g>
</svg>

<!--
<div dir="rtl">

اعداد عملکرد را باید به‌عنوان جهت ببینید، نه وعده. در برآورد فصل، ⁨JSON⁩ خط پایه است؛ ⁨XML⁩ معمولاً بزرگ‌تر و اغلب کندتر؛ ⁨MessagePack⁩ کوچک‌تر و اغلب سریع‌تر؛ و باینری‌های ⁨Protobuf⁩، ⁨Avro⁩ و ⁨Thrift⁩ معمولاً فشرده و سریع‌اند. بازه‌های تقریبی نسبت به ⁨JSON⁩ در اسلاید آمده: حدود ⁨1.3–1.5×⁩ برای ⁨XML⁩، ⁨0.5–0.8×⁩ برای ⁨MessagePack⁩، و ⁨0.2–0.4×⁩ برای باینری‌های قراردادی.

این‌ها به پیاده‌سازی، شکل ⁨Payload⁩، و محیط اجرا وابسته‌اند. بنچمارک فصل شما را تضمین نمی‌کند. تصمیم نهایی را با اندازه‌گیری روی داده‌ی واقعی خودتان بگیرید، نه با حفظ کردن یک جدول عمومی.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Decision</div>

# Choose by Constraints

<div class="sc-lead">Start from the constraint — then pick the format family.</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="20" width="420" height="55" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.5" />
<text x="240" y="54" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="700">Human-readable? → JSON / XML</text>
</g>
<g class="sc-in" style="--d:.14s">
<rect x="470" y="20" width="420" height="55" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.5" />
<text x="680" y="54" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="700">Schema evolution critical? → Avro / Protobuf</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="30" y="100" width="420" height="55" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.5" />
<text x="240" y="134" text-anchor="middle" fill="#fda4af" style="font-size: 15px" font-weight="700">Schemaless but smaller? → MessagePack</text>
</g>
<g class="sc-in" style="--d:.26s">
<rect x="470" y="100" width="420" height="55" rx="12" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="680" y="134" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="700">RPC framework? → Thrift or Protobuf + gRPC</text>
</g>
<g class="sc-in" style="--d:.4s">
<rect x="150" y="190" width="620" height="60" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="460" y="226" text-anchor="middle" fill="#d5e0ee" style="font-size: 15px" font-weight="700">Ecosystem and existing contracts matter as much as speed</text>
</g>
</svg>

<!--
<div dir="rtl">

به‌جای پرسیدن «بهترین فرمت چیست؟»، از قید مسئله شروع کنید. اگر انسان باید پیام را بخواند یا ویرایش کند، ⁨JSON⁩ یا ⁨XML⁩. اگر تکامل ⁨Schema⁩ حیاتی است، ⁨Avro⁩ یا ⁨Protobuf⁩. اگر می‌خواهید شبیه ⁨JSON⁩ بمانید ولی کوچک‌تر شوید و ⁨Schema⁩ اجباری نمی‌خواهید، ⁨MessagePack⁩. اگر به چارچوب ⁨RPC⁩ نیاز دارید، ⁨Thrift⁩ یا ⁨Protobuf⁩ به‌همراه ⁨gRPC⁩.

سرعت فقط یکی از ورودی‌هاست. اکوسیستم تیم، قراردادهای موجود، ابزار دیباگ، و هزینه‌ی مهاجرت معمولاً به اندازه‌ی بایت‌های ذخیره‌شده مهم‌اند. مسیر تصمیم کوتاه و صریح نگه دارید؛ فلوچارت غول‌پیکر کمکی به انتخاب واقعی نمی‌کند.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Decision</div>

# Common Use Cases

<div class="sc-lead">Chapter recommendations — not exclusive laws.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div>
<table class="sc-table" style="font-size: 0.95rem">
<tbody>
<tr><td style="width: 58%; color: #d5e0ee; font-weight: 600">Public REST</td><td style="color: #99f6e4">JSON</td></tr>
<tr><td style="color: #d5e0ee; font-weight: 600">Internal RPC</td><td style="color: #c7d2fe">Protobuf + gRPC</td></tr>
<tr><td style="color: #d5e0ee; font-weight: 600">Kafka events</td><td style="color: #fde68a">Avro + Registry</td></tr>
<tr><td style="color: #d5e0ee; font-weight: 600">Cache</td><td style="color: #fda4af">MessagePack</td></tr>
</tbody>
</table>
</div>
<div>
<table class="sc-table" style="font-size: 0.95rem">
<tbody>
<tr><td style="width: 58%; color: #d5e0ee; font-weight: 600">Legacy enterprise</td><td style="color: #bae6fd">XML</td></tr>
<tr><td style="color: #d5e0ee; font-weight: 600">Configuration</td><td style="color: #99f6e4">JSON or YAML</td></tr>
<tr><td style="color: #d5e0ee; font-weight: 600">Big data</td><td style="color: #fde68a">Avro or Parquet</td></tr>
<tr><td style="color: #d5e0ee; font-weight: 600">Mobile / IoT</td><td style="color: #c7d2fe">Protobuf</td></tr>
</tbody>
</table>
</div>
</div>
<div class="sc-card sc-in mt-2" style="--d:.25s; padding: 0.55rem 1rem; border-color: rgba(244,193,74,0.35)">
<div style="font-size: 0.92rem; color: #fde68a">Treat these as starting maps. Local constraints can override any row.</div>
</div>

<!--
<div dir="rtl">

فصل برای مسیرهای رایج پیشنهادهایی می‌دهد: ⁨REST⁩ عمومی معمولاً ⁨JSON⁩؛ ⁨RPC⁩ داخلی ⁨Protobuf⁩ با ⁨gRPC⁩؛ رویدادهای ⁨Kafka⁩ با ⁨Avro⁩ و ⁨Schema Registry⁩؛ کش با ⁨MessagePack⁩؛ یکپارچه‌سازی سازمانی قدیمی با ⁨XML⁩؛ تنظیمات با ⁨JSON⁩ یا ⁨YAML⁩؛ داده‌ی بزرگ با ⁨Avro⁩ یا ⁨Parquet⁩. مثال دیگر برای ⁨Protobuf⁩ کلاینت‌های موبایل و ⁨IoT⁩ است که پهنای باند حساس‌اند.

این‌ها قانون انحصاری نیستند. اگر قرارداد موجود چیز دیگری است، یا تیم ابزار متفاوتی دارد، همان قید محلی مقدم است. جدول را به‌عنوان نقشه‌ی شروع ببینید، نه حکم نهایی. حالا به قلب مسئله‌ی بلندمدت می‌رسیم: وقتی شکل رویداد عوض می‌شود چه می‌شود؟

</div>
-->

---
layout: default
class: sc
section: Evolution
---

<div class="sc-kicker">Evolution</div>

# The Schema Evolution Problem

<div class="sc-lead">Add a timestamp — then ask who still has to read the event.</div>

<svg viewBox="0 0 920 285" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="30" width="200" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="140" y="60" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Event v1</text>
<text x="140" y="82" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">no timestamp</text>
</g>
<g class="sc-in" style="--d:.14s">
<path d="M250 65 H320" stroke="#5eead4" stroke-width="2" />
<rect x="330" y="30" width="220" height="70" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.6" />
<text x="440" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Queue / log</text>
<text x="440" y="82" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">stores many versions</text>
</g>
<g class="sc-in" style="--d:.2s">
<path d="M560 50 H620" stroke="#f4c14a" stroke-width="2" />
<path d="M560 80 H620" stroke="#a5b4fc" stroke-width="2" />
<rect x="630" y="15" width="250" height="50" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.5" />
<text x="755" y="47" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">New consumer</text>
<rect x="630" y="80" width="250" height="50" rx="12" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="755" y="112" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="700">Old consumer</text>
</g>
<g class="sc-in" style="--d:.3s">
<rect x="40" y="140" width="200" height="55" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.4" />
<text x="140" y="174" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="700">Add timestamp?</text>
</g>
<g class="sc-in" style="--d:.36s">
<rect x="270" y="140" width="190" height="55" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.4" />
<text x="365" y="174" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="700">Old consumer?</text>
</g>
<g class="sc-in" style="--d:.42s">
<rect x="490" y="140" width="180" height="55" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.4" />
<text x="580" y="174" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="700">Old producer?</text>
</g>
<g class="sc-in" style="--d:.48s">
<rect x="700" y="140" width="180" height="55" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.4" />
<text x="790" y="174" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="700">Stored old data?</text>
</g>
<g class="sc-in" style="--d:.56s">
<rect x="160" y="220" width="600" height="45" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="460" y="248" text-anchor="middle" fill="#d5e0ee" style="font-size: 14px" font-weight="600">Change management is a format decision</text>
</g>
</svg>

<!--
<div dir="rtl">

یک آزمایش فکری ساده‌ی فصل را در نظر بگیرید: می‌خواهید به یک رویداد فیلد ⁨timestamp⁩ اضافه کنید. بلافاصله چند سؤال باز می‌شود. مصرف‌کننده‌ی قدیمی چطور با فیلد جدید کنار می‌آید؟ تولیدکننده‌ی قدیمی که هنوز فیلد را نمی‌فرستد چه؟ داده‌ی قدیمی ذخیره‌شده در صف یا لاگ چطور خوانده می‌شود؟

این‌ها جزئیات پیاده‌سازی فرعی نیستند؛ بخشی از انتخاب فرمت‌اند. بعضی فرمت‌ها برای نادیده گرفتن فیلد ناشناخته، پر کردن ⁨Default⁩، یا نگه‌داشتن ⁨Writer Schema⁩ ابزار روشن دارند؛ بعضی این بار را به کد برنامه می‌سپارند. پس قبل از اضافه کردن یک فیلد ساده، باید ببینید مسیر ارتقا و خواندن داده‌ی تاریخی چگونه است.

</div>
-->

---
layout: default
class: sc
section: Evolution
---

<div class="sc-kicker">Evolution</div>

# Backward, Forward, Full

<div class="sc-lead">Three compatibility promises — know which one you need.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="40" width="270" height="180" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.7" />
<text x="165" y="85" text-anchor="middle" fill="#99f6e4" style="font-size: 18px" font-weight="800">Backward</text>
<text x="165" y="125" text-anchor="middle" fill="#d5e0ee" style="font-size: 15px">New code</text>
<path d="M120 145 H210" stroke="#5eead4" stroke-width="2.4" />
<polygon points="120,140 108,145 120,150" fill="#5eead4" />
<text x="165" y="180" text-anchor="middle" fill="#d5e0ee" style="font-size: 15px">Old data</text>
</g>
<g class="sc-in" style="--d:.16s">
<rect x="325" y="40" width="270" height="180" rx="16" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.7" />
<text x="460" y="85" text-anchor="middle" fill="#c7d2fe" style="font-size: 18px" font-weight="800">Forward</text>
<text x="460" y="125" text-anchor="middle" fill="#d5e0ee" style="font-size: 15px">Old code</text>
<path d="M415 145 H505" stroke="#a5b4fc" stroke-width="2.4" />
<polygon points="415,140 403,145 415,150" fill="#a5b4fc" />
<text x="460" y="180" text-anchor="middle" fill="#d5e0ee" style="font-size: 15px">New data</text>
</g>
<g class="sc-in" style="--d:.24s">
<rect x="620" y="40" width="270" height="180" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.7" />
<text x="755" y="85" text-anchor="middle" fill="#fde68a" style="font-size: 18px" font-weight="800">Full</text>
<text x="755" y="130" text-anchor="middle" fill="#d5e0ee" style="font-size: 15px">Both directions</text>
<text x="755" y="165" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">new↔old data</text>
<text x="755" y="190" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">and code</text>
</g>
</svg>

<!--
<div dir="rtl">

سه وعده‌ی سازگاری را جدا نگه دارید. ⁨Backward⁩ یعنی کد جدید داده‌ی قدیمی را می‌خواند—مثلاً با ⁨Default⁩ برای فیلدی که در داده نیست. ⁨Forward⁩ یعنی کد قدیمی داده‌ی جدید را تحمل می‌کند—مثلاً با نادیده گرفتن فیلد ناشناخته. ⁨Full⁩ هر دو جهت را می‌خواهد و سخت‌گیرانه‌تر است.

سازگاری فقط روی کاغذ فرمت نیست؛ به رفتار مصرف‌کننده و قواعد ⁨Schema⁩ بستگی دارد. اگر مصرف‌کننده با فیلد ناشناخته خطا بدهد، حتی فرمتی که از نظر تئوری ⁨Forward-compatible⁩ است در عمل می‌شکند. قبل از انتشار تغییر، مشخص کنید کدام جهت را واقعاً لازم دارید و همان را تست کنید.

</div>
-->

---
layout: default
class: sc
section: Evolution
---

<div class="sc-kicker">Evolution</div>

# Changes Are Not Equally Safe

<div class="sc-lead">Same edit, different risk — depending on the format and rules.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.65rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.75rem 0.9rem">
<div class="sc-chip good" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">Safer patterns</div>
<div class="mt-3" style="font-size: 1.05rem; color: #a7f3d0; font-weight: 700">Add optional / defaulted field</div>
<div class="sc-card-sub mt-1">Protobuf unknown fields · Avro defaults</div>
<div class="mt-3" style="font-size: 1.05rem; color: #a7f3d0; font-weight: 700">Rename with care</div>
<div class="sc-card-sub mt-1">Keep field number · use Avro aliases</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.75rem 0.9rem; border-color: rgba(251,113,133,0.35)">
<div class="sc-chip bad" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">Higher risk</div>
<div class="mt-3" style="font-size: 1.05rem; color: #fda4af; font-weight: 700">Remove field carefully</div>
<div class="sc-card-sub mt-1">Reserve numbers · plan readers first</div>
<div class="mt-3" style="font-size: 1.05rem; color: #fda4af; font-weight: 700">Type change</div>
<div class="sc-card-sub mt-1">Compatibility must be checked explicitly</div>
</div>
</div>
<div class="sc-card sc-in mt-2" style="--d:.28s; padding: 0.55rem 1rem; border-color: rgba(244,193,74,0.35)">
<div style="font-size: 0.95rem; color: #fde68a">JSON compatibility depends on application code — validate with JSON Schema / OpenAPI when needed.</div>
</div>

<!--
<div dir="rtl">

تغییرها به یک اندازه امن نیستند. افزودن فیلد اختیاری یا دارای ⁨Default⁩ معمولاً کم‌ریسک‌تر است: در ⁨Protobuf⁩ فیلد ناشناخته اغلب نادیده گرفته می‌شود و در ⁨Avro⁩ ⁨Default⁩ کمک می‌کند. تغییر نام با حفظ شماره‌ی فیلد یا ⁨Alias⁩ قابل‌مدیریت است. حذف فیلد و تغییر نوع ریسک بالاتری دارند و باید با بررسی سازگاری انجام شوند.

در ⁨JSON⁩ سازگاری عمدتاً به کد برنامه وابسته است؛ با ⁨JSON Schema⁩ یا ⁨OpenAPI⁩ می‌توانید قرارداد را صریح کنید. درباره‌ی ⁨Avro⁩ فقط مدل تطبیق بر اساس نام و دو ⁨Schema⁩ را آموزش می‌دهیم و ادعای قطعی «جابه‌جایی فیلد همیشه می‌شکند» را تکرار نمی‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Practice
---

<div class="sc-kicker">Practice</div>

# Make the Decision Measurable

<div class="sc-lead">Document, plan upgrades, then measure real payloads.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="90" width="150" height="80" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.6" />
<text x="105" y="125" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">1 · Start</text>
<text x="105" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">simple</text>
</g>
<g class="sc-in" style="--d:.14s">
<path d="M190 130 H230" stroke="#5eead4" stroke-width="2" />
<rect x="240" y="90" width="160" height="80" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="320" y="120" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">2 · Document</text>
<text x="320" y="145" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">&amp; validate schemas</text>
</g>
<g class="sc-in" style="--d:.2s">
<path d="M410 130 H450" stroke="#a5b4fc" stroke-width="2" />
<rect x="460" y="90" width="150" height="80" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="535" y="120" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">3 · Plan</text>
<text x="535" y="145" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">upgrade order</text>
</g>
<g class="sc-in" style="--d:.26s">
<path d="M620 130 H660" stroke="#f4c14a" stroke-width="2" />
<rect x="670" y="90" width="220" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="780" y="120" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">4 · Benchmark</text>
<text x="780" y="145" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">real payloads</text>
</g>
<g class="sc-in" style="--d:.4s">
<rect x="120" y="200" width="680" height="50" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="460" y="231" text-anchor="middle" fill="#d5e0ee" style="font-size: 14px" font-weight="600">Include compression · transport · batching · connection reuse</text>
</g>
</svg>

<!--
<div dir="rtl">

تصمیم را قابل اندازه‌گیری کنید. ساده شروع کنید؛ قرارداد را با ⁨JSON Schema⁩، ⁨OpenAPI⁩، یا رجیستری ⁨Schema⁩ مستند و اعتبارسنجی کنید؛ ترتیب ارتقای تولیدکننده و مصرف‌کننده را از قبل برنامه بریزید—به‌خصوص اگر داده‌ی قدیمی باید بماند؛ و روی ⁨Payload⁩ واقعی بنچمارک بگیرید، نه روی نمونه‌ی ساختگی.

اندازه‌گیری را در سطح سیستم ببینید: فشرده‌سازی، لایه‌ی انتقال، ⁨Batching⁩، و استفاده‌ی مجدد از اتصال ممکن است اثر فرمت را بزرگ یا کوچک کنند. عدد جدول فصل را کپی نکنید؛ همان مسیر را روی ترافیک خودتان اندازه بگیرید و بعد انتخاب را قفل کنید.

</div>
-->

---
layout: default
class: sc
section: Synthesis
---

<div class="sc-kicker">Takeaways</div>

# The Format Is a Trade-off

<div class="sc-lead">Readability, contracts, and evolution — choose for the next consumer.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="30" width="250" height="90" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="165" y="70" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">Producer</text>
<text x="165" y="95" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Encode</text>
</g>
<g class="sc-in" style="--d:.14s">
<path d="M300 75 H370" stroke="#5eead4" stroke-width="2.2" />
<rect x="380" y="30" width="160" height="90" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.6" />
<text x="460" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Message</text>
<text x="460" y="95" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">format choice</text>
</g>
<g class="sc-in" style="--d:.2s">
<path d="M550 75 H620" stroke="#a5b4fc" stroke-width="2.2" />
<rect x="630" y="30" width="250" height="90" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="755" y="70" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Consumer</text>
<text x="755" y="95" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Decode</text>
</g>
<g class="sc-in" style="--d:.3s">
<rect x="40" y="150" width="270" height="70" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.4" />
<text x="175" y="192" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="700">Readability ↔ efficiency</text>
</g>
<g class="sc-in" style="--d:.36s">
<rect x="325" y="150" width="270" height="70" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.4" />
<text x="460" y="192" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="700">Flexibility ↔ explicit contracts</text>
</g>
<g class="sc-in" style="--d:.42s">
<rect x="610" y="150" width="270" height="70" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.4" />
<text x="745" y="192" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="700">Evolution over time</text>
</g>
</svg>

<div class="sc-card sc-in mt-1" style="--d:.5s; padding: 0.65rem 1rem; border-color: rgba(244,193,74,0.45)">
<div style="text-align: center; font-size: 1.15rem; color: #fde68a; font-weight: 700">What must your next consumer still be able to read?</div>
</div>

<!--
<div dir="rtl">

جمع‌بندی این است که فرمت یک معامله است، نه برنده‌ی مطلق. بین خوانایی و کارایی، بین انعطاف و قرارداد صریح، و بین راحتی امروز و تکامل فردا تعادل می‌گذارید. ⁨JSON⁩ و ⁨XML⁩ برای انسان و قراردادهای متنی؛ ⁨Protobuf⁩ و ⁨Avro⁩ برای فشردگی و تکامل با ⁨Schema⁩؛ ⁨MessagePack⁩ برای فشرده‌سازی شبیه ⁨JSON⁩ بدون ⁨Schema⁩ اجباری؛ ⁨Thrift⁩ وقتی چارچوب ⁨RPC⁩ و نصب موجودش ارزش حفظ دارد.

سؤال پایانی را با خودتان ببرید: مصرف‌کننده‌ی بعدی—که ممکن است نسخه‌ی قدیمی کد، یک سرویس دیگر، یا داده‌ی ذخیره‌شده‌ی سال بعد باشد—هنوز باید چه چیزی را بتواند بخواند؟ همان پاسخ، فرمت درست را روشن‌تر از هر جدول عمومی مشخص می‌کند.

</div>
-->
