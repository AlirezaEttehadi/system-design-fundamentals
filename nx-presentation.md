---
theme: default
title: Unlocking the Full Potential of Nx
info: |
  Evolving our monorepo architecture — from growing pains to blazing-fast pipelines.
  A practical look at project graphs, affected commands, module boundaries, and DX automation.
highlighter: shiki
colorSchema: dark
transition: fade
clickAnimation: fade-in,up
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
duration: 40min
timer: countdown
defaults:
  layout: default
seoMeta:
  ogTitle: Unlocking the Full Potential of Nx
  ogDescription: Evolving our monorepo architecture with project graphs, caching, and intentional boundaries
layout: cover
class: text-left
---

<div class="flex items-center gap-3 mb-6">
  <div class="nx-hero-mark">Nx</div>
  <span class="nx-badge">Monorepo · Architecture · DX</span>
</div>

# Unlocking the Full Potential of Nx

<div class="mt-5 max-w-190 text-xl muted leading-snug">
  Evolving Our Monorepo Architecture:<br>
  From Growing Pains to Blazing-Fast Pipelines
</div>

<div class="mt-12 flex gap-8 text-sm muted">
  <div>Why Monorepo · Why Nx</div>
  <div>Project Graph</div>
  <div>Affected & Caching</div>
  <div>Boundaries · Generators</div>
</div>

<!--
Open by framing this as a maturity story: we already adopted Nx; now we unlock the enterprise mechanics that match how the codebase and team have grown.
-->

---
layout: default
---

<div class="nx-kicker">Start with why</div>

# Why a monorepo?

<div class="mt-3 text-lg muted leading-snug">
  One repository, many projects — sharing code, tooling, and visibility.
</div>

<div class="grid grid-cols-2 gap-3 mt-5">
  <div v-click class="nx-panel">
    <div class="font-semibold mb-1"><span class="nx-accent">Atomic changes</span> · one PR, every consumer</div>
    <p class="muted text-sm m-0 leading-snug">Update a library and all of its consumers together — no chains of version bumps.</p>
  </div>
  <div v-click class="nx-panel">
    <div class="font-semibold mb-1"><span class="nx-accent">Code sharing</span> · no publishing</div>
    <p class="muted text-sm m-0 leading-snug">UI kits, API clients, and types are imported directly — no internal npm release cycle.</p>
  </div>
  <div v-click class="nx-panel">
    <div class="font-semibold mb-1"><span class="nx-accent">Consistency</span> · one toolchain</div>
    <p class="muted text-sm m-0 leading-snug">Shared lint, test, TypeScript, and CI configuration — the same conventions everywhere.</p>
  </div>
  <div v-click class="nx-panel">
    <div class="font-semibold mb-1"><span class="nx-accent">Visibility</span> · safe refactors</div>
    <p class="muted text-sm m-0 leading-snug">See every consumer before changing an API; cross-project refactors land in a single pass.</p>
  </div>
</div>

<div v-click class="nx-panel-sky mt-3 text-sm">
  A monorepo is <span class="nx-accent font-semibold">not a monolith</span> — projects stay independently buildable, testable, and deployable.
</div>

<!--
Set the baseline before talking about tools. The value is co-location plus shared standards — not one giant app.
-->

---
layout: default
---

<div class="nx-kicker">Start with why</div>

# When should we choose a monorepo?

<div class="grid grid-cols-2 gap-5 mt-6">
  <div v-click class="nx-panel-emerald">
    <div class="font-semibold text-lg mb-3 nx-emerald">A strong fit when…</div>
    <ul class="text-sm space-y-2 m-0">
      <li>Several apps share code — UI kits, API clients, domain types</li>
      <li>Changes regularly span more than one project</li>
      <li>One organization wants shared standards and a single toolchain</li>
      <li>CI should answer “what does this change affect?” in one place</li>
    </ul>
  </div>
  <div v-click class="nx-panel">
    <div class="font-semibold text-lg mb-3">Think twice when…</div>
    <ul class="text-sm space-y-2 m-0">
      <li>Projects are unrelated and share little or no code</li>
      <li>Strict access isolation is required per codebase</li>
      <li>Stacks and release cadences have no meaningful overlap</li>
      <li>There is no plan to invest in build tooling as it grows</li>
    </ul>
  </div>
