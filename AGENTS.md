# Slide guidelines for System Design Fundamentals

Apply these rules when creating or editing any of the 159 Slidev sessions. Change only the sessions the user requests.

## Content preservation — highest priority

The original session is the single source of truth. **Content preservation takes priority over every other guideline in this file.** Change content only when the user explicitly requests it, and limit changes to what they request.

When editing an existing session without a request to change its content, follow these rules.

- Preserve every topic, concept, example, scenario, analogy, technical detail, assumption, number, and takeaway.
- Preserve the original teaching sequence and reasoning.
- Never add, remove, replace, simplify away, or reinterpret educational content.
- Never invent stories, characters, examples, technical explanations, or trade-offs.
- Limit improvements to visual presentation, animation, layout, and the naturalness of the narration.
- Apply storytelling and narration guidelines only when compatible with the original content. Keep multiple examples if the session uses them.
- Report potential content improvements separately without applying them.

## Narration goal — make a word-for-word read sound spontaneous

**Even if I read every word of the script, the viewer should feel like I’m explaining it to them off the cuff.**

**Write for the ear.** Imagine a lightly edited transcript of an excellent spontaneous explanation. Every word should be ready to read aloud. The viewer should feel that Alireza is working through the idea with them, right there in the moment.

Write the complete narration in Alireza’s voice, as if he’s explaining the idea to one person. Keep that voice consistent across the course. If a line needs improvisation to sound natural, rewrite it before recording.

## Final slide rule

**The last slide must show only a recap of the current session.** This rule covers the title, visuals, on-screen text, and every click state. The only exception in the speaker notes is a brief farewell after the recap.

- Return to the opening problem. Use a visual or a brief comparison to recap the answer, decision, or main takeaway. The final frame must make sense on its own.
- Never mention or hint at the next session or video. Omit its title, number, preview, link, and any invitation to watch it. Do not reserve space for a suggested video.
- Keep open questions, exercises, new material, and subscription prompts out of the final slide and its narration. Place any exercises before the recap.
- End every session’s narration with one short, natural farewell, such as **“Take care!”** Keep the recap on screen as you say it. Add no on-screen farewell or extra click.
- The recap is the end screen. Do not add another slide after it. During review, check the last slide and its narration separately.

## Visual design

- [ ] Keep the 16:9 aspect ratio and a base canvas width of 980 pixels. For mobile readability, aim for titles around 47 px, body text at 24–28 px, and important labels at 18 px or larger.
- [ ] Present one concept per slide. Move detailed explanations into the speaker notes. If the frame still feels crowded, split the content across several click states or slides.
- [ ] Hide the footer and slide number in the audience view. Keep the bottom 80 px of the canvas clear for subtitles.
- [ ] Use the course’s shared fonts, colors, and icons. Keep the color and symbol for each role in a diagram consistent across all steps.
- [ ] Check the contrast of text, arrows, and the active path against the dark background. Pair status colors with labels or symbols.
- [ ] Vary the layout to suit the topic. Use architecture diagrams, comparisons, large numbers, timelines, charts, questions, and recaps.

## Animation and diagrams

- [ ] Use zoom and pan to follow the explanation. Spotlight the active area and dim the surrounding elements while keeping them legible.
- [ ] Animate the path and direction of requests, responses, and messages between services. Match the animation to the system’s actual behavior.
- [ ] When relevant, simulate rising load, failure, and recovery step by step. Show the signs of each change and its impact on users.
- [ ] Animate numbers and charts in sync with the narration. Keep units and scales consistent across comparisons. Clearly identify illustrative figures.
- [ ] Start with a simple architecture and expand it gradually. Keep unchanged components in the same positions across slides and explain why each new component is needed.
- [ ] Keep slide transitions short and smooth. Use `fade` by default and respect reduced-motion preferences.
- [ ] Match each visual change to the corresponding sentence in the narration. Add one `[click]` marker to the notes for each manual step. Check that the markers match the steps defined by `clicks`, `v-click`, and `$clicks`.

## Content and narration

