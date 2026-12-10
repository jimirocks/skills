# Skills

[![skills.sh](https://img.shields.io/badge/skills.sh-jimirocks%2Fskills-000000)](https://skills.sh/jimirocks/skills)

A small collection of agent skills I use and share. Each skill is a directory
with `SKILL.md` and follows the Agent Skills format, so it works with OpenCode,
Claude Code, Codex, Cursor and other agents.

## Skills

| Skill | What it does |
|---|---|
| [`czech-style`](skills/czech-style/) | Czech prose that sounds native, not translated. Removes calques, English word order and translation-like phrasing. |
| [`ai-adoption-coach`](skills/ai-adoption-coach/) | Coaching interview that maps AI adoption on Yegge's 8-rung ladder plus a team system axis and activity, then turns it into a 14-day first step. |

## Install

### Any supported agent

```bash
npx skills add jimirocks/skills
```

### OpenCode as an extra source

```bash
git clone https://github.com/jimirocks/skills.git ~/src/jimi-skills
```

Then add the `skills/` directory to `opencode.json`:

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "skills": ["~/src/jimi-skills/skills"]
}
```

### Single skill

```bash
cp -r skills/czech-style .opencode/skills/   # OpenCode
cp -r skills/czech-style .claude/skills/     # Claude Code
```

## Layout

```
skills/<skill-id>/SKILL.md
tests/<skill-id>/            # smoke-test personas, kept out of the installed skill
```

The directory name is the skill ID. References and scripts live next to
`SKILL.md`. Test personas live under `tests/` at the repo root so they are never
bundled into an installed skill or visible to the coach during a test.

## License

MIT. See [LICENSE](LICENSE) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