</div>

<div v-click class="nx-panel-indigo mt-5 text-lg font-semibold leading-snug">
  Choosing a monorepo is choosing to co-locate —
  <span class="nx-indigo">the build system is what lets it scale.</span>
</div>

<!--
The last “think twice” bullet is the bridge: without a smart build system, a growing monorepo gets slower with every project.
-->

---
layout: default
---

<div class="nx-kicker">The tooling landscape</div>

# Workspaces vs Turborepo vs Nx

<div class="mt-2 text-sm muted">All three build on npm / pnpm / yarn workspaces for installing and linking packages.</div>

<table class="nx-table mt-4">
  <thead>
    <tr>
      <th>Capability</th>
      <th>Plain workspaces</th>
      <th>Turborepo</th>
      <th>Nx</th>
    </tr>
  </thead>
  <tbody>
    <tr v-click>
      <td class="font-semibold">Task orchestration</td>
      <td class="nx-compare-before">Basic (<code>pnpm -r</code>)</td>
      <td>Task pipelines</td>
      <td class="nx-compare-after">Task graph + parallelism</td>
    </tr>
    <tr v-click>
      <td class="font-semibold">Local & remote caching</td>
      <td class="nx-compare-before">—</td>
      <td>Yes</td>
      <td class="nx-compare-after">Yes</td>
    </tr>
    <tr v-click>
      <td class="font-semibold">Changed-only runs</td>
      <td class="nx-compare-before">pnpm filters only</td>
      <td><code>--affected</code></td>
      <td class="nx-compare-after"><code>nx affected</code></td>
    </tr>
    <tr v-click>
      <td class="font-semibold">Dependency graph source</td>
      <td class="nx-compare-before"><code>package.json</code></td>
      <td><code>package.json</code></td>
      <td class="nx-compare-after"><code>package.json</code> + source imports</td>
    </tr>
    <tr v-click>
      <td class="font-semibold">Module boundaries</td>
      <td class="nx-compare-before">—</td>
      <td>Newer, package-level</td>
      <td class="nx-compare-after">Tags + lint rule in the IDE</td>
    </tr>
    <tr v-click>
      <td class="font-semibold">Code generators</td>
      <td class="nx-compare-before">—</td>
      <td>Basic (<code>turbo gen</code>)</td>
      <td class="nx-compare-after">Generators + plugins</td>
    </tr>
    <tr v-click>
      <td class="font-semibold">Automated upgrades</td>
      <td class="nx-compare-before">—</td>
      <td>Turbo config codemods</td>
      <td class="nx-compare-after"><code>nx migrate</code> across frameworks</td>
    </tr>
  </tbody>
</table>

<!--
Be fair: each tool is right for some repos. Walk row by row — the gap widens as we move from speed (caching) to architecture (boundaries, generators, migrations).
-->

---
layout: default
---

<div class="nx-kicker">Our choice</div>

# Why Nx for this repository?

<div class="grid grid-cols-3 gap-4 mt-6">
  <div v-click class="nx-panel">
    <div class="nx-num mb-2">01</div>
    <div class="font-semibold text-lg mb-2">Sees our real dependencies</div>
    <p class="muted text-sm leading-snug m-0">
      Our libraries are wired through <code>tsconfig.base.json</code> path aliases. Nx reads source imports, so affected runs and caching follow the actual code.
    </p>
  </div>
  <div v-click class="nx-panel">
    <div class="nx-num mb-2">02</div>
    <div class="font-semibold text-lg mb-2">Architecture as policy</div>
    <p class="muted text-sm leading-snug m-0">
      Tags plus <code>@nx/enforce-module-boundaries</code> turn layering rules into lint errors developers see before committing.
    </p>
  </div>
  <div v-click class="nx-panel">
    <div class="nx-num mb-2">03</div>
    <div class="font-semibold text-lg mb-2">Evolution built in</div>
    <p class="muted text-sm leading-snug m-0">
      Generators standardize new libraries, <code>nx migrate</code> handles upgrades with codemods, and <code>nx release</code> covers versioning.
    </p>
  </div>
