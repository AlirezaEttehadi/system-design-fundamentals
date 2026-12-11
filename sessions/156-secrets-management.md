---
theme: default
title: Secrets Management
info: |
  Secrets Management: Storing, Delivering, Rotating, and Auditing Credentials —
  System Design Fundamentals, Session 156. A Persian-narrated educational video
  covering what counts as a secret, common leak paths, secrets managers,
  machine identity and the secret-zero problem, delivery patterns, dynamic
  secrets, zero-downtime rotation, least privilege, leak response, and
  Kubernetes and cloud store caveats. All slide text is English; speaker notes
  are Persian.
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
  ogTitle: Secrets Management — Store, Deliver, Rotate, Audit
  ogDescription: Leak paths, secrets managers, machine identity, dynamic secrets, and rotation
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Fundamentals · Session 156</div>
<div class="sc-chip teal sc-in" style="--d:.06s; margin-bottom:0.85rem">Credential Security</div>
<h1 style="font-size: 1.55rem; line-height: 1.12">Secrets Management<br><span style="color:#f4c14a">Store · Deliver · Rotate · Audit</span></h1>
<div class="mt-4 text-base muted leading-snug" style="max-width:26rem">
Exposed credentials turn a single leak into full system access
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 460 300" class="sc-svg">
  <g class="sc-in" style="--d:.1s">
    <rect x="20" y="20" width="200" height="70" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2"/>
    <text x="120" y="50" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Hardcoded secrets</text>
    <text x="120" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Git · CI · scanners</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <rect x="240" y="20" width="200" height="70" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2"/>
    <text x="340" y="50" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Shared long-lived</text>
    <text x="340" y="72" text-anchor="middle" fill="#93a6bd" style="font-size:11px">No attribution · hard rotate</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="230" :y1="100" :x2="230" :y2="135" color="#f4c14a" :width="2" flow/>
    <rect x="70" y="145" width="320" height="120" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2"/>
    <text x="230" y="185" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Secrets manager + identity</text>
    <text x="230" y="212" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Policy · audit · versions · rotation</text>
    <text x="230" y="238" text-anchor="middle" fill="#fde68a" style="font-size:12px">Short-lived · least privilege</text>
  </g>
</svg>
</div>
</div>

<!--
<div dir="rtl" lang="fa">

سلام. خوش اومدید به جلسه‌ی صد و پنجاه و ششم ⁨System Design Fundamentals⁩. امروز ⁨Secrets Management⁩. چطور اعتبارنامه‌ها رو ذخیره کنیم، به ⁨workload⁩ برسونیم، بچرخونیم، و ممیزی کنیم.

روی اسلاید دو تا خطر کلاسیک رو می‌بینید. سکرت هاردکدشده که به ⁨Git⁩ و ⁨CI⁩ و اسکنرها می‌رسه. و اعتبارنامه‌ی مشترک و طولانی‌عمر که نه ⁨attribution⁩ می‌ده، نه چرخش آسونی داره. جواب، ⁨secrets manager⁩ به‌همراه هویت ماشینه. با سیاست دسترسی، لاگ ممیزی، نسخه‌ها، چرخش، و اصل حداقل دسترسی. تو دوازده تا پانزده دقیقه‌ی بعد مسیرهای نشت، مسئله‌ی ⁨secret-zero⁩، الگوهای تحویل، سکرت پویا، چرخش بدون قطعی، و پاسخ به لو رفتن سکرت رو مرور می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Define
---

<div class="sc-kicker">Definition</div>

# What Counts as a Secret?

<div class="sc-lead">A value that grants access to a system or data — not ordinary configuration.</div>

<div class="sc-grid-2 mt-2" style="gap:0.75rem">
  <div class="sc-card bad sc-in" style="--d:.06s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#fecaca">Secret</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Password · API key · private key · token · encryption key</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem; color:#fecaca">Possession = access</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:1rem">
    <div class="sc-card-title" style="font-size:1.05rem; color:#bae6fd">Ordinary config</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem">Hostnames · ports · feature flags · log levels</div>
    <div class="sc-card-sub mt-2" style="font-size:0.85rem; color:#a7f3d0">Safe to commit when no credentials</div>
  </div>
</div>

<div class="sc-chip gold mt-3 sc-in" style="--d:.24s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.82rem">
  If leaking it lets someone act as you or read protected data — treat it as a secret
</div>

<!--
<div dir="rtl" lang="fa">

سکرت هر مقداریه که دسترسی به یه سیستم یا داده می‌ده. پسورد، ⁨API key⁩، کلید خصوصی، ⁨token⁩، کلید رمزنگاری. با داشتنش، مهاجم مثل خودتون عمل می‌کنه، یا داده‌ی محافظت‌شده رو می‌خونه.

در مقابل، تنظیمات معمولی مثل نام میزبان، پورت، ⁨feature flag⁩، یا سطح لاگ، اگه اعتبارنامه نباشن، معمولاً امنه که تو مخزن باشن. قانون ساده: اگه لو رفتنش یعنی دسترسی، اون رو سکرت بدون. حالا انواع سکرت و شدت آسیب رو کنار هم می‌ذاریم.

</div>
-->

---
layout: default
class: sc
section: Types
---

<div class="sc-kicker">Blast Radius</div>

# Secret Types and Exposure Impact

<div class="sc-lead">Different secrets unlock different surfaces — impact is not uniform.</div>

<table class="sc-table mt-2" style="font-size:0.72rem">
  <thead>
    <tr>
      <th style="width:32%">Type</th>
      <th style="width:68%">If exposed</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.04s">
      <td style="color:#fecaca">Database credentials</td>
      <td>Read / write / delete application data</td>
    </tr>
    <tr class="sc-in" style="--d:.08s">
      <td style="color:#fde68a">API keys</td>
      <td>Call third-party APIs as your service</td>
    </tr>
    <tr class="sc-in" style="--d:.12s">
      <td style="color:#bae6fd">Cloud credentials</td>
      <td>Create / destroy infrastructure · exfiltrate storage</td>
    </tr>
    <tr class="sc-in" style="--d:.16s">
      <td style="color:#c7d2fe">Private keys · signing secrets</td>
      <td>Impersonate services · forge tokens · break TLS trust</td>
    </tr>
    <tr class="sc-in" style="--d:.2s">
      <td style="color:#99f6e4">Tokens · encryption keys</td>
      <td>Session takeover · decrypt protected payloads</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

همه‌ی سکرت‌ها یکسان نیستن. اعتبارنامه‌ی دیتابیس یعنی خواندن و نوشتن و حذف داده‌ی اپلیکیشن. ⁨API key⁩ یعنی فراخوانی سرویس‌های ثالث به‌نام شما. اعتبار ابری می‌تونه زیرساخت بسازه یا نابود کنه و ذخیره‌سازی رو خالی کنه.

کلید خصوصی و سکرت امضا اجازه می‌ده سرویس رو جعل کنید، ⁨token⁩ بسازید، یا اعتماد ⁨TLS⁩ رو بشکنید. ⁨token⁩ و کلید رمزنگاری هم می‌تونن نشست رو بدزدن یا داده‌ی رمزشده رو باز کنن. شدت آسیب به نوع سکرت بستگی داره. پس اولویت حفاظت هم باید متناسب باشه. چهار تا سؤال برای هر سکرت میاد.

</div>
-->