- [ ] Put each sentence or natural speaking unit on its own line. Make breaks visible in presenter view. Keep delivery cues separate from spoken words. Use `[Pause for a moment.]` for thinking time and bold key words sparingly for emphasis.
- [ ] Break long explanations and calculations into beats. Give the viewer time to picture each step, then explain what the result changes. Introduce a term when the viewer can see why it matters.
- [ ] Give recurring characters familiar, easy-to-pronounce names. Use pronouns when the reference is clear. Bring the name back when the viewpoint changes or the viewer needs a reminder.
- [ ] Rehearse word for word at a comfortable pace. Start with 125–135 spoken words per minute when estimating duration, then allow time for pauses and visual changes. Keep the delivery relaxed even if that means trimming the script.
- [ ] Begin every session with exactly **“Hi, I’m Alireza.”** Say it once in the first slide’s speaker notes. On the next line, introduce the session’s topic in one short sentence starting with **“Today, I want to talk about…”** Then go straight into the story. Keep both lines in the narration only, with no click between them. Skip the welcome, episode number, agenda, and any further introduction.
- [ ] Write all on-screen text and speaker notes in English. Keep the notes inside an HTML comment. Aim for spoken English at about IELTS Band 7. Use familiar words and explain technical terms through the example.
- [ ] Sound like a YouTube host walking a viewer through the slides in a real conversation. Use contractions, vary sentence length, and give the viewer time to follow the action. Avoid canned transitions, repetitive sentence patterns, and reading slide text aloud.
- [ ] Start the story with someone trying to do something specific. Show what goes wrong and why it matters to them. For example, “You just changed your profile photo. You refresh the page, and there’s your old photo again. What happened?”
- [ ] Follow that same example throughout the lesson. Let each consequence lead to the next decision. As the diagram changes, explain what the viewer can see, what improved for the user, and what the change cost.
- [ ] Ask viewers to predict the outcome before revealing the answer. Mark a short pause in the speaker notes.
- [ ] Read the narration aloud with the slides. Rewrite any line that sounds robotic, overly formal, or awkward to say. Preserve the technical meaning and check that the story flows across slide changes.
- [ ] Build curiosity within the lesson and resolve the opening problem by the end of the session. Finish with a visual recap.

## YouTube visual identity

- [ ] Show the title briefly during the opening story. Keep the greeting in the narration only. Mark chapter changes within the lesson with a short heading and a visual transition consistent with the course.
- [ ] Keep the channel’s typography, colors, icons, and animation style consistent across sessions.
- [ ] Use a consistent 16:9 thumbnail template with a short headline, a distinctive visual from the lesson, and strong contrast. Deliver a thumbnail file or preview video only when the user explicitly requests it.
- [ ] Follow the final slide rule for the end screen. Dedicate the entire frame to reviewing the current lesson.

## Shared infrastructure and quality checks

- [ ] Check `shared/components/` before creating a component. Keep reusable animations and diagrams there. Put lesson-specific components in `sessions/components/`.
- [ ] Use `layout: video` with the [video layout](shared/layouts/video.vue) and [shared styles](shared/styles/video.css). Centralize common settings in `shared/` and check how changes affect other sessions.
- [ ] Preview the session with `pnpm dev 009` and check the build with `pnpm build 009`. Replace `009` with the target session number. For recording, open the audience view with `?studio` and verify that the controls and cursor are hidden.
- [ ] Run automated browser checks on the initial frame and every click state. Check for overflow, overlap between text and diagrams, and content entering the subtitle area. Follow up with a visual review.
- [ ] Check readability at a mobile viewport size such as 640×360. When testing recordings, play back samples at 1920×1080 and 3840×2160 to check text clarity, motion, and timing.
- [ ] Remove temporary test files. Leave no incidental output, captured frames, videos, or temporary scripts in the project. Report only tests that actually ran.

## How to apply the narration guidance

The following sections expand the course rules above. Keep the exact opening, the original lesson content, the prediction and pause, and the recap-only ending. The sample lines illustrate choices a writer can make. Never paste them into every lesson or introduce their scenarios into an existing session without permission.

### 1. Think out loud

Let the viewer hear how Alireza arrives at a decision. Start with what the user wants, point to evidence on screen, and give the viewer a moment to draw a conclusion. Let the next decision follow from what just happened.