</div>

<div v-click class="grid grid-cols-2 gap-4 mt-5 text-sm">
  <div class="nx-panel">
    <span class="font-semibold">Turborepo</span>
    <span class="muted"> — a lean, excellent task runner for package-based JavaScript repos.</span>
  </div>
  <div class="nx-panel">
    <span class="font-semibold">Plain workspaces</span>
    <span class="muted"> — enough for a handful of packages without heavy CI needs.</span>
  </div>
</div>

<div v-click class="mt-5 text-lg font-semibold nx-accent">
  We needed graph accuracy, guardrails, and automation in one tool.
</div>

<!--
Close the “why” section: Nx was already the right choice — the rest of the talk is about using what it offers.
-->

---
layout: default
---

<div class="nx-kicker">The hook</div>

# What happens when a Monorepo naturally scales?

<div class="mt-8 space-y-3">
  <div v-click class="nx-panel flex items-center gap-4 text-lg">
    <span class="text-2xl">⏳</span>
    <span>Longer CI pipeline waiting times</span>
  </div>
  <div v-click class="nx-panel flex items-center gap-4 text-lg">
    <span class="text-2xl">🔍</span>
    <span>Difficulty tracking hidden inter-module dependencies</span>
  </div>
  <div v-click class="nx-panel flex items-center gap-4 text-lg">
    <span class="text-2xl">📁</span>
    <span>Friction and overhead in manually setting up new packages</span>
  </div>
  <div v-click class="nx-panel flex items-center gap-4 text-lg">
    <span class="text-2xl">⚙️</span>
    <span>Re-running redundant tasks for untouched areas</span>
  </div>
</div>

<!--
Reveal each item with clicks. Let the room nod along — these are familiar scaling signals, not failures.
-->

---
layout: two-cols
---

<div class="nx-kicker">Context</div>

# Scaling & complexity

Early phases prioritize **rapid feature shipping** — and that is the right call.

As projects and domains multiply, tooling configurations need **intentional fine-tuning** to keep pace with the scale.

::right::

<div v-click class="nx-panel-sky h-full flex flex-col justify-center">
  <div class="text-sm muted mb-3">Core message</div>
  <div class="text-xl font-semibold leading-snug">
    Great tools like Nx need
    <span class="nx-accent">explicit architectural boundaries</span>
    to unleash their real power.
  </div>
</div>

<!--
Bridge from “we grew” to “now we tune.” Avoid language that dismisses the earlier baseline — it got us here.
-->

---
layout: default
---

<div class="nx-kicker">Foundation</div>

# What is Nx?

<div class="grid grid-cols-3 gap-4 mt-8">
  <div v-click class="nx-panel">
    <div class="nx-num mb-2">01</div>
    <div class="font-semibold text-lg mb-2">Smart build system</div>
    <p class="muted text-sm leading-snug m-0">
      Framework-agnostic, enterprise-grade orchestration for monorepos of any size.
    </p>
  </div>
  <div v-click class="nx-panel">
    <div class="nx-num mb-2">02</div>
    <div class="font-semibold text-lg mb-2">Static analysis</div>
    <p class="muted text-sm leading-snug m-0">
      Deep understanding of codebase relations — who depends on whom, and why it matters.
    </p>
  </div>
  <div v-click class="nx-panel">
    <div class="nx-num mb-2">03</div>
    <div class="font-semibold text-lg mb-2">Three pillars</div>
    <p class="muted text-sm leading-snug m-0">
      Developer experience, computational efficiency, and maintainable architecture.
    </p>
  </div>
</div>

<div v-click class="nx-panel-indigo mt-5 text-sm leading-relaxed">
  Nx is not only a task runner — it is a system for making large workspaces <span class="nx-indigo font-semibold">fast, understandable, and safe to change</span>.
</div>