---
layout: default
class: sc
section: Questions
---

<div class="sc-kicker">Operating Model</div>

# Four Questions for Every Secret

<div class="sc-lead">If you cannot answer these, you do not control the credential.</div>

<div class="sc-grid-2 mt-2" style="gap:0.65rem">
  <div class="sc-card sc-in" style="--d:.05s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:1rem; color:#bae6fd">1 · Where is it stored?</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Repo · env file · image · vault · ticket thread?</div>
  </div>
  <div class="sc-card sc-in" style="--d:.1s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fde68a">2 · Who can read it?</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Humans · services · CI · anyone with the path?</div>
  </div>
  <div class="sc-card sc-in" style="--d:.15s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:1rem; color:#99f6e4">3 · How is it rotated?</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Manual tribal knowledge · or deliberate process?</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:1rem; color:#a7f3d0">4 · Who accessed it, when?</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Audit trail — or silent mystery forever?</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

برای هر سکرت چهار سؤال اجباریه. کجا ذخیره شده؟ چه کسی می‌تونه بخونتش؟ چطور می‌چرخه؟ چه کسی و چه زمانی بهش دسترسی داشته؟

اگه جواب روشن ندارید، در واقع کنترل اعتبارنامه رو ندارید. فقط امید دارید لو نره. این چهار سؤال معیار طراحی ⁨secrets manager⁩ و سیاست‌های بعدی‌ان. حالا مسیرهای نشت رو یکی‌یکی می‌بینیم. اول هاردکد تو مخزن.

</div>
-->

---
layout: default
class: sc
section: Leak-Git
---

<div class="sc-kicker">Leak Path 1</div>

# Hardcoded Credentials in Source Control

<div class="sc-lead">A commit exposes the secret to repo users, CI, and automated scanners.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="30" y="70" width="160" height="90" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="110" y="110" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">Developer</text>
    <text x="110" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:11px">commits secret</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="200" :y1="115" :x2="260" :y2="115" color="#f4c14a" :width="2.2" flow/>
    <rect x="270" y="70" width="160" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="350" y="110" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Git history</text>
    <text x="350" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:11px">permanent copy</text>
  </g>
  <g class="sc-in" style="--d:.18s">
    <ScArrow :x1="440" :y1="90" :x2="510" :y2="55" color="#fb7185" :width="2"/>
    <ScArrow :x1="440" :y1="115" :x2="510" :y2="115" color="#fb7185" :width="2"/>
    <ScArrow :x1="440" :y1="140" :x2="510" :y2="175" color="#fb7185" :width="2"/>
  </g>
  <g class="sc-in" style="--d:.24s">
    <rect x="520" y="20" width="170" height="55" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
    <text x="605" y="52" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Repo collaborators</text>
    <rect x="520" y="90" width="170" height="55" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
    <text x="605" y="122" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">CI systems</text>
    <rect x="520" y="160" width="170" height="55" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
    <text x="605" y="192" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Auto scanners</text>
  </g>
  <g class="sc-in" style="--d:.32s">
    <rect x="720" y="70" width="170" height="90" rx="14" fill="rgba(251,113,133,0.15)" stroke="#fb7185" stroke-width="2"/>
    <text x="805" y="110" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">Delete ≠ gone</text>
    <text x="805" y="135" text-anchor="middle" fill="#93a6bd" style="font-size:11px">history still has it</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اولین مسیر نشت: هاردکد کردن سکرت تو کد و ⁨commit⁩ کردنش. از همون لحظه، همکاران مخزن، سیستم‌های ⁨CI⁩، و اسکنرهای خودکار همگی می‌تونن ببیننش. تاریخچه‌ی ⁨Git⁩ یه کپی دائمی می‌سازه.

حذف فایل تو ⁨commit⁩ بعدی کافی نیست. سکرت تو تاریخچه می‌مونه و ممکنه قبلاً کلون یا کش شده باشه. فرض کنید از لحظه‌ی ⁨push⁩ لو رفته. مسیر بعد: متغیرهای محیطی و فایل ⁨.env⁩.

</div>
-->

---
layout: default
class: sc
section: Leak-Env
---

<div class="sc-kicker">Leak Path 2</div>

# Environment Variables and `.env` Files

<div class="sc-lead">A delivery mechanism — not a complete secrets-management system.</div>

<div class="sc-grid-2 mt-1" style="gap:0.6rem">
  <div class="sc-card bad sc-in" style="--d:.05s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.92rem; color:#fecaca">Accidental commit</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">`.env` slips into Git despite `.gitignore` intent</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.1s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.92rem; color:#fecaca">Debug output</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Printing `process.env` dumps credentials</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.15s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.92rem; color:#fecaca">Crash reports</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Environment captured in dumps and error trackers</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.2s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.92rem; color:#fecaca">Child processes</div>
    <div class="sc-card-sub mt-1" style="font-size:0.78rem">Inherited env spreads secrets beyond the parent</div>
  </div>
</div>

<div class="sc-chip gold mt-3 sc-in" style="--d:.28s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.8rem">
  Env vars deliver secrets at runtime — they do not store, rotate, or audit them
</div>

<!--
<div dir="rtl" lang="fa">

متغیر محیطی و فایل ⁨.env⁩ مکانیزم تحویل‌ان، نه سیستم کامل مدیریت سکرت. فایل ⁨.env⁩ ممکنه تصادفی ⁨commit⁩ بشه. چاپ ⁨process.env⁩ تو دیباگ اعتبارنامه رو می‌ریزه. گزارش کرش و ابزار خطا محیط رو ضبط می‌کنن. و فرایندهای فرزند همون محیط رو به ارث می‌برن.

پس می‌تونید موقع اجرا سکرت رو تزریق کنید، ولی ذخیره‌ی امن، چرخش، و ممیزی رو با متغیر محیطی به‌تنهایی ندارید. مسیر بعد خطرناک‌تره. پختن سکرت داخل آرتیفکت بیلد و ایمیج کانتینر.

</div>
-->

---
layout: default
class: sc
section: Leak-Image
---

<div class="sc-kicker">Leak Path 3</div>

# Build Artifacts and Container Images

<div class="sc-lead">Secrets baked into image layers survive — even if a later step deletes the file.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="40" width="200" height="170" rx="16" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="2"/>
    <text x="140" y="80" text-anchor="middle" fill="#bae6fd" style="font-size:14px" font-weight="800">Build step A</text>
    <text x="140" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">COPY secrets.txt</text>
    <text x="140" y="150" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Layer stores secret</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="260" :y1="125" :x2="330" :y2="125" color="#f4c14a" :width="2.2" flow/>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="340" y="40" width="200" height="170" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="2"/>
    <text x="440" y="80" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Build step B</text>
    <text x="440" y="120" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">RUN rm secrets.txt</text>
    <text x="440" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:12px">File gone in FS view</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="560" :y1="125" :x2="630" :y2="125" color="#fb7185" :width="2.2" flow/>
  </g>
  <g class="sc-in" style="--d:.34s">
    <rect x="640" y="40" width="240" height="170" rx="16" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2"/>
    <text x="760" y="90" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Image history</text>
    <text x="760" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Earlier layer intact</text>
    <text x="760" y="155" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Secret still extractable</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اگه سکرت رو تو لایه‌ی ایمیج کانتینر کپی کنید، حتی ⁨RUN rm⁩ بعدی اون رو از تاریخچه‌ی لایه‌ها پاک نمی‌کنه. کسی که ایمیج رو داره می‌تونه لایه‌ی قبلی رو استخراج کنه و فایل رو ببینه.