- Try the most obvious solution when it belongs in the lesson. Explain why a reasonable engineer might choose it, where it helps, and which constraint remains.
- Let curiosity, hesitation, a change of mind, or a small realization come from evidence. Preserve uncertainty when the system could behave in more than one way.
- Keep the reasoning technically sound. Distinguish an observed symptom from a suspected cause. If the graph shows latency alone, avoid claiming it proves the database is overloaded.
- Introduce the technical name once the viewer understands the job it does. Skip artificial suspense when a direct explanation works better.

**Example**

> This one server can’t keep up anymore.  
> What if we add a second one?
>
> [Pause for a moment.]
>
> Okay, now we’ve got two servers.  
> Which one gets the next request?
>
> That’s the decision a load balancer makes here.

### 2. Use conversational markers with a purpose

A small word can signal a change in thought. Try the line without it first. Keep it if the listener can hear why it belongs.

| Purpose | Possible wording |
| --- | --- |
| Pick up a thought or shift attention | “Okay, so…” / “Now…” |
| Consider an answer | “Well…” / “Think about it.” |
| Introduce a situation | “Let’s say…” |
| Revisit an assumption | “Wait a second.” / “Actually…” |
| Notice a constraint | “The thing is…” / “Here’s the problem.” |
| Check shared understanding | “Right?” / “So far, so good.” |
| Invite a prediction | “What happens if…” / “You can probably guess…” |
| Check an apparently attractive choice | “Sounds good, right?” |

Vary placement and frequency. Leave many lines and slide openings free of these expressions. Never script stutters, “um,” “uh,” false starts, or meaningless filler to manufacture spontaneity. A quiet beat often sounds better.

### 3. Use spoken sentence structure

- Use contractions and familiar verbs. Begin with “And,” “But,” “So,” or “Because” when the connection is clear.
- Allow a short reaction, a standalone phrase, or an incomplete sentence when the listener can easily supply the rest.
- Mix fragments with medium-length sentences and occasional longer thoughts. Avoid a string of dramatic one-word lines or a sequence of equally polished sentences.
- Listen for the subject and verb. If the listener has to remember three qualifications before learning what happened, move the action forward.

**Written version**

> The problem is that the database remains a single point of failure.

**Spoken version**

> And the database?  
> Still a single point of failure.

Use the shorter version only if the diagram already makes the dependency clear.

### 4. Talk to one curious developer

Treat the viewer as an intelligent colleague who may be new to this particular idea. Use “you” for their experience, “we” for shared decisions, and “I” for a justified judgment.

- Anticipate a plausible question, misunderstanding, or objection at the moment it arises. Acknowledge a reasonable alternative before explaining the choice.
- An example might be “Why don’t we just buy a bigger server? Honestly, with this setup, I’d try that first.”
- Avoid claiming to know what the viewer thinks. Give a direct explanation when a question would add little.
- Choose a meaningful prediction in every session. Show enough information for a guess, ask the question, add `[Pause for a moment.]`, then reveal the answer. Keep it before the recap. Avoid turning every step into a quiz.
- Stay with the main example. If a brief supporting analogy is already present or explicitly authorized, connect it back to the same person, goal, and decision immediately.

### 5. Format the notes for breathing and teleprompter use

Write each line so Alireza can glance at it, look back at the diagram, and finish the thought comfortably.

- Aim for roughly 4–12 words per speaking line when practical. Keep natural phrasing even when a line falls outside that range.
- Break a long sentence at a comfortable breath or shift in meaning. A line break can guide the eye without requiring a spoken pause.
- Keep names, technical expressions, verbs and their objects, numbers and units, and closely related words together. Avoid leaving a single connecting word at the bottom of the visible notes.
- Use blank lines between distinct thoughts. Keep the two required opening lines consecutive. Keep every cue on a separate line.
- Use line breaks supported by the project’s notes renderer. Check the actual presenter view for collapsed breaks, wrapping, cue visibility, and the need to scroll mid-thought.
- Write every word Alireza needs. Remove placeholders such as “explain the chart here” or “add a personal story.”

### 6. Guide the voice without overdirecting it