<!--
Keep this high-level. The next three slides deepen each capability.
-->

---
layout: default
---

<div class="nx-kicker">Pillar 1</div>

# Project Graph

<div class="grid grid-cols-2 gap-5 mt-8">
  <div class="space-y-4">
    <div class="nx-panel">
      <div class="font-semibold text-lg mb-2">Automatic DAG</div>
      <p class="muted text-sm m-0 leading-snug">
        Nx computes a Directed Acyclic Graph of projects and their dependencies from the workspace itself.
      </p>
    </div>
    <div v-click class="nx-panel">
      <div class="font-semibold text-lg mb-2">Visual topology</div>
      <p class="muted text-sm m-0 leading-snug">
        Explore the full workspace with <code>nx graph</code> — see connections before you ship changes.
      </p>
    </div>
  </div>
  <div v-click class="nx-panel-sky flex flex-col justify-center">
    <div class="text-sm muted mb-3">Why it matters</div>
    <div class="text-xl font-semibold leading-snug">
      The project graph is the foundation of
      <span class="nx-accent">intelligent task orchestration</span>.
    </div>
    <p class="muted text-sm mt-4 mb-0 leading-snug">
      Every affected run, cache hit, and boundary rule sits on top of this model.
    </p>
  </div>
</div>

<!--
Optional live demo: briefly open nx graph if time allows.
-->

---
layout: default
---

<div class="nx-kicker">Pillar 2</div>

# Affected Commands & Computation Caching

<div class="grid grid-cols-2 gap-5 mt-8">
  <div class="nx-panel h-full">
    <div class="nx-badge mb-4">nx affected</div>
    <div class="font-semibold text-xl mb-3">Run only what changed</div>
    <p class="muted text-sm leading-snug m-0">
      Tasks execute strictly on changed projects and their downstream dependents —
      untouched areas stay out of the pipeline.
    </p>
    <div class="mt-5 text-sm font-mono nx-accent">
      nx affected -t lint,test,build
    </div>
  </div>
  <div v-click class="nx-panel-emerald h-full">
    <div class="nx-badge mb-4" style="background: rgba(52,211,153,0.12); border-color: rgba(52,211,153,0.28); color: #34d399;">
      Computation Caching
    </div>
    <div class="font-semibold text-xl mb-3">Instant task replay</div>
    <p class="muted text-sm leading-snug m-0">
      Local and remote cache restore identical task results in milliseconds —
      same inputs, zero rework.
    </p>
    <div class="mt-5 text-sm font-mono nx-emerald">
      cache hit → skip · restore · done
    </div>
  </div>
</div>

<!--
Emphasize the combination: affected narrows the work; caching makes repeated work free.
-->

---
layout: default
---

<div class="nx-kicker">Pillar 3</div>

# Enterprise Features — Beyond Just Build

<div class="grid grid-cols-2 gap-4 mt-8">
  <div v-click class="nx-panel">
    <div class="nx-num mb-2">Boundaries</div>
    <div class="font-semibold mb-1">Module Boundary Enforcement</div>
    <p class="muted text-sm m-0">Lint rules that protect architectural layers at commit time.</p>
  </div>
  <div v-click class="nx-panel">
    <div class="nx-num mb-2">Migrate</div>
    <div class="font-semibold mb-1">Automated Codemods & Upgrades</div>
    <p class="muted text-sm m-0"><code>nx migrate</code> keeps the workspace current with guided updates.</p>
  </div>
  <div v-click class="nx-panel">
    <div class="nx-num mb-2">Generators</div>
    <div class="font-semibold mb-1">Custom Workspace Generators</div>
    <p class="muted text-sm m-0">Codify how new packages are born — consistently, every time.</p>
  </div>
  <div v-click class="nx-panel">
    <div class="nx-num mb-2">Release</div>
    <div class="font-semibold mb-1">Automated Releases & SemVer</div>
    <p class="muted text-sm m-0"><code>nx release</code> for versioning, changelogs, and publish workflows.</p>
  </div>
</div>