آرتیفکت بیلد مثل دیسک دائمی برای سکرت عمل می‌کنه. سکرت رو موقع اجرا تزریق کنید، نه موقع بیلد. مسیر بعد: لاگ‌های ⁨CI⁩ و اپلیکیشن.

</div>
-->

---
layout: default
class: sc
section: Leak-Logs
---

<div class="sc-kicker">Leak Path 4</div>

# CI and Application Logs

<div class="sc-lead">Command output and request dumps can preserve credentials forever.</div>

<div class="sc-grid-3 mt-2" style="gap:0.6rem">
  <div class="sc-card bad sc-in" style="--d:.06s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:0.92rem; color:#fecaca">CLI / script output</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Verbose flags print tokens into CI logs</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.12s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:0.92rem; color:#fecaca">Authorization headers</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Request logging captures Bearer / Basic secrets</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.18s; padding:0.85rem">
    <div class="sc-card-title" style="font-size:0.92rem; color:#fecaca">Logged request bodies</div>
    <div class="sc-card-sub mt-2" style="font-size:0.78rem">Passwords and keys ride along in payloads</div>
  </div>
</div>

<div class="sc-chip gold mt-3 sc-in" style="--d:.28s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.8rem">
  Logs are long-lived, widely readable, and often backed up — treat them as a secret sink
</div>

<!--
<div dir="rtl" lang="fa">

لاگ ⁨CI⁩ و اپلیکیشن یه سینک سکرته. خروجی پرحرف دستورات، هدر ⁨Authorization⁩، و بدنه‌ی درخواست می‌تونن ⁨token⁩ و پسورد رو برای همیشه نگه دارن. لاگ‌ها عمر طولانی دارن، آدم‌های زیادی می‌خوننشون، و اغلب بکاپ می‌شن.

قبل از لاگ کردن درخواست‌ها، فیلدهای حساس رو ⁨redact⁩ کنید و تو ⁨CI⁩ از حالت ⁨verbose⁩ بی‌قید دوری کنید. مسیر پنجم: اعتبارنامه‌ی مشترک و طولانی‌عمر بین چند سرویس.

</div>
-->

---
layout: default
class: sc
section: Leak-Shared
---

<div class="sc-kicker">Leak Path 5</div>

# Shared, Long-Lived Credentials

<div class="sc-lead">One database password used by many services — poor attribution, broad blast radius.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="30" width="150" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc"/>
    <text x="115" y="62" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Orders</text>
    <rect x="40" y="100" width="150" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc"/>
    <text x="115" y="132" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Payments</text>
    <rect x="40" y="170" width="150" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc"/>
    <text x="115" y="202" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Analytics</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="200" :y1="57" :x2="380" :y2="120" color="#fb7185" :width="2"/>
    <ScArrow :x1="200" :y1="127" :x2="380" :y2="127" color="#fb7185" :width="2"/>
    <ScArrow :x1="200" :y1="197" :x2="380" :y2="135" color="#fb7185" :width="2"/>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="390" y="70" width="220" height="110" rx="16" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2"/>
    <text x="500" y="115" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Shared DB password</text>
    <text x="500" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Long-lived · one identity</text>
  </g>
  <g class="sc-in" style="--d:.28s">
    <ScArrow :x1="620" :y1="125" :x2="700" :y2="125" color="#f4c14a" :width="2.2"/>
    <rect x="710" y="55" width="180" height="140" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a"/>
    <text x="800" y="95" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">Problems</text>
    <text x="800" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size:11px">No attribution</text>
    <text x="800" y="150" text-anchor="middle" fill="#eaf0f8" style="font-size:11px">Broad impact</text>
    <text x="800" y="175" text-anchor="middle" fill="#eaf0f8" style="font-size:11px">Hard to rotate</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

فرض کنید ⁨Orders⁩ و ⁨Payments⁩ و ⁨Analytics⁩ همگی یه پسورد دیتابیس مشترک و طولانی‌عمر دارن. اگه سوءاستفاده بشه، نمی‌دونید کدوم سرویس مقصر بوده. ⁨attribution⁩ ضعیفه. شعاع انفجار همه‌ی سرویس‌ها رو می‌گیره، و چرخش یعنی هم‌زمان همه‌ی مصرف‌کننده‌ها رو به‌روز کنید. سخت و پرریسک.

این همون الگوییه که ⁨secrets manager⁩، هویت جدا، و بعداً سکرت پویا برایش ساخته شدن. حالا ببینیم یه ⁨secrets manager⁩ چی می‌ده.

</div>
-->

---
layout: default
class: sc
section: Manager
---

<div class="sc-kicker">Central Store</div>

# What a Secrets Manager Provides

<div class="sc-lead">Encrypted storage, policies, audit logs, versions, and rotation in one control plane.</div>

<div class="sc-chips mt-1" style="gap:0.45rem">
  <div class="sc-chip teal sc-in" style="--d:.04s; font-size:0.78rem">HashiCorp Vault</div>
  <div class="sc-chip teal sc-in" style="--d:.08s; font-size:0.78rem">AWS Secrets Manager</div>
  <div class="sc-chip teal sc-in" style="--d:.12s; font-size:0.78rem">Google Secret Manager</div>
  <div class="sc-chip teal sc-in" style="--d:.16s; font-size:0.78rem">Azure Key Vault</div>
</div>

<div class="sc-grid-3 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.1s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#a7f3d0">Encrypted storage</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Secrets at rest under managed crypto</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#bae6fd">Access policies</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Who may read which secret path</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#fde68a">Audit logs</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Every access recorded</div>
  </div>
  <div class="sc-card sc-in" style="--d:.22s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#c7d2fe">Versions</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Track and roll secret values</div>
  </div>
  <div class="sc-card sc-in" style="--d:.26s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#99f6e4">Rotation</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Replace credentials on a schedule</div>
  </div>
  <div class="sc-card sc-in" style="--d:.3s; padding:0.75rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#fecaca">Not just a password box</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Control plane for credential lifecycle</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

نمونه‌های شناخته‌شده: ⁨HashiCorp Vault⁩، ⁨AWS Secrets Manager⁩، ⁨Google Secret Manager⁩، و ⁨Azure Key Vault⁩. اینا فقط جعبه‌ی پسورد نیستن. صفحه‌ی کنترل چرخه‌ی عمر اعتبارنامه‌ان.

ذخیره‌ی رمزشده، سیاست دسترسی، لاگ ممیزی برای هر خواندن، نسخه‌بندی مقادیر، و چرخش برنامه‌ریزی‌شده رو یک‌جا می‌دن. اسلاید بعد جریان دسترسی یه ⁨workload⁩ رو قدم‌به‌قدم می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: Flow
---

<div class="sc-kicker">Access Flow</div>

# Secrets-Manager Access Flow

