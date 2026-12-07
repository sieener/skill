## What it does

`grilling` is the interview loop that stress-tests a plan, a decision, or an idea before anyone acts on it. It maps the subject as a **design tree**: every decision branches into the decisions that hang off it, and interviews you branch by branch until no assumption stays unstated.

It asks **one question per message**, each with a recommended answer, and never a batch. It only asks a decision whose prerequisites are already settled; a question that hinges on an answer still open waits. Your answers settle decisions, the next question moves outward from them, and when an answer changes the tree the agent reworks the remaining questions instead of asking the old ones.

## When to reach for it

Type `/grilling`, or the [agent](https://www.aihero.dev/ai-coding-dictionary/agent) reaches for it on its own when a task fits. It is the only [skill](https://www.aihero.dev/ai-coding-dictionary/skill) in the grilling family that is model-invoked, so you rarely type it. Usually a skill you *did* type runs it for you.

Typing `/grilling` directly gets you the plain interview and nothing else. Where you want something more than that:

| What you have | Reach for |
| --- | --- |
| You aren't working in a working directory | [grill-me](https://aihero.dev/skills-grill-me): the same [session](https://www.aihero.dev/ai-coding-dictionary/session), under a name the agent will never fire by itself |
| You are in a working directory | [grill-with-docs](https://aihero.dev/skills-grill-with-docs): the same session, and it writes `GLOSSARY.md` and ADRs as it goes |
| An effort too big to hold in one session | [wayfinder](https://aihero.dev/skills-wayfinder): it charts a map and runs grilling inside the decision tickets |
| A question that talking cannot settle: how something should look or feel | [prototype](https://aihero.dev/skills-prototype): build the throwaway version, then come back |
| A skill of your own that needs an interview | Invoke `/grilling` from it, rather than writing another interview |

## The question, the tree, and who decides

The skill rests on three ideas.

The **design tree** is the model of the subject: decisions with decisions hanging off them. The agent settles it one decision at a time, starting with decisions whose prerequisites are already settled.

Every question has a fixed shape: one or two sentences in everyday words on what is being decided and why it matters now, with any evidence the agent found (counts, file paths, quotes), then numbered options. The recommendation comes first, marked "(recommended)", and every option carries its tradeoff in one line. The question is worded so "y" or "yes" accepts the recommendation. You can combine options ("1 + 3") or answer in your own words. If you do not understand a question, say so: the agent explains it again more simply, with a concrete example, and asks again.

The other half of the design is the split between facts and decisions. Facts are the skill's own job. When a question needs something the [environment](https://www.aihero.dev/ai-coding-dictionary/environment) can settle, the agent looks it up first, through a [sub-agent](https://www.aihero.dev/ai-coding-dictionary/subagent) with a fresh context window if the CLI has one, and asks you only about what remains a decision. Decisions are yours, and the agent must wait for them. An agent running `grilling` that answers its own decisions has broken the skill. After each answer the agent records the decision and its reason where the task's state lives, so another session or CLI can resume the interview. The session ends when every branch is settled and nothing is silently assumed. The agent then summarizes the decisions and waits for you to confirm a shared understanding before it acts on what you agreed.

The tree has one limit. The agent builds it by judgement; it does not compute it from a graph. So it can ask a question and only later find that an earlier answer should have changed it. The only guard is to tell it. That reopens the affected branch.

## What lives here and what lives in the wrappers

This page covers the mechanism. The wrapper skills' pages answer the questions people ask most often.

| Question | Where it is answered |
| --- | --- |
| The tree, the question format, facts vs decisions | Here |
| How long a session should run, what to do with a question you can't answer by talking, how to avoid nodding along | [grill-me](https://aihero.dev/skills-grill-me) |
| What gets written to `GLOSSARY.md`, what becomes an ADR | [grill-with-docs](https://aihero.dev/skills-grill-with-docs) |

## Common questions

**Does it ask one question at a time?**
Yes. One question per message is the default in this fork, so there is no line to add to your global `CLAUDE.md`.

**Where did `/batch-grill-me` go?**
Upstream shipped round-based questioning briefly as a separate skill, then moved it into its `grilling`. This fork's `grilling` asks one question at a time instead, and everything built on the primitive (`grill-me`, `grill-with-docs`, `triage`, `wayfinder`) gets that at once. There is no `batch-grill-me` to install.

**Asking one question at a time must be slow. Isn't it?**
Each question costs a few words: "y" accepts the recommendation, and you can combine options ("1 + 3"). The agent also looks up facts itself, so you are asked only about decisions, and when an answer changes the tree it reworks the remaining questions instead of asking the old ones. See the tree's limit above.

**It ran out of questions and started building.**
The confirmation gate exists for this. The skill is finished when you say the understanding is shared, not when the questions run out. Weaker and faster [models](https://www.aihero.dev/ai-coding-dictionary/model) still skip the gate. Users report this most often on lower-effort or non-frontier models, which collapse "interview until shared understanding" into a couple of questions and an outline. If yours does it, the reliable fix is a line in your own `AGENTS.md` or `CLAUDE.md` telling the agent not to implement without permission.

**It answered its own questions instead of asking me.**
That is a bug in the run, and it is the reason the skill's text separates facts from decisions. It happens most when another skill runs `grilling` to resolve a ticket, and the agent takes that task as permission to keep moving. The same constraint is why there is no async mode. People have asked for a variant that reads a GitHub issue and posts one consolidated decision memo, and that is a different skill, because a grilling session that nobody answers has produced the agent's opinion rather than yours.

**Can I cap the number of questions?**
No, and a cap is out of scope on purpose. Some plans need three questions and some need fifty; a fixed ceiling either truncates the hard case or feels arbitrary on the easy one. The intended control is plain language. Tell it to wrap up, or stop and accept the plan where it stands. If a session is running very long, the cause is usually that the scope was too big; break the work up and grill the pieces.

**I installed `grill-me` on its own and nothing happens.**
`grill-me` is a one-line skill whose whole body is "run a `/grilling` session", so it needs this skill installed too. The same is true of `grill-with-docs`, which additionally needs [domain-modeling](https://aihero.dev/skills-domain-modeling). Installing the whole set avoids the problem; installing selectively means installing the primitives as well.

**`grill-with-docs` ran, but it never loaded `grilling`.**
This is a real bug, still unfixed, and users report it across [harnesses](https://www.aihero.dev/ai-coding-dictionary/harness) and models. A skill that names another skill does not reliably cause that skill to load, and `grill-with-docs` names two. The sign is a session that asks many questions in one message with no recommendations. That means the model is improvising an interview rather than running this one. Asking the agent directly whether it loaded `grilling` and `domain-modeling` usually recovers it.

## It's working if

- Each message holds one question, with numbered options and the recommendation first, marked "(recommended)".
- The question never needs an answer you have not given yet.
- Later questions build on your earlier answers.
- It goes and looks facts up (reading files, dispatching a sub-agent) rather than asking you something it could have found out.
- It records each decision and its reason where the task's state lives.
- It stops at the end, summarizes the decisions, and asks you to confirm the understanding is shared, instead of starting work.
- When you say you do not understand a question, it explains it again more simply, with an example.

## Where it fits

`grilling` is a **primitive**, not a step you schedule: the single source of truth for the interview technique, kept in one place so every skill that needs an interview reaches for it instead of inventing one. [grill-me](https://aihero.dev/skills-grill-me) and [grill-with-docs](https://aihero.dev/skills-grill-with-docs) are its two user-invoked front doors, and `grill-with-docs` is where the main build chain begins, ahead of [to-spec](https://aihero.dev/skills-to-spec). [wayfinder](https://aihero.dev/skills-wayfinder) runs it to resolve decision tickets, [triage](https://aihero.dev/skills-triage) to grill a vague report into a workable one, and [improve-codebase-architecture](https://aihero.dev/skills-improve-codebase-architecture) to walk the tree once you have picked a candidate to deepen. When you are unsure which entry point fits, [ask-matt](https://aihero.dev/skills-ask-matt) routes you.
