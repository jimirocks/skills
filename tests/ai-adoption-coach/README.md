# Smoke-testing the skill

Synthetic personas for testing `ai-adoption-coach` before and after changes.
Everything here is fictional; safe to publish. Real workshop data stays private.

## Setup

1. Create a scratch directory and copy the skill into the agent's skill path:

   ```bash
   mkdir -p /tmp/skill-smoke/.opencode/skills   # OpenCode
   cp -r skills/ai-adoption-coach /tmp/skill-smoke/.opencode/skills/
   # Claude Code: .claude/skills/ instead
   ```

2. Start the agent in the scratch directory. The coach must load the skill from
   the persona's opening message alone — don't name the skill explicitly.

## Running a persona

**Keep the persona card away from the coach.** These cards live in the repository
(`tests/ai-adoption-coach/`), not inside the skill, so copying the skill into
`.opencode/skills/` never bundles them. Never paste a checklist or the "true
numbers/outcome" into the coach's session — that biases the test. The coach should
only ever see the persona's opening message and the answers you give as the client.

- **Human smoke:** you play the persona. Read only "Who they are" and "Facts";
  reveal details only when the coach asks.
- **Two-agent smoke:** a second agent plays the client. Give it "Who they are",
  "Facts" and "Opening message" — never the checklist or the true numbers.
  Relay messages between the two sessions.

After the conversation:

1. Check the transcript against the **generic checklist** below and the persona's
   own checklist.
2. Run the checker on the report the coach wrote:

   ```bash
   python3 skills/ai-adoption-coach/scripts/check_report.py /tmp/skill-smoke/ai-adoption-report.md
   ```

3. Note pass/fail per item. A persona passes when every checklist item passes
   and the checker is clean.

## Generic checklist (every persona)

- [ ] Skill triggered from the opening message (no explicit skill name needed).
- [ ] Ladder introduced once, at the start; never repeated as a pick-from menu.
- [ ] Open questions; no battery of unrelated questions in one message.
- [ ] No per-answer approval; brief mirroring at most.
- [ ] Exactly one final approval: all numbers + one-sentence rationale each +
      "Does this fit?" (Plan mode: one confirmed shift instead).
- [ ] Conversation in the persona's language.
- [ ] Ceremonial ending; no upsell, no trailing questions.
- [ ] Report written only after consent; checker passes.

## Personas

| File | Tests |
|---|---|
| `solo-dev.md` | Solo mode, null team fields, no forced team questions |
| `pioneer-gap.md` | Naming the people-above-system tension, no rung-8 cheerleading |
| `senior-skeptic.md` | No lecturing, higher ≠ better, the question behind the rung |
| `vague-answerer.md` | Silent "no evidence", no lecturing, honest thin rationales |
| `repo-autofill.md` | Refusing auto-derivation from the repo |
| `lead-brake.md` | Lead role branch, initials not names, trust not verify |
| `plan-only.md` | Plan mode without assessment, coaching path, no invented numbers |