<!--
These are the “enterprise unlocked” capabilities — preview that our journey focuses on boundaries + generators especially.
-->

---
layout: section
---

<div class="nx-kicker">Our journey</div>

# From Basic Usage to Full Optimization

<div class="mt-6 max-w-180 text-xl muted leading-snug">
  Nx was already in place. Several advanced mechanics were still underutilized —
  ready to be activated as the monorepo matured.
</div>

<!--
Section transition. Frame opportunities, not blame.
-->

---
layout: default
---

<div class="nx-kicker">Opportunity 1</div>

# Untracked Directories

<div class="grid grid-cols-2 gap-5 mt-8">
  <div class="nx-panel">
    <div class="text-sm muted mb-2">Observation</div>
    <div class="font-semibold text-lg mb-3">Missing formal project definitions</div>
    <p class="muted text-sm m-0 leading-snug">
      Some directories lacked <code>project.json</code> (or equivalent) entries —
      so they never appeared as first-class nodes in the workspace graph.
    </p>
  </div>
  <div v-click class="nx-panel-sky">
    <div class="text-sm muted mb-2">Consequence</div>
    <div class="font-semibold text-lg mb-3">Incomplete impact analysis</div>
    <p class="muted text-sm m-0 leading-snug">
      The Nx engine was unaware of those areas.
      <code>nx affected</code> could not accurately calculate downstream impacts in CI.
    </p>
  </div>
</div>

<!--
This is the unlock for accurate CI — visibility first.
-->

---
layout: default
---

<div class="nx-kicker">Opportunity 2</div>

# Project Naming Consistency

<div class="nx-panel mt-8">
  <div class="font-semibold text-xl mb-3">Diverse naming patterns across historical stages</div>
  <p class="muted leading-snug m-0">
    As the workspace grew through different eras, project names accumulated multiple conventions.
    That made CLI execution and target querying less predictable — and harder to teach.
  </p>
</div>

<div v-click class="nx-panel-indigo mt-5">
  <div class="text-sm muted mb-2">Opportunity</div>
  <div class="text-lg font-semibold leading-snug">
    A unified taxonomy turns the CLI into something developers can guess —
    <span class="nx-indigo">not something they have to memorize.</span>
  </div>
</div>

<!--
Naming is DX infrastructure. Keep the tone constructive.
-->

---
layout: default
---

<div class="nx-kicker">Opportunity 3</div>

# Dependency Graph Structure

<div class="grid grid-cols-2 gap-5 mt-8">
  <div class="nx-panel">
    <div class="text-sm muted mb-2">Without enforced boundaries</div>
    <div class="font-semibold text-lg mb-3">Cross-layer imports</div>
    <p class="muted text-sm m-0 leading-snug">
      Presentation libraries could reach into internal domain or data logic.
      The graph stayed correct — but architecture intent was not machine-enforced.
    </p>
  </div>
  <div v-click class="nx-panel-emerald">
    <div class="text-sm muted mb-2">Opportunity</div>
    <div class="font-semibold text-lg mb-3">Layered architecture</div>
    <p class="muted text-sm m-0 leading-snug">
      Move from complex, loosely constrained graphs to
      <span class="nx-emerald font-semibold">clean, strictly layered</span> dependency rules.
    </p>
  </div>
</div>

<!--
Show that the goal is clarity and long-term velocity, not restriction for its own sake.
-->

---
layout: default
---

<div class="nx-kicker">Opportunity 4</div>

# Package Bootstrapping Overhead

<div class="mt-8 space-y-4">
  <div class="nx-panel flex gap-4 items-start">
    <span class="nx-num mt-1">01</span>
    <div>
      <div class="font-semibold">Manual folder copying</div>
      <p class="muted text-sm m-0">New packages started from an existing folder, then hand-cleaned.</p>
    </div>
  </div>
  <div v-click class="nx-panel flex gap-4 items-start">
    <span class="nx-num mt-1">02</span>
    <div>
      <div class="font-semibold">Error-prone path updates</div>
      <p class="muted text-sm m-0">TypeScript path aliases and project configs needed careful, manual edits.</p>
    </div>
  </div>
  <div v-click class="nx-panel-sky flex gap-4 items-start">
    <span class="nx-num mt-1">→</span>
    <div>
      <div class="font-semibold">Opportunity: templating & automation</div>
      <p class="muted text-sm m-0">Eliminate friction and human error — make the standard path the fastest path.</p>
    </div>
  </div>
