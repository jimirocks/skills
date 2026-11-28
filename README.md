# Skills

A small collection of agent skills I use and share. Each skill is a directory
with `SKILL.md`, so it works with OpenCode, Claude Code, Codex, Cursor and
other agents that support the Agent Skills format.

Sbírka skillů pro agentní nástroje. Každý skill je adresář s `SKILL.md`.

## Co tu je

| Skill | Co dělá |
|---|---|
| [`czech-style`](skills/czech-style/) | Český text, který zní česky a ne jako překlad. Odstraňuje kalky, anglický slovosled a překladové obraty. |

## Instalace

### Jakýkoli podporovaný agent

```bash
npx skills add jimirocks/skills
```

### OpenCode jako další zdroj

Naklonuj repo a přidej cestu k `skills/` do `opencode.json`:

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "skills": ["~/cesta/skills/skills"]
}
```

### Jeden skill ručně

```bash
cp -r skills/czech-style .opencode/skills/   # OpenCode
cp -r skills/czech-style .claude/skills/     # Claude Code
```

## Struktura

```
skills/<skill-id>/SKILL.md
```

ID skillu je název adresáře. Reference a skripty patří vedle `SKILL.md`.

## Licence

MIT. Viz [LICENSE](LICENSE) a [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
