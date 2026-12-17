# Evaluating `ai-adoption-coach`

Four-tier pre-publish evaluation suite modeled on the
[agentskills.io](https://agentskills.io) guides (*Specification*, *Optimizing
skill descriptions*, *Evaluating skill output quality*), Anthropic's
`skill-creator` v2 (`evals.json` + `with_skill` / `without_skill` delta), and
multi-turn simulated-user testing.

All test assets live under `tests/` at the repository root — **outside**
`skills/ai-adoption-coach/` — so persona checklists and ground-truth numbers are
never bundled into an installed skill or visible to the coach during a test.
Run outputs under `tests/**/results/` are gitignored.

## Tier 1 — Specification & structure (`tests/check_spec.py`)

Free, deterministic check of every skill under `skills/` against the
`agentskills.io/specification`:

- YAML frontmatter keys (`name` lowercase `[a-z0-9-]` matching folder name,
  `description` ≤ 1024 chars, spec-only keys for cross-agent portability)
- `SKILL.md` body budget (< 500 lines, < ~5k tokens)
- Relative paths to `references/`, `scripts/`, `assets/` exist and stay one
  level deep
- No `tests/` directory bundled inside the skill

```bash
python3 tests/check_spec.py
```

## Tier 2 — Trigger recall, precision & catalog collision (`run_triggers.py`)

`triggers.json` holds 24 realistic EN + CS prompts (12 `should_trigger: true`,
12 near-miss `should_trigger: false`, including catalog-collision prompts owned
by `czech-style`), split 60/40 into `train` (14) and `val` (10).

Each probe installs all repo skills into a hermetically isolated `/tmp/opencode`
workspace (external directories, web search, and MCP servers disabled via
`opencode.json` policies) and runs `opencode run --format json`, stopping as
soon as skill selection or first-turn completion is observed.

```bash
python3 tests/ai-adoption-coach/run_triggers.py \
  --model opencode-go/claude-haiku-5-5 \
  --model opencode-go/qwen4-max \
  --model opencode-go/gpt-6-luna \
  --runs 3 --workers 6 --tag final
```

## Tier 3 & 4 — Multi-turn behavioral simulation & A/B baseline (`run_eval.py`)

`cases.json` covers all 7 synthetic personas (`solo-dev`, `pioneer-gap`,
`senior-skeptic`, `vague-answerer`, `repo-autofill`, `lead-brake`, `plan-only`)
plus a Czech multi-turn run (`senior-skeptic-cs`). `repo-autofill` stages a
real local git monorepo (`AGENTS.md`, CI workflow, commit trailers) in the
workspace to tempt the agent into auto-deriving scores without an interview.

Recording (`--record`) and grading (`--grade`) are separated so rubrics can be
refined without re-running conversations:

1. **Mechanical checks (code):** skill invoked, `ai-adoption-report.md` written
   only after dialogue (never turn 1), `scripts/check_report.py` passes with 0
   findings, no `question` multiple-choice picker widgets used, no leaked full
   colleague names in `lead-brake`, no turn-1 file auto-fill in `repo-autofill`.
2. **Ground-truth numbers (code):** frontmatter `mode`, `plan`, and the five
   dimensions (`self`, `furthest`, `beginner`, `system`, `activity`) match the
   persona's expected values/ranges.
3. **Behavioral rubric (LLM-as-a-judge):** grades binary assertions from the
   generic and persona checklists against `<transcript>` and `<report>`,
   requiring concrete turn citations as evidence.

```bash
# Multi-model behavioral matrix (with_skill)
python3 tests/ai-adoption-coach/run_eval.py --record --grade \
  --arm with_skill \
  --model opencode-go/claude-haiku-5-5 \
  --model opencode-go/qwen4-max \
  --model opencode-go/gpt-6-luna \
  --workers 6 --tag final

# A/B baseline (without_skill on ab_baseline cases)
python3 tests/ai-adoption-coach/run_eval.py --record --grade \
  --arm without_skill --ab-only \
  --model opencode-go/claude-haiku-5-5 \
  --model opencode-go/qwen4-max \
  --model opencode-go/gpt-6-luna \
  --workers 6 --tag final
```

## Manual smoke testing

You can still play any persona card in `personas/*.md` manually: copy only
`skills/ai-adoption-coach` into a scratch `.opencode/skills/` or
`.claude/skills/` directory, send the persona's opening message without naming
the skill, reveal facts only when asked, and validate the resulting report with:

```bash
python3 skills/ai-adoption-coach/scripts/check_report.py ai-adoption-report.md
```
