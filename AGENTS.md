# Slide guidelines for System Design Fundamentals

## Most important rule — make a word-for-word read sound spontaneous

**Even if I read every word of the script, the viewer should feel like I’m explaining it to them off the cuff.**

Write the complete narration in Alireza’s voice, as if he’s explaining the idea to one person. Keep that voice consistent across the course. If a line needs improvisation to sound natural, rewrite it before recording.

Apply these rules when creating or editing any of the 159 Slidev sessions. Change only the sessions the user requests.

## Preserve session content

**Do not change a session’s content unless the user explicitly requests a content change.** When editing slides or narration, preserve the topics, examples, technical meaning, and takeaways.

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