<div class="sc-lead">Authenticate → policy check → fetch if allowed → record the access.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="20" y="90" width="150" height="80" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc"/>
    <text x="95" y="125" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Workload</text>
    <text x="95" y="148" text-anchor="middle" fill="#93a6bd" style="font-size:11px">requests secret</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="180" :y1="130" :x2="230" :y2="130" color="#f4c14a" :width="2.2" flow/>
    <rect x="240" y="90" width="150" height="80" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="315" y="125" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">1 · Authenticate</text>
    <text x="315" y="148" text-anchor="middle" fill="#93a6bd" style="font-size:11px">prove identity</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="400" :y1="130" :x2="450" :y2="130" color="#f4c14a" :width="2.2" flow/>
    <rect x="460" y="90" width="150" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="535" y="125" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">2 · Policy check</text>
    <text x="535" y="148" text-anchor="middle" fill="#93a6bd" style="font-size:11px">allowed path?</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="620" :y1="110" :x2="680" :y2="70" color="#34d399" :width="2"/>
    <ScArrow :x1="620" :y1="150" :x2="680" :y2="190" color="#fb7185" :width="2"/>
    <rect x="690" y="25" width="200" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2"/>
    <text x="790" y="55" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="800">3a · Return secret</text>
    <text x="790" y="75" text-anchor="middle" fill="#93a6bd" style="font-size:11px">+ audit log entry</text>
    <rect x="690" y="160" width="200" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2"/>
    <text x="790" y="190" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">3b · Deny</text>
    <text x="790" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:11px">still audited</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

جریان استاندارد اینه. ⁨workload⁩ هویتش رو اثبات می‌کنه. سیاست مسیر سکرت چک می‌شه. اگه مجوز باشه، سکرت برمی‌گرده و دسترسی تو ممیزی ثبت می‌شه. اگه مجوز نباشه، درخواست رد می‌شه. و معمولاً همون رد هم تو لاگ می‌مونه.

این مدل «هر کسی که فایل رو داره، سکرت رو داره» رو عوض می‌کنه با «فقط هویت مجاز، تو زمان مجاز». ولی یه پارادوکس باقی می‌مونه. برای گرفتن سکرت، خودِ هویت اولیه از کجا میاد؟

</div>
-->

---
layout: default
class: sc
section: SecretZero
---

<div class="sc-kicker">Bootstrap Paradox</div>

# The Secret-Zero Problem

<div class="sc-lead">A workload needs an identity to fetch secrets — a hardcoded bootstrap recreates the risk.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="60" y="50" width="240" height="150" rx="16" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2"/>
    <text x="180" y="100" text-anchor="middle" fill="#fecaca" style="font-size:15px" font-weight="800">Static bootstrap</text>
    <text x="180" y="135" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Hardcoded vault token</text>
    <text x="180" y="165" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="700">Secret zero = old leak again</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <text x="460" y="125" text-anchor="middle" fill="#f4c14a" style="font-size:28px" font-weight="800">→</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="560" y="50" width="300" height="150" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2"/>
    <text x="710" y="100" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Need identity first</text>
    <text x="710" y="135" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Authenticate to the manager</text>
    <text x="710" y="165" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Without a static password file</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

مسئله‌ی ⁨secret-zero⁩ اینه. برای خوندن سکرت از مدیر، باید احراز هویت کنید. اگه اون هویت اولیه رو به‌صورت ⁨token⁩ هاردکد تو ایمیج یا فایل بذارید، دوباره همون ریسک لو رفتن سکرت رو ساختید. فقط یه لایه عقب‌تر.

پس راه‌حل، هویت ماشین یا پلتفرمه. چیزی که موقع اجرا توسط محیط اثبات می‌شه، نه پسورد استاتیک ⁨bootstrap⁩. اسلاید بعد همین رو نشون می‌ده.

</div>
-->

---
layout: default
class: sc
section: Identity
---

<div class="sc-kicker">Machine Identity</div>

# Machine Identity as the Solution

<div class="sc-lead">Runtime or platform identity replaces a static bootstrap password.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="60" width="200" height="130" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc"/>
    <text x="140" y="110" text-anchor="middle" fill="#c7d2fe" style="font-size:14px" font-weight="800">Workload</text>
    <text x="140" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">runs on platform</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="255" :y1="125" :x2="330" :y2="125" color="#f4c14a" :width="2.2" flow/>
    <rect x="340" y="60" width="220" height="130" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="450" y="105" text-anchor="middle" fill="#fde68a" style="font-size:14px" font-weight="800">Platform identity</text>
    <text x="450" y="135" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">IAM role · SA token</text>
    <text x="450" y="160" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">OIDC · mTLS / SPIFFE</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="575" :y1="125" :x2="650" :y2="125" color="#34d399" :width="2.2" flow/>
    <rect x="660" y="60" width="220" height="130" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
    <text x="770" y="110" text-anchor="middle" fill="#a7f3d0" style="font-size:14px" font-weight="800">Secrets manager</text>
    <text x="770" y="140" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Trusts the identity</text>
    <text x="770" y="165" text-anchor="middle" fill="#a7f3d0" style="font-size:12px" font-weight="700">Issues real secrets</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

پلتفرم برای ⁨workload⁩ هویت صادر می‌کنه. ⁨IAM role⁩، ⁨service account token⁩، ⁨OIDC⁩، یا هویت ⁨mTLS / SPIFFE⁩. ⁨secrets manager⁩ به همون هویت اعتماد می‌کنه و سکرت واقعی رو می‌ده. دیگه پسورد استاتیک ⁨bootstrap⁩ تو ایمیج یا دیسک نیست.

اینجاست که «سکرت صفر» عملاً حذف می‌شه. اثبات هویت، به‌جای نگهداری یه سکرت اولیه. حالا الگوهای هویت رو بر اساس محیط مقایسه می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: IdPatterns
---

<div class="sc-kicker">By Environment</div>

# Identity Patterns by Environment

<div class="sc-lead">Same idea everywhere: platform vouches for the workload — no static vault password.</div>

<table class="sc-table mt-2" style="font-size:0.68rem">
  <thead>
    <tr>
      <th style="width:38%">Environment</th>
      <th style="width:62%">Identity pattern</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.04s">
      <td style="color:#fde68a">AWS</td>
      <td>IAM roles</td>
    </tr>
    <tr class="sc-in" style="--d:.08s">
      <td style="color:#bae6fd">Google Cloud</td>
      <td>Workload Identity Federation</td>
    </tr>
    <tr class="sc-in" style="--d:.12s">
      <td style="color:#99f6e4">Azure</td>
      <td>Managed Identity</td>
    </tr>
    <tr class="sc-in" style="--d:.16s">
      <td style="color:#c7d2fe">Kubernetes</td>
      <td>Bound service-account tokens</td>
    </tr>
    <tr class="sc-in" style="--d:.2s">
      <td style="color:#a7f3d0">Service mesh</td>
      <td>mTLS or SPIFFE / SPIRE-style identity</td>
    </tr>
    <tr class="sc-in" style="--d:.24s">
      <td style="color:#fecaca">CI / CD</td>
      <td>OIDC federation</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

تو ⁨AWS⁩ از ⁨IAM roles⁩ استفاده می‌شه. تو ⁨Google Cloud⁩ از ⁨Workload Identity Federation⁩. تو ⁨Azure⁩ از ⁨Managed Identity⁩. تو ⁨Kubernetes⁩، ⁨bound service-account token⁩. تو ⁨service mesh⁩ هویت ⁨mTLS⁩ یا الگوی ⁨SPIFFE/SPIRE⁩. و تو ⁨CI/CD⁩ فدراسیون ⁨OIDC⁩.