Let punctuation and wording carry most of the delivery. Add a cue only where a reader could easily miss the intended pace, emotion, or emphasis. Cues are silent. Only `[click]` advances a manual step.

| Cue | How to deliver it |
| --- | --- |
| `[Brief pause.]` | Let one thought settle before continuing. |
| `[Pause for a moment.]` | Give the viewer time to think or predict. |
| `[Slow down.]` | Ease into a calculation, consequence, or key distinction. |
| `[Curious.]` | Ask a genuine question with a light lift in tone. |
| `[Surprised.]` | Acknowledge an unexpected result with restraint. |
| `[With a smile.]` | Add warmth when the situation supports it. |
| `[More seriously.]` | Give a user-facing consequence the weight it deserves. |
| `[Let that sink in.]` | Leave space after an important result. |
| `[Emphasize.]` | Stress the next key phrase if bold alone is insufficient. |
| `[Back to normal pace.]` | Return to a relaxed speaking rhythm. |

Bold only the word or phrase that carries the contrast. Avoid stacking cues, exaggerated acting, or manufactured enthusiasm. Keep the recap and farewell free of extra stage business.

### 7. Remove predictable writing patterns

- Cut generic hooks, marketing claims, motivational language, and textbook introductions. Replace a stock transition with a specific observation about the example.
- Watch for “Let’s dive in,” “Let’s break it down,” “Here’s where things get interesting,” “Here’s the thing,” “This is where the magic happens,” “Let’s take a step back,” “Imagine a world where,” “Now, you might be wondering,” “That’s the beauty of,” and “And that changes everything.”
- Watch for repeated “It’s not X, it’s Y” constructions, perfectly balanced groups of three, dramatic reveals, or a predictable “Sounds simple, right?” before every complication.
- Check consecutive slides and, when available, nearby sessions for repeated sentence openings and transitions. Vary optional wording while keeping the required greeting, topic introduction, character names, and technical terminology consistent. Leave other sessions untouched.

### 8. Write English Alireza can say comfortably

Keep the IELTS Band 7 target. Use familiar B2–C1 vocabulary as a practical guide for a fluent Persian-speaking presenter. Let Alireza’s actual pronunciation and rehearsal guide difficult wording.

- Prefer everyday verbs, short clauses, and direct word order. Avoid obscure idioms, regional slang, and references that require local cultural knowledge.
- Listen for tongue twisters, dense consonant clusters, and several long technical terms in a row. Keep essential terminology and simplify the words around it.
- When two lines mean the same thing, choose the one that is easier to pronounce in a single comfortable breath.
- Keep precise notation on screen. Write numbers, abbreviations, units, and equations in the notes as Alireza should say them. Preserve precision, scale, and meaning. Choose a consistent spoken form for recurring terms.

| On screen | Spoken in the notes |
| --- | --- |
| `99.99%` | ninety-nine point nine nine percent |
| `10,000 RPS` | ten thousand requests per second |
| `250 ms` | two hundred and fifty milliseconds |
| `3×` | three times |
| `1.5 GB` | one point five gigabytes |
| `O(n)` | big O of n |

For example, “Now we’ve got servers in different parts of the world. And keeping the data consistent across all of them gets a lot harder” is easier to say than a long sentence about geographically dispersed infrastructure.

### 9. Speak directly to the visuals

- Look at the diagram with the viewer. Use “this server,” “right here,” “over here,” or “look what happens” only when the current frame makes the reference unambiguous.
- Guide the eye with a highlight, movement, or spotlight. The viewer must be able to follow without seeing the cursor.
- Sometimes introduce a change before a click. Other times, let the change happen, allow time to see it, then react. Never give away a prediction before the pause.
- Let the animation show movement. Use the narration to explain why it matters, what improved, and what it cost. Avoid reading labels or describing every arrow.
- Check that the same explanation works when motion is reduced.

### 10. Carry one conversation across slides

Read the notes in sequence with slide numbers and headings hidden. Preserve the thread of the explanation across every transition, including chapter changes.

- Let a question, consequence, or observation lead into the next frame. A thought can continue across slides if the transition leaves enough time to follow it.
- Skip separate introductions and conclusions for individual slides. Avoid announcing navigation or describing the presentation structure.
- After the two fixed opening lines, vary how the story begins. By the last slide, resolve the question and leave the viewer with a complete answer.

