# The report artifact

One file, `ai-adoption-report.md`, written in the working directory after the person
approves the summary. It replaces any server-side storage: numbers, evidence, notes,
mindmap, and — later — the plan.

**Language rule:** frontmatter keys, section headings, table row labels and bold keys
are structural — keep them English. All values and prose are in the conversation language.

## Frontmatter

```yaml
---
mode: team        # team | solo | plan-only
self: 5           # ladder 1–8; the person themselves
furthest: 7       # ladder 1–8; teammate furthest ahead (null when solo)
beginner: 2       # ladder 1–8; teammate just starting (null when solo)
system: 2         # system axis 1–4 (solo: their own setup)
activity: 3       # activity 1–5 (null when solo)
plan: false       # true once the Plan section is filled
---
```

- `solo`: `furthest`, `beginner`, `activity` are `null`; their Evidence bullets and
  Numbers rows are omitted.
- `plan-only` (person came straight for a plan, no assessment): all five numbers
  `null`, `plan: true`; Numbers, Evidence and Mindmap sections are omitted.

## Template

````markdown
# AI adoption report — <nickname or name>

<date · team/context · role — one line>

## Numbers

| Question | Level | Why it fits |
|---|---|---|
| You | 5/8 | <one sentence> |
| Furthest teammate (<initials, role>) | 7/8 | <one sentence> |
| Starting out (<initials or role>) | 2/8 | <one sentence> |
| System | 2/4 | <one sentence> |
| Activity | 3/5 | <one sentence> |

## Evidence

- **You:** <concrete example — what they did last week>
- **Furthest:** <what the colleague does, how observed — or "no evidence">
- **Starting out:** <what they do or don't do — or "no evidence">
- **System:** <AGENTS.md? CI checks? shared configs? — or "no evidence">
- **Activity:** <how the estimate is observed — or "no evidence">

## Notes

- **Role:** <their role, written in the conversation language>
- **Brake:** <lead branch: who/what holds adoption back, what they do>
- **Question in the air:** <lead branch: the unanswered team question>
- **Harness:** <developer branch: rules, tests, context>
- **AI standard:** <developer branch: process steps where AI is the default>

## Mindmap

```mermaid
mindmap
  root((Team))
    Ladder
      You 5
      JP 7
      Novice 2
    System
      Agreement
    Activity
      40 to 60 percent
    Evidence
      CLI refactor last week
```

## Plan

- **Shift:** from <where> → to <where>; behind it: <question or gap>; response: <conversation | system>
- **First step (14 days):** When <situation X>, I'll <concrete action Y>.
- **Milestone (3 months):** <what I will see or hear>
````

Rules for the sections:

- **Numbers** — every row's level matches the frontmatter; the rationale is one
  sentence, even when evidence is thin ("estimate from the story, no concrete example").
- **Evidence** — one bullet per answered question. "no evidence" is a legitimate,
  explicit value; an empty bullet is not.
- **Notes** — keep only the keys that fit the role; delete the rest.
- **Mindmap** — simple Mermaid `mindmap` syntax: short node texts in the conversation
  language, no parentheses or quotes in nodes (the `root((…))` shape is the only
  exception). Branches: Ladder (people), System, Activity, Evidence. In Plan mode add
  Shift and First step.
- **Plan** — only after Plan mode; set `plan: true`. The first step keeps the
  "When X, I'll Y" shape (Czech: "Když X, udělám Y") — in the person's own words.

## Filled example (short)

````markdown
---
mode: team
self: 4
furthest: 7
beginner: 2
system: 2
activity: 3
plan: false
---

# AI adoption report — Pavel

2026-12-10 · backend team, 9 people · developer

## Numbers

| Question | Level | Why it fits |
|---|---|---|
| You | 4/8 | Watches the agent's actions, reads maybe half the diffs. |
| Furthest teammate (JP, senior) | 7/8 | Runs 10+ agents by hand, complains about context juggling. |
| Starting out (new junior) | 2/8 | Agent in IDE, approves every change, unsure what to allow. |
| System | 2/4 | AGENTS.md exists, AI-code review rule written; nothing in CI. |
| Activity | 3/5 | Estimate from standups: about half the team uses agents daily. |

## Evidence

- **You:** Last week's refactor of the billing module — briefed the agent, watched it work, skimmed diffs.
- **Furthest:** JP shows his agent fleet in standups; observed directly.
- **Starting out:** The junior asks for permission on every edit; seen in PR comments.
- **System:** AGENTS.md in the repo root (seen with permission); no CI checks found.
- **Activity:** Standup round + PR authorship, rough count.

## Notes

- **Role:** developer
- **Harness:** AGENTS.md, unit tests required, context pasted manually per task.
- **AI standard:** Boilerplate and test writing; design and review still human-first.

## Mindmap

```mermaid
mindmap
  root((Backend team))
    Ladder
      Pavel 4
      JP 7
      Junior 2
    System
      Agreement
    Activity
      About half
    Evidence
      Billing refactor
```
````