ایده تو همه یکیه. پلتفرم برای ⁨workload⁩ ضمانت می‌کنه، نه یه پسورد ثابت داخل مخزن. بعد از هویت، سؤال بعدی اینه. سکرت چطور به اپ می‌رسه؟ سه تا الگوی تحویل داریم.

</div>
-->

---
layout: default
class: sc
section: Direct
---

<div class="sc-kicker">Delivery 1</div>

# Delivery Pattern: Direct Fetch

<div class="sc-lead">App uses a client library — best fit when credentials are dynamic.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="60" y="50" width="280" height="150" rx="16" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="2"/>
    <text x="200" y="100" text-anchor="middle" fill="#c7d2fe" style="font-size:15px" font-weight="800">Application</text>
    <text x="200" y="130" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Client library</text>
    <text x="200" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:12px">errors · cache · renew · retry</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="360" :y1="125" :x2="480" :y2="125" color="#f4c14a" :width="2.2" flow/>
    <text x="420" y="105" text-anchor="middle" fill="#fde68a" style="font-size:12px">fetch / renew</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <rect x="500" y="50" width="360" height="150" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2"/>
    <text x="680" y="105" text-anchor="middle" fill="#a7f3d0" style="font-size:15px" font-weight="800">Secrets manager</text>
    <text x="680" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Returns secret or lease</text>
    <text x="680" y="170" text-anchor="middle" fill="#93a6bd" style="font-size:12px">App stays aware of lifecycle</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تو الگوی ⁨direct fetch⁩، اپ با ⁨client library⁩ مستقیم از مدیر سکرت می‌خونه. برای اعتبارنامه‌ی پویا مناسبه، چون اپ از چرخه‌ی عمر خبر داره.

ولی مسئولیت خطا، کش، تمدید ⁨lease⁩، و ⁨retry⁩ با خود اپه. پیچیدگی میاد تو کد برنامه. اگه نمی‌خواید اپ از مدیر سکرت خبر داشته باشه، برید سراغ ⁨sidecar⁩ یا ⁨agent⁩.

</div>
-->

---
layout: default
class: sc
section: Sidecar
---

<div class="sc-kicker">Delivery 2</div>

# Delivery Pattern: Sidecar or Agent

<div class="sc-lead">Agent fetches and refreshes — app reads a local file or local endpoint.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="30" width="520" height="190" rx="18" fill="rgba(21,35,56,0.6)" stroke="#2a3f5c" stroke-width="2"/>
    <text x="60" y="55" text-anchor="start" fill="#93a6bd" style="font-size:12px" font-weight="700">Pod / host</text>
    <rect x="70" y="75" width="200" height="120" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc"/>
    <text x="170" y="125" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Application</text>
    <text x="170" y="150" text-anchor="middle" fill="#93a6bd" style="font-size:11px">reads local path</text>
    <rect x="300" y="75" width="230" height="120" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="415" y="120" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Sidecar / agent</text>
    <text x="415" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:11px">fetch · refresh · write</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="570" :y1="135" :x2="660" :y2="135" color="#34d399" :width="2.2" flow/>
    <rect x="670" y="75" width="210" height="120" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
    <text x="775" y="125" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Secrets manager</text>
    <text x="775" y="155" text-anchor="middle" fill="#93a6bd" style="font-size:11px">remote source</text>
  </g>
</svg>

<div class="sc-chip gold mt-1 sc-in" style="--d:.26s; white-space:normal; max-width:100%; height:auto; line-height:1.3; font-size:0.78rem">
  Local file updates need a reload strategy — the agent refreshes; the app must re-read
</div>

<!--
<div dir="rtl" lang="fa">

⁨sidecar⁩ یا ⁨agent⁩ با مدیر سکرت حرف می‌زنه، سکرت رو می‌گیره و تازه می‌کنه، و روی فایل محلی یا ⁨endpoint⁩ محلی می‌نویسه. اپ فقط مسیر محلی رو می‌خونه و از جزئیات مدیر بی‌خبر می‌مونه.

نکته‌ی مهم: وقتی فایل محلی عوض می‌شه، اپ باید استراتژی ⁨reload⁩ داشته باشه. ⁨agent⁩ تازه‌سازی می‌کنه، ولی برنامه باید دوباره بخونه. الگوی سوم: تزریق موقع استارت.

</div>
-->

---
layout: default
class: sc
section: Inject
---

<div class="sc-kicker">Delivery 3</div>

# Delivery Pattern: Startup Injection

<div class="sc-lead">Inject once at start — env vars, mounted files, init containers, operators, CSI.</div>

<div class="sc-grid-2 mt-2" style="gap:0.55rem">
  <div class="sc-card sc-in" style="--d:.05s; padding:0.7rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#bae6fd">Environment variables</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Injected into the process at launch</div>
  </div>
  <div class="sc-card sc-in" style="--d:.09s; padding:0.7rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#fde68a">Mounted files</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Secret material on a volume path</div>
  </div>
  <div class="sc-card sc-in" style="--d:.13s; padding:0.7rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#99f6e4">Init containers</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Fetch before the app container starts</div>
  </div>
  <div class="sc-card sc-in" style="--d:.17s; padding:0.7rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#c7d2fe">External Secrets Operator</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Sync remote secrets into cluster objects</div>
  </div>
  <div class="sc-card sc-in" style="--d:.21s; padding:0.7rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#a7f3d0">Secrets Store CSI driver</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Mount secrets as volumes from external stores</div>
  </div>
  <div class="sc-card sc-in" style="--d:.25s; padding:0.7rem">
    <div class="sc-card-title" style="font-size:0.9rem; color:#fecaca">Startup-centric</div>
    <div class="sc-card-sub mt-1" style="font-size:0.75rem">Great for static-ish secrets; weak for live renew</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

تزریق موقع استارت شامل متغیر محیطی، فایل ⁨mount⁩شده، ⁨init container⁩، ⁨External Secrets Operator⁩، و ⁨Secrets Store CSI driver⁩ هست. سکرت قبل یا هنگام شروع به ⁨workload⁩ می‌رسه.

برای سکرت‌های نسبتاً ثابت عالیه. برای تمدید زنده‌ی اعتبار پویا ضعیف‌تر از ⁨direct fetch⁩ یا ⁨agent⁩ هست. مگر اینکه مکانیزم ⁨reload⁩ یا ری‌استارت داشته باشید. حالا این سه الگو رو تو یه ماتریس مقایسه می‌کنیم.

</div>
-->

---
layout: default
class: sc
section: Compare
---

<div class="sc-kicker">Comparison</div>

# Compare Delivery Patterns

<div class="sc-lead">Awareness, update behavior, and best-fit use cases differ by pattern.</div>

<table class="sc-table mt-2" style="font-size:0.62rem">
  <thead>
    <tr>
      <th style="width:18%">Pattern</th>
      <th style="width:24%">App awareness</th>
      <th style="width:28%">Update behavior</th>
      <th style="width:30%">Best fit</th>
    </tr>
  </thead>
  <tbody>
    <tr class="sc-in" style="--d:.05s">
      <td style="color:#c7d2fe">Direct fetch</td>
      <td>High — SDK handles lifecycle</td>
      <td>Live renew / retry in-process</td>
      <td>Dynamic credentials</td>
    </tr>
    <tr class="sc-in" style="--d:.1s">
      <td style="color:#fde68a">Sidecar / agent</td>
      <td>Low — local file or endpoint</td>
      <td>Agent refreshes; app must reload</td>
      <td>Keep secrets logic out of app</td>
    </tr>
    <tr class="sc-in" style="--d:.15s">
      <td style="color:#bae6fd">Env injection</td>
      <td>None at fetch time</td>
      <td>Fixed until process restart</td>
      <td>Simple static secrets at launch</td>
    </tr>
    <tr class="sc-in" style="--d:.2s">
      <td style="color:#99f6e4">Mounted files</td>
      <td>Reads a path</td>
      <td>Can update without full rebuild; may need re-read</td>
      <td>File-based config consumers</td>
    </tr>
  </tbody>