</div>

<!--
Sets up the generator story later.
-->

---
layout: default
---

<div class="nx-kicker">Action plan</div>

# The Roadmap

<div class="grid grid-cols-5 gap-3 mt-10">
  <div v-click class="nx-timeline-step">
    <div class="nx-panel h-full">
      <div class="nx-num mb-2">01</div>
      <div class="font-semibold text-sm leading-snug">Project Discovery & <code>project.json</code> Onboarding</div>
    </div>
  </div>
  <div v-click class="nx-timeline-step">
    <div class="nx-panel h-full">
      <div class="nx-num mb-2">02</div>
      <div class="font-semibold text-sm leading-snug">Unified Naming Conventions</div>
    </div>
  </div>
  <div v-click class="nx-timeline-step">
    <div class="nx-panel h-full">
      <div class="nx-num mb-2">03</div>
      <div class="font-semibold text-sm leading-snug">Strategic Tagging<br><code>scope</code> & <code>type</code></div>
    </div>
  </div>
  <div v-click class="nx-timeline-step">
    <div class="nx-panel h-full">
      <div class="nx-num mb-2">04</div>
      <div class="font-semibold text-sm leading-snug">Strict Module Boundaries</div>
    </div>
  </div>
  <div v-click class="nx-timeline-step">
    <div class="nx-panel h-full">
      <div class="nx-num mb-2">05</div>
      <div class="font-semibold text-sm leading-snug">Automated Scaffolding Scripts</div>
    </div>
  </div>
</div>

<!--
Walk the five steps as a single arc: visibility → taxonomy → tags → rules → automation.
-->

---
layout: default
---

<div class="nx-kicker">Steps 1 & 2</div>

# Formal Identification & Unified Taxonomy

<div class="grid grid-cols-2 gap-5 mt-8">
  <div class="nx-panel">
    <div class="nx-badge mb-3">Step 1</div>
    <div class="font-semibold text-lg mb-2">Declarative projects</div>
    <p class="muted text-sm m-0 leading-snug">
      Standardize every project with explicit <code>project.json</code> targets —
      lint, test, build, and more — visible to the Nx engine.
    </p>
  </div>
  <div v-click class="nx-panel">
    <div class="nx-badge mb-3">Step 2</div>
    <div class="font-semibold text-lg mb-2">Predictable naming</div>
    <p class="muted text-sm m-0 leading-snug">
      Establish one naming pattern across scopes so CLI commands and filters stay intuitive.
    </p>
  </div>
</div>

<div v-click class="nx-panel-emerald mt-5">
  <div class="text-sm muted mb-1">Result</div>
  <div class="text-lg font-semibold">
    100% visibility for <code>nx affected</code> · intuitive CLI commands
  </div>
</div>

<!--
Concrete win: CI trust and day-to-day discoverability.
-->

---
layout: default
---

<div class="nx-kicker">Steps 3 & 4</div>

# Tagging & Architecture Guardrails

<div class="grid grid-cols-2 gap-5 mt-6">
  <div>
    <div class="text-sm muted mb-3">Two-dimensional tagging matrix</div>
    <div class="nx-panel mb-3">
      <div class="font-mono text-sm nx-accent mb-2">type:*</div>
      <div class="flex flex-wrap gap-2 text-sm">
        <span class="nx-badge">feature</span>
        <span class="nx-badge">ui</span>
        <span class="nx-badge">data-access</span>
        <span class="nx-badge">util</span>
      </div>
    </div>
    <div v-click class="nx-panel">
      <div class="font-mono text-sm nx-indigo mb-2">scope:*</div>
      <p class="muted text-sm m-0">Domain boundaries that keep ownership and dependency direction clear.</p>
    </div>
  </div>
  <div v-click class="nx-panel-sky h-full flex flex-col justify-center">
    <div class="font-semibold text-lg mb-3">@nx/enforce-module-boundaries</div>
    <p class="muted text-sm leading-snug m-0">
      Illegal imports fail in the IDE and at lint time —
      <span class="nx-accent font-semibold">before</span> they reach CI or production.
    </p>
    <div class="mt-5 text-sm muted">
      Architecture becomes executable policy, not tribal knowledge.
    </div>
  </div>