| Frame | Example of continuous narration |
| --- | --- |
| A server reaches its upgrade limit | “Eventually, we’re going to run out of upgrades.” |
| A second server appears | “So what if we just add another machine?” |
| A request arrives | “Okay, but which one gets the next request?” |

### 11. Define and maintain Alireza’s voice

Picture an experienced software engineer explaining a system to one curious developer at a whiteboard. Alireza is relaxed, friendly, patient, and technically confident. He enjoys finding out why systems fail and cares about what the failure means for the person using the product.

He can express a practical preference and explain the assumptions behind it. He acknowledges trade-offs, uncertainty, and unnecessary complexity. A small, relevant joke is welcome when it feels natural. Never invent work experience, personal stories, credentials, or opinions to create personality.

Avoid the tone of a formal lecture, corporate pitch, documentary voice-over, or motivational speech. Ordinary engineering decisions deserve calm explanations.

**Voice references**

When available, read these project resources before drafting or editing narration.

| Suggested location | Use |
| --- | --- |
| `shared/voice/speaking-style.md` | Alireza’s preferred vocabulary, rhythm, register, and phrasing |
| `shared/voice/reference-transcripts.md` | Short transcripts of real, unscripted English explanations by Alireza |
| `shared/voice/pronunciation.md` | Preferred pronunciations of names, acronyms, units, and technical terms |

To build a reference, record a few minutes of Alireza explaining a familiar technical idea without a script. Transcribe it and retain the natural phrasing, pauses, and reasoning. Use the samples for style only. Leave out accidental mistakes, verbal tics, unrelated content, and private details. If references are unavailable, use the persona above and avoid claiming a verified voice match. Creating shared resources is a separate task unless requested.

### 12. Plan pace and recording

Use 125–135 spoken words per minute for the initial estimate. The ranges below are rehearsal suggestions. Let the speaker’s comfortable pace and the viewer’s reading time determine the final timing.

| Passage | Suggested words per minute |
| --- | ---: |
| Opening story | 130–145 |
| Everyday explanation | 125–135 |
| Difficult concept | 105–120 |
| Calculation | 95–115 |
| Failure unfolding on screen | 120–140 |
| Key takeaway | 100–115 |
| Recap | 115–130 |

Count spoken words only, including the farewell. Exclude cue text, slide headings, and markup. Divide the spoken word count by the chosen rate to estimate minutes, then add silent pauses and any time spent waiting for visuals. Count overlapping speech and motion only once. If a passage feels rushed, trim redundant wording while preserving every required idea.

**During recording**

- Record one to three sentences at a time if it helps. A whole slide can take several takes. Match energy, microphone distance, and pace across edits.
- Picture a colleague sitting beside you. Take a moment to understand the thought before saying the line.
- Glance at the actual diagram as you explain it. When asking a question, genuinely consider the answer during the pause.
- Let your voice change with the situation. Smile where warmth fits. Avoid a fixed newsreader cadence or a dramatic finish to every line.
- Keep useful silence and natural breaths in the edit. Listen across cuts for abrupt changes, lost thinking time, or clicks that arrive too early.

### 13. Worked example for scalability

The following teaching sample uses illustrative figures. It demonstrates phrasing, timing, and cue placement. Use the actual session’s approved facts and click states in production.

**A polished but distant draft**

> Hi, I’m Alireza.  
> Today, I want to talk about scalability.  
> Imagine you’ve built a successful online store. Initially, your application receives only a few hundred requests per second, and everything works perfectly. However, as your business grows, the number of users increases significantly. Eventually, your server becomes overwhelmed and starts responding slowly. This is where scalability becomes important. Scalability is the ability of a system to handle increasing workloads by adding more resources.

**A conversational opening for the same topic**

The first frame shows a store, one application server, and one database. The three clicks reveal the shared link, the traffic graph, and the page load time. Keep the numbers visibly marked as illustrative. The example uses explicit line breaks inside a Slidev speaker comment. Verify the rendering in the target project.