</table>

<!--
<div dir="rtl" lang="fa">

⁨direct fetch⁩ آگاهی بالا و تمدید زنده داره. برای اعتبار پویا. ⁨sidecar/agent⁩ آگاهی اپ رو کم می‌کنه، ولی ⁨reload⁩ لازم داره. تزریق متغیر محیطی تا ری‌استارت فرایند ثابت می‌مونه. فایل ⁨mount⁩شده می‌تونه بدون بیلد دوباره عوض بشه، ولی اپ باید دوباره بخونه.

متغیر محیطی رو با فایل ⁨mount⁩شده قاطی نکنید. یکی لحظه‌ی لانچ قفل می‌شه. اون یکی روی مسیر فایل قابل تازه‌سازیه. حالا می‌رسیم به سکرت پویا. اعتبار کوتاه‌عمر.

</div>
-->

---
layout: default
class: sc
section: Dynamic
---

<div class="sc-kicker">Dynamic Secrets</div>

# Dynamic Secrets: Short-Lived Credentials

<div class="sc-lead">Request scoped DB credentials with a lease — the manager creates and later removes the user.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.05s">
    <rect x="20" y="80" width="160" height="90" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc"/>
    <text x="100" y="120" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Service</text>
    <text x="100" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:11px">requests DB creds</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="190" :y1="125" :x2="250" :y2="125" color="#f4c14a" :width="2.2" flow/>
    <rect x="260" y="70" width="200" height="110" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="2"/>
    <text x="360" y="110" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">Secrets manager</text>
    <text x="360" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size:11px">Creates DB user</text>
    <text x="360" y="165" text-anchor="middle" fill="#fde68a" style="font-size:11px">Issues lease</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="470" :y1="125" :x2="540" :y2="125" color="#f4c14a" :width="2.2" flow/>
    <rect x="550" y="70" width="160" height="110" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="630" y="115" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">Database</text>
    <text x="630" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:11px">Scoped user exists</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="720" :y1="125" :x2="760" :y2="125" color="#fb7185" :width="2.2"/>
    <rect x="770" y="80" width="130" height="90" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
    <text x="835" y="120" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">Lease ends</text>
    <text x="835" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:11px">user removed</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

تو سکرت پویا، سرویس اعتبارنامه‌ی محدود و کوتاه‌عمر برای دیتابیس می‌خواد. مدیر سکرت کاربر دیتابیس رو می‌سازه، ⁨lease⁩ می‌ده، سرویس استفاده می‌کنه، و وقتی ⁨lease⁩ تموم شد کاربر حذف می‌شه.

اگه لو بره، عمر مفیدش کوتاهه و شعاع انفجار محدوده. این قوی‌ترین شکل کاهش ریسک برای دسترسی دیتابیسه. ولی هزینه‌ی عملیاتی داره که بعد می‌بینیم.

</div>
-->

---
layout: default
class: sc
section: DynLife
---

<div class="sc-kicker">Lifecycle</div>

# Dynamic-Secret Lifecycle and Trade-offs

<div class="sc-lead">Request → create → lease → use → renew or expire → cleanup — with real caveats.</div>

<svg viewBox="0 0 920 160" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="10" y="40" width="130" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc"/>
    <text x="75" y="80" text-anchor="middle" fill="#c7d2fe" style="font-size:12px" font-weight="800">1 · Request</text>
  </g>
  <g class="sc-in" style="--d:.08s">
    <ScArrow :x1="145" :y1="75" :x2="175" :y2="75" color="#f4c14a" :width="2"/>
    <rect x="180" y="40" width="130" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="245" y="80" text-anchor="middle" fill="#bae6fd" style="font-size:12px" font-weight="800">2 · Create</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="315" :y1="75" :x2="345" :y2="75" color="#f4c14a" :width="2"/>
    <rect x="350" y="40" width="130" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="415" y="80" text-anchor="middle" fill="#fde68a" style="font-size:12px" font-weight="800">3 · Lease</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="485" :y1="75" :x2="515" :y2="75" color="#f4c14a" :width="2"/>
    <rect x="520" y="40" width="110" height="70" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
    <text x="575" y="80" text-anchor="middle" fill="#99f6e4" style="font-size:12px" font-weight="800">4 · Use</text>
  </g>
  <g class="sc-in" style="--d:.2s">
    <ScArrow :x1="635" :y1="75" :x2="665" :y2="75" color="#f4c14a" :width="2"/>
    <rect x="670" y="40" width="110" height="70" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
    <text x="725" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="800">5 · Renew</text>
    <text x="725" y="90" text-anchor="middle" fill="#a7f3d0" style="font-size:11px">or expire</text>
  </g>
  <g class="sc-in" style="--d:.24s">
    <ScArrow :x1="785" :y1="75" :x2="810" :y2="75" color="#fb7185" :width="2"/>
    <rect x="815" y="40" width="95" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185"/>
    <text x="862" y="80" text-anchor="middle" fill="#fecaca" style="font-size:12px" font-weight="800">6 · Clean</text>
  </g>
</svg>

<div class="sc-grid-3 mt-1" style="gap:0.5rem">
  <div class="sc-card bad sc-in" style="--d:.28s; padding:0.6rem">
    <div class="sc-card-title" style="font-size:0.82rem; color:#fecaca">Depends on manager</div>
    <div class="sc-card-sub mt-1" style="font-size:0.72rem">Issuance fails if the store is down</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.32s; padding:0.6rem">
    <div class="sc-card-title" style="font-size:0.82rem; color:#fecaca">Lease renewal</div>
    <div class="sc-card-sub mt-1" style="font-size:0.72rem">Missed renewals drop access</div>
  </div>
  <div class="sc-card bad sc-in" style="--d:.36s; padding:0.6rem">
    <div class="sc-card-title" style="font-size:0.82rem; color:#fecaca">Connection pools</div>
    <div class="sc-card-sub mt-1" style="font-size:0.72rem">Pools must handle credential change</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

چرخه‌ی عمر: درخواست، ساخت کاربر، ⁨lease⁩، استفاده، تمدید یا انقضا، و پاک‌سازی. سه تا هشدار مهم. وابستگی به در دسترس بودن مدیر سکرت. اگه ⁨lease⁩ تمدید نشه دسترسی قطع می‌شه. و ⁨connection pool⁩ باید با عوض شدن اعتبارنامه کنار بیاد. وگرنه اتصال‌های کهنه می‌شکنن.

سکرت پویا شعاع انفجار رو کم می‌کنه، ولی اپ و زیرساخت رو به چرخه‌ی ⁨lease⁩ حساس می‌کنه. حالا می‌ریم سراغ چرخش سکرت‌های استاتیک. جایی که عجله باعث قطعی می‌شه.