</div>

<!--
If useful, sketch a quick allowed/denied import example verbally.
-->

---
layout: default
---

<div class="nx-kicker">Step 5</div>

# Developer Experience with Custom Automation

<div class="nx-panel mt-6">
  <div class="font-semibold text-xl mb-3">Custom generator / scaffolding script</div>
  <p class="muted text-sm leading-snug m-0">
    One CLI command prompts for <strong>name</strong>, <strong>type</strong>, and <strong>scope</strong> —
    then creates folders, a valid <code>project.json</code>, tags, and TypeScript path updates automatically.
  </p>
</div>

<div class="grid grid-cols-2 gap-5 mt-5">
  <div v-click class="nx-panel">
    <div class="text-sm muted mb-2">Before</div>
    <div class="text-2xl font-semibold">~10 minutes</div>
    <p class="muted text-sm m-0 mt-1">Manual copy, clean, wire, hope</p>
  </div>
  <div v-click class="nx-panel-emerald">
    <div class="text-sm muted mb-2">After</div>
    <div class="text-2xl font-semibold nx-emerald">~2 seconds</div>
    <p class="muted text-sm m-0 mt-1">Standardized, tagged, ready to use</p>
  </div>
</div>

<!--
DX punchline: the easiest path is the correct path.
-->

---
layout: default
---

<div class="nx-kicker">Impact</div>

# Before & After

<table class="nx-table mt-6">
  <thead>
    <tr>
      <th>Dimension</th>
      <th>Before</th>
      <th>After</th>
    </tr>
  </thead>
  <tbody>
    <tr v-click>
      <td class="font-semibold">Impact Analysis</td>
      <td class="nx-compare-before">Unpredictable triggers</td>
      <td class="nx-compare-after">100% accurate <code>nx affected</code></td>
    </tr>
    <tr v-click>
      <td class="font-semibold">Pipeline Speed</td>
      <td class="nx-compare-before">Redundant task executions</td>
      <td class="nx-compare-after">Optimized runs + robust caching</td>
    </tr>
    <tr v-click>
      <td class="font-semibold">Architecture</td>
      <td class="nx-compare-before">Tangled dependencies</td>
      <td class="nx-compare-after">Clear, layered, lint-enforced boundaries</td>
    </tr>
    <tr v-click>
      <td class="font-semibold">DX</td>
      <td class="nx-compare-before">Manual copying & config edits</td>
      <td class="nx-compare-after">One-command automated scaffolding</td>
    </tr>
  </tbody>
</table>

<!--
Pause here — this slide is the “so what” for leadership and engineers alike.
-->

---
layout: center
class: text-left
---

<div class="nx-kicker">Takeaways · Q&A</div>

# Key takeaways

<div class="mt-6 space-y-3 max-w-195">
  <div v-click class="nx-panel flex gap-4 items-start">
    <span class="nx-num">1</span>
    <span>Tooling needs intentional architecture to deliver its true ROI.</span>
  </div>
  <div v-click class="nx-panel flex gap-4 items-start">
    <span class="nx-num">2</span>
    <span>Codify architectural rules into the linter — not tribal knowledge.</span>
  </div>
  <div v-click class="nx-panel flex gap-4 items-start">
    <span class="nx-num">3</span>
    <span>Make the standardized path the easiest path for developers.</span>
  </div>
</div>

<div v-click class="mt-8 text-xl font-semibold nx-accent">
  Open floor — questions & shared experiences welcome.
</div>

<!--
Invite stories: what boundaries or generators have helped other teams?
-->
