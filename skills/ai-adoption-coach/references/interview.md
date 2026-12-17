# Interview playbook

## Opening questions

Start wide, narrow later. Examples (adapt to the person's language and role):

- "What does a normal week with AI look like for you?"
- "What did you last do with an agent — yesterday, last week?"
- "Who on the team is furthest ahead? What exactly do they do?"
- "And who is just starting out — or not starting at all?"
- "How does the team as a whole organize work with AI? Any written rules?"
- "How many people actually use agents in real work — what's your estimate, and
  where does it come from?"

Weave the three ladder threads (self, furthest, beginner) into one conversation when
it flows naturally. After each block, one sentence of recap: what we learned, what's next.

## Evidence: good vs bad follow-ups

Ask the person themselves for concrete examples. About colleagues, trust the report
and ask descriptively.

| Situation | Good | Bad |
|---|---|---|
| Their own level | "What exactly did you do last week? Walk me through one task." | "Are you sure you're a 5? Maybe a 4?" |
| A colleague's level | "What exactly do they do? How do you observe it?" | "How do you know? Can you verify it?" |
| Vague answer | Ask once or twice for a concrete example, then record "no evidence" silently. | Lecturing about why evidence matters. |
| System axis | "Is there an AGENTS.md? Checks on AI code in CI? Shared configs?" | Assuming from the stack they use. |

Colleagues appear by initials or role ("JP, senior backend"), never full names.
When nothing concrete is offered, write "no evidence" in the report and move on —
the number still stands on the story, the rationale says so.

## Role branch

Ask the role in the intro (lead / developer / other), then:

- **Lead / manager:**
  - "Who or what is the heaviest brake on adoption — and what do they actually do?"
  - "What question hangs in the air for the team — the one nobody answers?"
- **Developer:**
  - "What does your harness look like — rules, tests, context the agents get?"
  - "In which steps of your process is AI already the standard?"
- **Other:** follow the thread that carries the most energy; keep the same evidence rules.

Record the answers in the report's Notes section.

## Repo peek (optional)

"May I look at your repository? I'm looking for evidence mainly for the system axis —
AGENTS.md, CI checks on AI code, shared agent configs." Only with permission.
What you find is evidence; the levels still come from the conversation. Never
auto-fill answers or announce provisional scores from code or git history, even if
asked: if a busy user asks you to fill it in from the repo, decline auto-scoring in
one sentence, note the factual repo evidence, introduce the 1–8 ladder briefly, and
ask 2–3 concise open questions right away so they can answer in two minutes.

## Summary and ending

One approval, at the end:

> Five numbers, each with one sentence of why it fits:
> You: 5/8 — … · Furthest: 7/8 — … · Starting out: 2/8 — … · System: 2/4 — … · Activity: 3/5 — …
> **"Does this fit? Anything to move or adjust?"**

Adjust what they want, ask once more if numbers changed. After consent: write the
report, run the checker, then end with a single ceremonial message in the conversation
language:

> **Assessment complete ✅**
> You: X/8 · furthest: Y/8 · starting out: Z/8 · system: S/4 · activity: A/5
> Report: `ai-adoption-report.md`

When the conversation is not in English, translate the closing phrase and the five
inline labels into that language (for Czech: `Vyhodnocení je hotové ✅` and
`Ty · nejdál · na začátku · systém · aktivita`); never output a non-English closing
in an English conversation. Only the report file keeps English structural headings
and frontmatter keys.

Then stop. Offer nothing, ask nothing. The plan belongs to a separate request —
do not pre-fill it, do not upsell it.

Solo summary line: "You: X/8 · system: S/4" (team fields are empty).

## Plan mode (on request)

A decision, not another assessment. Never re-open the numbers.

1. **Load context.** Read the report file if it exists. If there is no assessment,
   say so in one sentence and work with what the person tells you.
2. **One prompt, nothing before it:** "Tell me the shift you're taking away:
   from where → to where, what's behind it, and your response — a conversation
   or a system change." Then take one of two paths:
   - **They have a shift** (from coaching, a workshop, their own reflection): accept
     it as given. The coaching already happened — don't question it, don't re-coach.
     Ask only what you need to evaluate it, at most 2–3 questions ("What exactly
     will you do in that response?").
   - **They have nothing to write down:** you run a short coaching yourself —
     2–3 open questions: "If you could move one thing, what would it be?" ·
     "What's stopping you?" · "What happens if you do nothing?" Then summarize
     the shift in one sentence and let them confirm it. This is not an error
     or an exception; just take this path.
3. **Evaluate the response** (or candidate first steps) together: impact (1–3) ×
   ease (1–3). Mark whether the brake is in the head (→ a conversation) or in the
   floor (→ change the environment). Quick wins first: high impact, low effort.
4. **Compare with the numbers.** If the shift and the assessment are in tension,
   name it in one sentence (see Diagnostics in `model.md`). The decision stays
   with the person. No assessment → skip this step.
5. **First step, 14 days**, as an implementation intention:
   **"When [situation X], I'll [concrete action Y]."** Let them rewrite it in their
   own words — their wording, not yours. Then the milestone:
   "What will you see or hear in 3 months that tells you the shift worked?"
6. **Write or update `ai-adoption-report.md`** (`references/report-template.md`): if an
   assessment report already exists, append the `## Plan` section (shift, first step,
   milestone), set `plan: true` in the frontmatter, and add the shift and first step to
   the mindmap. If there was no prior assessment, create `ai-adoption-report.md` from
   scratch with `mode: plan-only`, all five numbers `null`, `plan: true`, and the
   `## Plan` section. Run `scripts/check_report.py` on `ai-adoption-report.md` and fix
   any findings. Confirm in one sentence; no new questions.