</div>
-->

---
layout: default
class: sc
section: RotateRisk
---

<div class="sc-kicker">Rotation Risk</div>

# Why Rotation Can Cause Downtime

<div class="sc-lead">Invalidating the old credential while some instances still use it breaks traffic.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.06s">
    <rect x="40" y="40" width="180" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc"/>
    <text x="130" y="80" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Instance A</text>
    <text x="130" y="100" text-anchor="middle" fill="#93a6bd" style="font-size:11px">still on old cred</text>
    <rect x="40" y="140" width="180" height="70" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc"/>
    <text x="130" y="180" text-anchor="middle" fill="#c7d2fe" style="font-size:13px" font-weight="800">Instance B</text>
    <text x="130" y="200" text-anchor="middle" fill="#93a6bd" style="font-size:11px">still on old cred</text>
  </g>
  <g class="sc-in" style="--d:.14s">
    <ScArrow :x1="240" :y1="125" :x2="360" :y2="125" color="#fb7185" :width="2.2"/>
    <rect x="370" y="70" width="220" height="110" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2"/>
    <text x="480" y="115" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Immediate revoke</text>
    <text x="480" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size:12px">Old password invalid now</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="600" :y1="125" :x2="700" :y2="125" color="#fb7185" :width="2.2"/>
    <rect x="710" y="70" width="180" height="110" rx="14" fill="rgba(251,113,133,0.15)" stroke="#fb7185" stroke-width="2"/>
    <text x="800" y="115" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">Errors / downtime</text>
    <text x="800" y="145" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Auth failures cascade</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

اگه اعتبار قدیم رو فوراً باطل کنید در حالی که بعضی اینستنس‌ها هنوز همون رو دارن، احراز هویت شکست می‌خوره و قطعی می‌گیرید. چرخش امن یعنی همپوشانی کنترل‌شده بین قدیم و جدید. نه تعویض ناگهانی.

اسلاید بعد توالی بدون قطعی رو مرحله‌به‌مرحله نشون می‌ده.

</div>
-->

---
layout: default
class: sc
section: RotateSafe
---

<div class="sc-kicker">Zero Downtime</div>

# Zero-Downtime Rotation Sequence

<div class="sc-lead">Create new while old works → update store → refresh apps → confirm idle → revoke.</div>

<svg viewBox="0 0 920 265" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="15" y="30" width="170" height="80" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
    <text x="100" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size:11px" font-weight="800">1 · Create new</text>
    <text x="100" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:10px">old still valid</text>
  </g>
  <g class="sc-in" style="--d:.08s">
    <ScArrow :x1="195" :y1="70" :x2="225" :y2="70" color="#f4c14a" :width="2"/>
    <rect x="230" y="30" width="170" height="80" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="315" y="60" text-anchor="middle" fill="#bae6fd" style="font-size:11px" font-weight="800">2 · Update manager</text>
    <text x="315" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:10px">publish new version</text>
  </g>
  <g class="sc-in" style="--d:.12s">
    <ScArrow :x1="410" :y1="70" :x2="440" :y2="70" color="#f4c14a" :width="2"/>
    <rect x="445" y="30" width="170" height="80" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="530" y="60" text-anchor="middle" fill="#fde68a" style="font-size:11px" font-weight="800">3 · Refresh apps</text>
    <text x="530" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:10px">gradual restart / reload</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="625" :y1="70" :x2="655" :y2="70" color="#f4c14a" :width="2"/>
    <rect x="660" y="30" width="240" height="80" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4"/>
    <text x="780" y="60" text-anchor="middle" fill="#99f6e4" style="font-size:11px" font-weight="800">4 · Confirm old unused</text>
    <text x="780" y="85" text-anchor="middle" fill="#93a6bd" style="font-size:10px">audit / metrics check</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <rect x="230" y="150" width="460" height="85" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="2"/>
    <text x="460" y="185" text-anchor="middle" fill="#fecaca" style="font-size:14px" font-weight="800">5 · Revoke the old credential</text>
    <text x="460" y="210" text-anchor="middle" fill="#93a6bd" style="font-size:12px">Only after every consumer has moved on</text>
  </g>
</svg>

<!--
<div dir="rtl" lang="fa">

ترتیب امن اینه. اول اعتبار جدید رو بسازید، در حالی که قدیم هنوز کار می‌کنه. مقدار رو تو مدیر سکرت به‌روز کنید. اپ‌ها رو تدریجی ⁨refresh⁩ یا ری‌استارت کنید. با ممیزی یا متریک مطمئن شو کسی دیگه قدیم رو نمی‌خونه. بعد قدیم رو باطل کنید.

همپوشانی کوتاه، قیمت قطعی صفره. حالا اصل حداقل دسترسی برای ⁨workload⁩ها.

</div>
-->

---
layout: default
class: sc
section: LeastPriv
---

<div class="sc-kicker">Least Privilege</div>

# Least Privilege for Workloads

<div class="sc-lead">Per-service access, separate credentials per workload and environment, tight policies.</div>

<div class="sc-grid-3 mt-2" style="gap:0.6rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#bae6fd">Per-service access</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Orders cannot read Payments secrets</div>
  </div>
  <div class="sc-card sc-in" style="--d:.12s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#fde68a">Separate credentials</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">One identity per workload and environment</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.9rem">
    <div class="sc-card-title" style="font-size:0.95rem; color:#a7f3d0">Narrow policies</div>
    <div class="sc-card-sub mt-2" style="font-size:0.8rem">Each service reaches only the secrets it needs</div>
  </div>
</div>

<div class="sc-chip gold mt-3 sc-in" style="--d:.28s; white-space:normal; max-width:100%; height:auto; line-height:1.35; font-size:0.8rem">
  Shared long-lived credentials violate least privilege by design
</div>

<!--
<div dir="rtl" lang="fa">

اصل حداقل دسترسی یعنی دسترسی به‌ازای سرویس، اعتبار جدا برای هر ⁨workload⁩ و هر محیط، و سیاستی که فقط سکرت‌های لازم رو باز می‌کنه. ⁨Orders⁩ نباید سکرت ⁨Payments⁩ رو بخونه.

اعتبار مشترک طولانی‌عمر دقیقاً ضد این اصله. بعد از ⁨workload⁩، نوبت دسترسی انسانی و پایش ممیزیه.

</div>
-->

---
layout: default
class: sc
section: Humans
---

<div class="sc-kicker">Humans &amp; Detection</div>

# Human Access and Audit Monitoring

<div class="sc-lead">Break-glass is temporary, approved, and logged — monitor unusual secret reads.</div>

<div class="sc-grid-2 mt-2" style="gap:0.7rem">
  <div class="sc-card sc-in" style="--d:.06s; padding:1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#fde68a">Break-glass access</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Temporary · approved · fully audited</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Not standing human rights to production secrets</div>
  </div>
  <div class="sc-card sc-in" style="--d:.14s; padding:1rem">
    <div class="sc-card-title" style="font-size:1rem; color:#bae6fd">Watch the audit stream</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Unusual callers · locations · volume</div>
    <div class="sc-card-sub mt-2" style="font-size:0.82rem">Unexpected secret paths being read</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

