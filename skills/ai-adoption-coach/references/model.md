# The model

Three dimensions, heterogeneous scales. Never hardcode a range from memory — use this file.
The labels below are behavior anchors, not a menu to show the person.

## Ladder (1–8) — where a person stands

How the person works with coding agents. Observable from the outside; map it from
what they tell you, not from tools they own.

| Rung | Label | What it looks like |
|---|---|---|
| 1 | No AI | Writes code without AI, or only tried it once. |
| 2 | Agent in the IDE, approving every change | Coding agent with permissions on; every edit gets a yes/no. |
| 3 | YOLO mode | Stopped confirming each step; trust is going up. |
| 4 | Watching the agent, not every diff | Follows what the agent does; lets more through, reads fewer diffs. |
| 5 | Agent-first | The task starts with the agent, not with the person. The inversion point. |
| 6 | Several agents in parallel | Multiplexes a handful of agents at once. |
| 7 | 10+ agents by hand | Coordinates a small fleet manually; context-juggling hurts. |
| 8 | Building my own orchestrator | Wires up software to coordinate the agents (or adopts one deliberately). |

**From rung 6 up, AI stops being an individual sport — it becomes a team thing.**
A lone wolf on 8 is not team adoption.

### Telling adjacent rungs apart (for your mapping, not for the person)

- 2 vs 3: do they still confirm every change, or did they turn confirmations off?
- 3 vs 4: do they read the diffs, or watch the agent's actions and conversation?
- 4 vs 5: who starts the task — the person typing, or the agent being briefed?
- 5 vs 6: one agent at a time, or several in parallel?
- 7 vs 8: coordination by hand and pain, or a built/adopted orchestrator?

## The question behind each rung (CBAM)

What holds the person is invisible; only conversation finds it. The Concerns-Based
Adoption Model (Hall & Hord) says people move through stages of concern. Hung on the
rungs, roughly:

| Rung | The question they are asking | Concern stage |
|---|---|---|
| 1 | "Why should I care? What's going on?" | information |
| 2 | "What will this do to me?" | personal |
| 3 | "Is this worth it for me?" | personal → management |
| 4 | "How do I keep up? What do I watch out for?" | management |
| 5 | "Is this actually helping?" | impact |
| 6 | "How do we align this with the others?" | collaboration |
| 7 | "How do I coordinate this better?" | collaboration → refocusing |
| 8 | "What should be rebuilt completely differently?" | refocusing |

Use it to steer the conversation, not to label the person out loud. Adoption stalls
when we answer a question the person is not asking. **Don't worry about the rung;
worry about the question the person is asking.**

## System axis (1–4) — what the ladder leans on

The team as a whole. Not a rung: a junior cannot climb "team rungs" alone.

| Level | Label | Markers |
|---|---|---|
| 1 | Accident | Licenses arrived by email; everyone experiments alone. |
| 2 | Agreement | Written rules: what may go into AI, how AI code is reviewed, AGENTS.md. |
| 3 | System | Shared harness: agent configs and skills, checks in CI, curated context. |
| 4 | Factory | Agentic platform as the default; impact is measured and tuned. |

Evidence to look for (with permission): AGENTS.md / CLAUDE.md, CI checks on AI code,
shared agent configs and skills, review conventions, onboarding for the tools. When
inspecting a repository, ignore the user's local untracked `.opencode/` or `.claude/`
session folder and look at tracked project files (`git ls-files`) — but remember the
human's account remains the primary source; repo inspection supplements what they tell
you and never overrides shared setups or CI jobs they confirm exist.

## Activity (1–5) — how far adoption reaches

Share of the team that **actually** uses agents in real work — not licenses issued.

| Level | Share |
|---|---|
| 1 | up to 20 % |
| 2 | 20–40 % |
| 3 | 40–60 % |
| 4 | 60–80 % |
| 5 | over 80 % |

An estimate from standups, PRs and conversations is fine; ask how they observe it.

## Diagnostics — name tensions, don't prescribe

- **People above the system** → vibe coding without guardrails. The rungs outrun the rules.
- **System above the people** → an unused platform. The harness waits for its users.
- **The leader's job:** keep the system one step ahead of the people — not five, not zero.
- **Higher rung ≠ better rung.** Where someone belongs is their decision.
- A shift aimed at a rung the system cannot support yet is a tension worth one sentence:
  "The shift aims at rung 4, but the system sits at Accident — system first?"
  Then leave the decision to the person.