```html
<!--
Hi, I’m Alireza.<br>
Today, I want to talk about scalability.<br>
You run a small online store.<br>
A customer taps on a pair of shoes,<br>
and the product page opens almost immediately.<br>
<br>
You’ve got one server and one database.<br>
So far, that’s been plenty.<br>
<br>
[click]<br>
Then one morning, someone with two million followers<br>
shares a link to those shoes.<br>
<br>
[With a smile.]<br>
That’s great news for you.<br>
[Brief pause.]<br>
At least, you’d think so.<br>
<br>
[click]<br>
Look at the requests coming in.<br>
A hundred a second.<br>
Now five hundred.<br>
Now a thousand.<br>
<br>
What do you think happens<br>
when the next customer taps on those shoes?<br>
[Pause for a moment.]<br>
<br>
[click]<br>
[Slow down.]<br>
**Eight seconds.**<br>
Just to open the product page.<br>
<br>
Would you wait that long?<br>
I probably wouldn’t.<br>
<br>
[Back to normal pace.]<br>
I’d start by checking what’s slowing us down.<br>
If we’re running out of CPU,<br>
a bigger server might buy us some time.<br>
<br>
But how many times can we do that?<br>
<br>
That’s the question behind **scalability** here.<br>
As more people visit the store,<br>
how do we keep that page opening quickly?
-->
```

**Example of closing the loop**

Suppose the lesson has already established that the application server was CPU-bound, demonstrated distributing requests across two servers, and verified faster page loads under the same load. A recap can show the original and revised paths side by side, with the observed page load times. Use only results the lesson established.

```html
<!--
Remember that customer waiting eight seconds for the shoes?<br>
One server was doing all the work.<br>
Once we split the requests across two servers,<br>
the page opened quickly again at the same traffic level.<br>
We paid for another server to make that happen.<br>
<br>
Take care!
-->
```

Keep the comparison visible through the farewell. No extra click, title card, or end slide follows.

## Mandatory narration review

Complete the following six passes on the requested session before finalizing it. Repeat affected checks after edits. Keep the original visual, build, browser, and recording checks above.

### Pass 1 — Technical accuracy

- [ ] Compare the draft with the original session. Preserve the topics, examples, assumptions, units, causal relationships, trade-offs, and takeaways.
- [ ] Check that simplification has preserved technical precision. Distinguish observed results, illustrative figures, and conditional predictions.

### Pass 2 — Conversational rewrite

- [ ] Replace formal, robotic, or overly rehearsed lines with words Alireza would use with a colleague.
- [ ] Remove stock transitions, repetitive questions, decorative filler, and predictable patterns. Let the viewer hear the reasoning.
- [ ] Check that reactions and personal judgments fit the evidence and the speaker’s voice.

### Pass 3 — Pronunciation and breathing

- [ ] Read difficult passages aloud. Resolve awkward sound combinations, overloaded sentences, and unnatural breathing points.
- [ ] Check the spoken forms of numbers, equations, names, units, and acronyms. Verify that cues and line breaks are legible in presenter view.

### Pass 4 — Continuous narration

- [ ] Read all notes together as one conversation. Check the first two lines exactly, the story’s continuity, and the consistency of Alireza’s voice.
- [ ] Remove repeated slide introductions and conclusions. Confirm that the opening problem is resolved and each transition follows naturally.

### Pass 5 — Visual synchronization

- [ ] Walk through the initial frame and every step. Match each visual reference, pause, click, and animation to the spoken line. Give each thought time to finish.
- [ ] Confirm the prediction comes before the reveal. Check the last slide separately in every state, then check its notes independently for the recap and one short farewell.

### Pass 6 — The word-for-word test

For every speaking unit, ask **“Would a real engineer naturally say this exact sentence while explaining the topic to a colleague?”**

- [ ] Rewrite any line that fails. Rehearse the full script with the slides at a comfortable pace, including silences and visual changes.
- [ ] Check that Alireza can deliver every line without improvisation, paraphrasing, guessing a pronunciation, or correcting the text mid-sentence.
- [ ] Report only work actually completed. Label a text-only review as such. If a spoken rehearsal, playback, or other check remains outstanding, identify it explicitly. Never claim that a silent review verified live delivery.