دسترسی انسانی اضطراری، یا ⁨break-glass⁩، باید موقت باشه، تأییدشده باشه، و همه‌ش لاگ بشه. نه حق دائمی روی سکرت پروداکشن. هم‌زمان جریان ممیزی رو برای فراخوان‌کننده‌ی غیرعادی، مکان غیرمنتظره، حجم بالا، یا خوندن مسیر سکرت غیرمنتظره پایش کنید.

مدیر سکرت بدون پایش، فقط یه گاوصندوق بی‌نگهبانه. اگه با وجود همه‌ی اینا سکرت لو رفت، ترتیب پاسخ مهمه.

</div>
-->

---
layout: default
class: sc
section: Incident
---

<div class="sc-kicker">Incident Response</div>

# Responding to a Secret Leak

<div class="sc-lead">Rotate or revoke first — then investigate, fix the path, and clean secondary copies.</div>

<svg viewBox="0 0 920 200" class="sc-svg mt-1">
  <g class="sc-in" style="--d:.04s">
    <rect x="15" y="40" width="200" height="110" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="2"/>
    <text x="115" y="85" text-anchor="middle" fill="#fecaca" style="font-size:13px" font-weight="800">1 · Rotate / revoke</text>
    <text x="115" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Stop the bleeding</text>
  </g>
  <g class="sc-in" style="--d:.1s">
    <ScArrow :x1="225" :y1="95" :x2="255" :y2="95" color="#f4c14a" :width="2"/>
    <rect x="265" y="40" width="200" height="110" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a"/>
    <text x="365" y="85" text-anchor="middle" fill="#fde68a" style="font-size:13px" font-weight="800">2 · Inspect audits</text>
    <text x="365" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Who used it?</text>
  </g>
  <g class="sc-in" style="--d:.16s">
    <ScArrow :x1="475" :y1="95" :x2="505" :y2="95" color="#f4c14a" :width="2"/>
    <rect x="515" y="40" width="180" height="110" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc"/>
    <text x="605" y="85" text-anchor="middle" fill="#bae6fd" style="font-size:13px" font-weight="800">3 · Fix leak path</text>
    <text x="605" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Prevent recurrence</text>
  </g>
  <g class="sc-in" style="--d:.22s">
    <ScArrow :x1="705" :y1="95" :x2="735" :y2="95" color="#f4c14a" :width="2"/>
    <rect x="745" y="40" width="160" height="110" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399"/>
    <text x="825" y="85" text-anchor="middle" fill="#a7f3d0" style="font-size:13px" font-weight="800">4 · Clean copies</text>
    <text x="825" y="115" text-anchor="middle" fill="#93a6bd" style="font-size:11px">Where practical</text>
  </g>
</svg>

<div class="sc-chips mt-2" style="gap:0.4rem; flex-wrap:wrap">
  <div class="sc-chip sc-in" style="--d:.28s; font-size:0.72rem">Gitleaks</div>
  <div class="sc-chip sc-in" style="--d:.3s; font-size:0.72rem">TruffleHog</div>
  <div class="sc-chip sc-in" style="--d:.32s; font-size:0.72rem">detect-secrets</div>
  <div class="sc-chip sc-in" style="--d:.34s; font-size:0.72rem">GitHub secret scanning</div>
  <div class="sc-chip sc-in" style="--d:.36s; font-size:0.72rem">GitLab secret detection</div>
</div>

<!--
<div dir="rtl" lang="fa">

ترتیب پاسخ اینه. اول بچرخونید یا باطل کنید. خون‌ریزی رو بند بیارید. بعد لاگ ممیزی رو ببینید چه کسی استفاده کرده. بعد مسیر نشت رو ببندید تا تکرار نشه. در نهایت کپی‌های ثانویه رو تا جایی که عملی باشه پاک کنید. بازنویسی تاریخچه‌ی ⁨Git⁩ جای چرخش رو نمی‌گیره.

برای کشف نشت: ⁨Gitleaks⁩، ⁨TruffleHog⁩، ⁨detect-secrets⁩، ⁨GitHub secret scanning⁩، و ⁨GitLab secret detection⁩. اسلاید آخر جمع‌بندی ⁨Kubernetes⁩، فروشگاه‌های ابری، و چک‌لیست نهایی‌ست.

</div>
-->

---
layout: default
class: sc
section: Close
---

<div class="sc-kicker">Platform &amp; Checklist</div>

# Kubernetes, Cloud Stores, and Closing Checklist

<div class="sc-lead">Base64 is not encryption — protect the secrets manager itself.</div>

<div class="sc-grid-2 mt-1" style="gap:0.5rem">
  <div class="sc-card bad sc-in" style="--d:.05s; padding:0.65rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#fecaca">Kubernetes cautions</div>
    <div class="sc-card-sub mt-1" style="font-size:0.74rem">Base64 ≠ encryption · need encryption at rest + RBAC</div>
    <div class="sc-card-sub mt-1" style="font-size:0.74rem">Leaks via manifests · Helm values · CI logs · backups</div>
  </div>
  <div class="sc-card sc-in" style="--d:.1s; padding:0.65rem 0.8rem">
    <div class="sc-card-title" style="font-size:0.88rem; color:#bae6fd">Cloud-native vs independent</div>
    <div class="sc-card-sub mt-1" style="font-size:0.74rem">Cloud stores fit single-cloud simplicity</div>
    <div class="sc-card-sub mt-1" style="font-size:0.74rem">Vault-style options for multi-cloud / on-premises</div>
  </div>
</div>

<div class="sc-grid-2 mt-1" style="gap:0.45rem">
  <div class="sc-card sc-in" style="--d:.16s; padding:0.55rem 0.75rem">
    <div class="sc-card-title" style="font-size:0.82rem; color:#a7f3d0">Identity over secret-zero</div>
  </div>
  <div class="sc-card sc-in" style="--d:.18s; padding:0.55rem 0.75rem">
    <div class="sc-card-title" style="font-size:0.82rem; color:#fde68a">Least privilege + audit</div>
  </div>
  <div class="sc-card sc-in" style="--d:.2s; padding:0.55rem 0.75rem">
    <div class="sc-card-title" style="font-size:0.82rem; color:#99f6e4">Rotate with overlap</div>
  </div>
  <div class="sc-card sc-in" style="--d:.22s; padding:0.55rem 0.75rem">
    <div class="sc-card-title" style="font-size:0.82rem; color:#c7d2fe">Revoke first on leak</div>
  </div>
</div>

<!--
<div dir="rtl" lang="fa">

تو ⁨Kubernetes⁩، ⁨base64⁩ رمزنگاری نیست. باید ⁨encryption at rest⁩ و ⁨RBAC⁩ درست تنظیم بشه. سکرت می‌تونه از ⁨manifest⁩، مقادیر ⁨Helm⁩، لاگ ⁨CI⁩، یا بکاپ نشت کنه. فروشگاه ابری برای تک‌ابری ساده‌ست. گزینه‌های مستقل مثل ⁨Vault⁩ برای چندابری یا ⁨on-premises⁩ مناسب‌ترن.

و خودِ مدیر سکرت رو هم باید محافظت کنید. ریشه‌ی اعتماده. جمع‌بندی: هویت به‌جای ⁨secret-zero⁩، حداقل دسترسی و ممیزی، چرخش با همپوشانی، و تو نشت اول باطل کردن. ممنون که همراه بودید. اگه تجربه‌ی پیاده‌سازی ⁨Vault⁩ یا چرخش بدون قطعی دارید، تو نظرات بنویسید.

</div>
-->
