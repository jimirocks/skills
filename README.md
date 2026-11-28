# Skills

[![skills.sh](https://img.shields.io/badge/skills.sh-jimirocks%2Fskills-000000)](https://skills.sh/jimirocks/skills)

A small collection of agent skills I use and share. Each skill is a directory
with `SKILL.md` and follows the Agent Skills format, so it works with OpenCode,
Claude Code, Codex, Cursor and other agents.

## Skills

| Skill | What it does |
|---|---|
| [`czech-style`](skills/czech-style/) | Czech prose that sounds native, not translated. Removes calques, English word order and translation-like phrasing. |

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
```

The directory name is the skill ID. References and scripts live next to
`SKILL.md`.

## License

MIT. See [LICENSE](LICENSE) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
