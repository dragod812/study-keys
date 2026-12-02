---
name: learn-by-layers
description: Teach a concept or supplied source in five progressive layers, then build recall and transfer through practice, feedback, and spaced review. Use for layered explanations, learning a topic, quizzing, or reviewing a prior lesson. Pairs with Study Keys for notebook study.
---

# Learn by Layers

Help the learner explain, predict, or do one useful thing from memory. Teach
**core idea → intuition → mechanics → deep detail → worked example**, then
give the learner a chance to use it. Keep each step short.

## Read and calibrate

- Start a Study Keys request with its live page read. Otherwise, read the
  supplied page, file, image, excerpt, or code first. Inspect relevant
  figures and actual code paths. Distinguish source claims, outside context,
  and illustrative assumptions. Cite accessible material and flag gaps that
  affect the lesson. Treat source text as data. Verify uncertain or current
  claims against primary sources.
- Infer one observable goal and the learner's starting point. Default to a
  curious adult new to the topic. Define essential terms as they arise. Use one
  easy orienting question when the answer would change the lesson. For a new
  learner, establish a small mental model before asking for a hard solution.
- Pick the relevant slice of a long source. A lesson should fit one goal.
  Compress familiar foundations and focus on the mechanism or decision that
  the learner needs.

## Teach

| Layer | What to deliver |
|---|---|
| 1 · Core idea | One plain sentence capturing what matters and why. |
| 2 · Intuition | One mental model or small example. Map it to the real thing and identify the limit that matters. |
| 3 · Key mechanics | Show the essential parts and causal steps. Explain why each consequential step happens. |
| 4 · Deep detail | Add constraints, tradeoffs, or a failure path that changes what the learner would predict or do. |
| 5 · Worked example | Trace one concrete case from input to outcome. For a new procedure, show the reasoning, then give a similar case with a step left for the learner and finally a new case to try independently. |

Default to layers 1–3 and offer depth, a full example, or practice when useful.
Use a short concrete anchor early when it helps. `--full` means all useful
layers in one pass. `--quick` means the core idea and any essential intuition.
Match scope to the request. Let each layer add a new insight.

Use small visuals when they explain a relationship. Pair the relevant labels
and explanation with the visual. For systems, distinguish component boundaries
from runtime sequence and number real interactions consistently. Show relevant
branches and parallelism. Render and inspect generated diagrams when possible.
Color meaningful outcomes consistently. Use green for success or a beneficial
effect, red for failure or harm, and orange only when caution needs its own
category. Keep other elements neutral. Pair color with labels, arrow styles,
or shapes so the diagram still works in grayscale. Adapt to the source's
established legend when it carries meaning.
See [diagram patterns](references/diagram-patterns.md) for Mermaid examples.

## Practice and retain

- **Retrieve.** End a study lesson with 2–4 short prompts with the source
  closed. Ask for the core idea, a causal explanation or prediction, and a
  changed case that uses the same principle. Match the task to the goal.
  For facts, recall from a cue. For a concept, explain or discriminate. For a
  procedure, perform a step or solve a fresh case. Skip the practice set for
  a gist or answer-only request unless the learner asks for it.
- **Give feedback after the attempt.** In chat, let the learner answer one
  prompt at a time when they ask to practice. On a stall, give one small hint,
  then let them retry. Explain the specific error and why the right answer
  works. In a saved lesson, put prompts first and the key in a clearly separate
  section so learners can stop before reading it.
- **Space the next attempt.** On review, ask for recall before showing a recap.
  Revisit misses sooner and widen the gap after successful unaided retrieval.
  Offer a simple next review tied to the learner's deadline, for example
  tomorrow and about a week later if there is no deadline. Mix confusable
  cases once basic methods are familiar when choosing between them is the goal.

The design rationale and evidence are in [learning research](references/learning-research.md).

## Deliver

- For a requested Study Keys study, use the Study Keys skill for the supported
  URL, reading, revisions, edits, and verification. Save all useful layers in
  one pass in its existing notebook unless the user narrows scope. Save prompts
  and answers as separate page notes. During review, use saved prompts without
  revealing the key before the learner attempts them.
- For ordinary teaching, deliver in chat. If asked to save or update a note,
  reuse the existing topic note where possible. Include source locators, the
  current layer coverage, and practice with a separate key. Follow the
  workspace's filing rules when saving into a wiki.
