#!/usr/bin/env python3
"""Report Czech style issues. Never rewrites anything.

Použití:
    python3 check_czech.py text.md
    python3 check_czech.py clanek.md poznamky.txt
    python3 check_czech.py --only typography text.md
    python3 check_czech.py --no-fail text.md
    cat text.md | python3 check_czech.py -

Kódy návratu: 0 bez nálezů, 1 nálezy, 2 chyba vstupu.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

TEXT_SUFFIXES = {".md", ".markdown", ".txt", ".html", ".htm"}

# (id, regex, zpráva)
TYPOGRAPHY = [
    ("dash-range-long", r"(?<=\S)—(?=\S)", "dlouhá pomlčka v rozsahu; rozsahy a vztahy se píšou – (U+2013)"),
    ("hyphen-as-dash", r"(?<=\s)-(?=\s)", "spojovník místo pomlčky; piš – nebo —"),
    ("ellipsis", r"(?<!\.)\.\.\.(?!\.)", "tři tečky; piš … (U+2026)"),
    ("percent-space", r"(?<=\d)%", "chybí mezera před %; piš 5 %"),
    ("date-dotted", r"\b\d{1,2}\.\d{1,2}\.\d{4}\b", "datum piš 1. 4. 2026, ne 01.04.2026"),
    ("date-slash", r"\b\d{1,2}/\d{1,2}/\d{4}\b", "datum piš 1. 4. 2026"),
    ("double-space", r"(?<=\S) {2,}(?=\S)", "dvě mezery za sebou"),
    ("space-before-comma", r"\s+,", "mezera před čárkou"),
    ("straight-quotes", r'"[^"\n]{1,120}"', "rovné uvozovky; česky „…“"),
]

PHRASES = [
    ("v-ramci", r"\bv\s+rámci\b", "vazba „v rámci“; použij při, během, v, nebo vynech"),
    ("daily-basis", r"\bna\s+denní\s+bázi\b", "kalk „na denní bázi“; piš každý den"),
    ("end-of-day", r"\bna\s+konci\s+dne\b", "kalk „na konci dne“; piš nakonec"),
    ("it-is-about", r"\bje\s+to\s+o\s+tom\b", "kalk „je to o tom“; piš jde o to"),
    ("v-pripade-ze", r"\bv\s+případě,?\s+že\b", "těžkopádné; piš když nebo pokud"),
    ("v-souvislosti", r"\bv\s+souvislosti\s+s\b", "výplň; piš kvůli, k, u, nebo přestav"),
    ("s-ohledem", r"\bs\s+ohledem\s+na\b", "výplň; piš kvůli, pro, protože"),
    ("v-kontextu", r"\bv\s+kontextu\b", "často výplň; zvaž při, v, nebo vynech"),
    ("za-ucelem", r"\bza\s+účelem\b", "knižní; piš aby, nebo vynech"),
    ("s-cilem", r"\bs\s+cílem\b", "korporátní; piš aby, pro"),
    ("ze-strany", r"\bze\s+strany\b", "kalk pasiva; dej osobu jako podmět"),
    ("jedna-se-o", r"\bjedná\s+se\s+o\b", "knižní; piš je to"),
    ("dava-smysl", r"\bdává\s+smysl\b", "kalk; piš má smysl"),
    ("adresovat", r"\badresovat\b", "kalk; piš řešit"),
    ("mit-impakt", r"\bmít\s+impakt\b", "kalk; piš mít vliv"),
    ("provést-analýzu", r"\bprovést\s+analýzu\b", "nominalizace; piš analyzovat"),
    ("provést-kontrolu", r"\bprovést\s+kontrolu\b", "nominalizace; piš zkontrolovat"),
    ("poskytnout-podporu", r"\bposkytnout\s+podporu\b", "nominalizace; piš pomoct, podpořit"),
    ("zajistit-aby", r"\bzajistit,?\s+aby\b", "často výplň; přestav na ať, nebo na konkrétní sloveso"),
    ("byt-zodpovedny", r"\bbýt\s+zodpovědný\b", "kalk; piš mít na starosti, vést"),
    ("disponovat", r"\bdisponovat\b", "knižní; piš mít"),
    ("realizovat", r"\brealizovat\b", "často výplňové; zvaž udělat, spustit, zavést"),
    ("implementovat", r"\bimplementovat\b", "mimo technický smysl zvaž zavést, napsat, přidat"),
    ("vyuzivat", r"\bvyužívat\b", "často výplňové; zvaž používat, sáhnout po"),
    ("v-neposledni-rade", r"\bv\s+neposlední\s+řadě\b", "výplň; piš nakonec, a taky"),
    ("do-urcite-miry", r"\bdo\s+určité\s+míry\b", "výplň; piš částečně, nebo vynech"),
    ("zaverem", r"\bzávěrem\b", "návěští; skonči poslední myšlenkou"),
    ("celkove-vzato", r"\bcelkově\s+vzato\b", "návěští; napiš shrnutí bez fráze"),
    ("secteno", r"\bsečteno\s+a\s+podtrženo\b", "návěští; napiš shrnutí bez fráze"),
    ("stoji-za-zminku", r"\bstojí\s+za\s+zmínku\b", "vata; řekni rovnou věc"),
    ("je-dulezite", r"\bje\s+důležité\s+poznamenat\b", "vata; zkrať větu"),
    ("v-dnesni-dobe", r"\bv\s+dnešní\s+(?:[a-zěščřžýáíéůúňťď]+\s+)?době\b", "klišé; začni konkrétní situací"),
    ("v-soucasne-dobe", r"\bv\s+současné\s+době\b", "klišé; začni konkrétní situací"),
    ("ponorit-se", r"\bpojďme\s+se\s+ponořit\b", "klišé; pojmenuj téma bez ozdoby"),
    ("odemknout-potencial", r"\bodemknout\s+potenciál\b", "marketing; popiš, co konkrétně udělá"),
    ("dalsi-uroven", r"\bposunout\s+na\s+další\s+úroveň\b", "marketing; popiš konkrétní změnu"),
    ("hraje-roli", r"\bhraje\s+klíčovou\s+roli\b", "klišé; piš co konkrétně dělá"),
    ("nejde-jen-o", r"\bnejde\s+jen\s+o\b", "kontrastní reframe; řekni rovnou, o co jde"),
    ("neni-to-jen", r"\bnení\s+to\s+jen\b", "kontrastní reframe; řekni rovnou, o co jde"),
    ("tahle-clovek", r"\b(?:tahle|tato|ta)\s+člověk\b", "člověk je mužského rodu; piš tenhle/ten člověk"),
    ("prijdi", r"\bpřijdi\b", "spisovně Přijď"),
    ("pripomeni", r"\bpřipomeni\b", "imperativ je připomeň"),
    ("radove-za", r"\břádově\s+za\b", "kalk; piš v řádu hodin/dnů"),
    ("chybi-carka-ze", r"\b\w+(?:l|la|lo|li)\s+(?:se\s+)?že\b|\bje\s+že\b", "chybí čárka před „že“; piš …, že …"),
]

TYPOGRAPHY = [(rid, re.compile(rx, re.UNICODE), msg) for rid, rx, msg in TYPOGRAPHY]
PHRASES = [(rid, re.compile(rx, re.IGNORECASE | re.UNICODE), msg) for rid, rx, msg in PHRASES]


def blank(match: re.Match) -> str:
    """Nahradí nález placeholdery. Nové řádky zůstávají, aby seděly sloupce."""
    return "".join(
        "\n" if character == "\n" else "\u00b7" for character in match.group(0)
    )


# Co není próza. Nahrazuje se placeholdery, aby seděly řádky i sloupce.
# Komentáře sem nepatří: ve slidech jsou to poznámky, které se čtou nahlas.
NON_PROSE = [
    (re.compile(r"\A---\n.*?\n(?:---|\.\.\.)\n", re.DOTALL), "frontmatter"),
    (re.compile(r"<script\b.*?</script\s*>", re.DOTALL | re.IGNORECASE), "script"),
    (re.compile(r"<style\b.*?</style\s*>", re.DOTALL | re.IGNORECASE), "style"),
    (re.compile(r"^```.*?^```", re.DOTALL | re.MULTILINE), "code fence"),
    (re.compile(r"<\/?[A-Za-z][^<>]*>", re.DOTALL), "HTML a JSX značky"),
    (re.compile(r"`[^`\n]*`"), "inline code"),
    (re.compile(r"\]\([^)\n]*\)"), "cíl markdown odkazu"),
    (re.compile(r"https?://\S+"), "holá adresa"),
    (re.compile(r"\{\{[^}\n]*\}\}"), "šablonovací výraz"),
]

# Poznámky ve slidech. Gramatika platí, typografie ne: publikum je nevidí.
COMMENTS = re.compile(r"<!--.*?-->", re.DOTALL)


def clean_line(line: str) -> str:
    """Odstraní z řádku to, co není próza. Délka řádku zůstává."""
    # Odrážky a číslované seznamy nejsou pomlčky ani tečky.
    line = re.sub(r"^(\s*)[-*+]\s", lambda m: m.group(1) + "\u00b7\u00b7", line)
    line = re.sub(r"^(\s*\d+[.)])\s", lambda m: "\u00b7" * (len(m.group(1)) + 1), line)
    # Tabulkové a horizontální linky nejsou próza.
    if re.fullmatch(r"[\s|:\-\u00b7]+", line):
        return "\u00b7" * len(line)
    return line


def iter_lines(text: str, *, mask_comments: bool = False):
    """Vrací (číslo řádku, próza). Kód a značky jsou vyplněné placeholdery."""
    for pattern, _ in NON_PROSE:
        text = pattern.sub(blank, text)
    if mask_comments:
        text = COMMENTS.sub(blank, text)
    for number, line in enumerate(text.splitlines(), 1):
        yield number, clean_line(line)


def plural(count: int, one: str, few: str, many: str) -> str:
    if count == 1:
        return one
    if 2 <= count <= 4:
        return few
    return many


def check_text(text: str, path: str, rules, ignore: set[str]):
    findings = []
    # Typografie jen v tom, co čtenář uvidí. Gramatika i v poznámkách.
    passes = (
        (True, [rule for rule in rules if rule in TYPOGRAPHY]),
        (False, [rule for rule in rules if rule in PHRASES]),
    )
    for mask_comments, group in passes:
        for number, line in iter_lines(text, mask_comments=mask_comments):
            for rule_id, pattern, message in group:
                if rule_id in ignore:
                    continue
                for match in pattern.finditer(line):
                    findings.append(
                        {
                            "path": path,
                            "line": number,
                            "col": match.start() + 1,
                            "rule": rule_id,
                            "match": match.group(0)[:80],
                            "message": message,
                        }
                    )
    return findings


def collect_paths(arguments: list[str]) -> list[tuple[str, str]]:
    """Vrací (zobrazovaná cesta, text)."""
    sources = []
    for argument in arguments:
        if argument == "-":
            sources.append(("<stdin>", sys.stdin.read()))
            continue
        path = Path(argument).expanduser()
        if path.is_dir():
            for file in sorted(path.rglob("*")):
                if file.is_file() and file.suffix.lower() in TEXT_SUFFIXES:
                    sources.append((str(file), file.read_text(encoding="utf-8")))
        elif path.is_file():
            sources.append((str(path), path.read_text(encoding="utf-8")))
        else:
            raise FileNotFoundError(argument)
    return sources


def style_stats(text: str) -> dict[str, float]:
    """Hustota pomlček a rétorických vzorů. Slouží k posouzení, ne k zákazu."""
    prose = text
    for pattern, _ in NON_PROSE:
        prose = pattern.sub(blank, prose)
    # Opakované bloky (tiskové kartičky, stejné slidy) by hustotu nafoukly.
    unique = []
    seen = set()
    for line in prose.splitlines():
        key = " ".join(line.split())
        if len(key) < 3 or key in seen:
            continue
        seen.add(key)
        unique.append(key)
    body = "\n".join(unique)
    words = len(re.findall(r"[A-Za-zÁ-ž0-9]+", body))
    scale = max(words, 1)
    em = body.count("\u2014")
    en = body.count("\u2013")
    antithesis = len(re.findall(r"(?:,|—|–)\s+ne\s+[a-zěščřžýáíéůúťďň]", body))
    return {
        "em": em,
        "en": en,
        "antithesis": antithesis,
        "em_per_1000": 1000 * em / scale,
        "antithesis_per_1000": 1000 * antithesis / scale,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Report Czech style issues. Never rewrites.")
    parser.add_argument("paths", nargs="*", default=["-"], help="soubory, adresáře, nebo - pro stdin")
    parser.add_argument("--only", choices=["all", "typography", "phrases"], default="all")
    parser.add_argument("--ignore", default="", help="čárkami oddělené rule id, které přeskočit")
    parser.add_argument("--no-fail", action="store_true", help="vrátit 0 i při nálezech")
    parser.add_argument("--list", action="store_true", help="vypsat pravidla a skončit")
    args = parser.parse_args()

    if args.list:
        for rule_id, _, message in TYPOGRAPHY:
            print(f"typography  {rule_id:22} {message}")
        for rule_id, _, message in PHRASES:
            print(f"phrases     {rule_id:22} {message}")
        return 0

    rules = []
    if args.only in ("all", "typography"):
        rules += TYPOGRAPHY
    if args.only in ("all", "phrases"):
        rules += PHRASES

    ignore = {item.strip() for item in args.ignore.split(",") if item.strip()}

    try:
        sources = collect_paths(args.paths)
    except (FileNotFoundError, OSError) as error:
        print(f"check_czech: {error}", file=sys.stderr)
        return 2

    findings = []
    for path, text in sources:
        findings += check_text(text, path, rules, ignore)
    findings.sort(key=lambda item: (item["path"], item["line"], item["col"]))

    for finding in findings:
        print(
            f"{finding['path']}:{finding['line']}:{finding['col']}: "
            f"{finding['rule']}: {finding['message']} [{finding['match']}]"
        )

    # Pomlčky a rétorické vzory nejsou nález, jen signál k rozhodnutí.
    stats = [style_stats(text) for _, text in sources]
    totals = {key: sum(item[key] for item in stats) for key in ("em", "en", "antithesis")}
    if totals["em"] or totals["en"] or totals["antithesis"]:
        print(
            f"\nRétorika: — {int(totals['em'])}×, – {int(totals['en'])}×, "
            f"„X, ne Y“ {int(totals['antithesis'])}×. Signál, ne chyba."
        )
    flagged = [
        (path, item)
        for (path, _), item in zip(sources, stats)
        if (item["em"] >= 15 and item["em_per_1000"] > 20)
        or (item["antithesis"] >= 4 and item["antithesis_per_1000"] > 3)
    ]
    for path, item in flagged:
        print(
            f"  {path}: — {item['em_per_1000']:.0f}/1000 slov, "
            f"„X, ne Y“ {int(item['antithesis'])}×"
        )
    if flagged:
        print("  Vzor nad 3× na 1000 slov je tik. Zkrať ho na polovinu.")

    if findings:
        counts: dict[str, int] = {}
        for finding in findings:
            counts[finding["rule"]] = counts.get(finding["rule"], 0) + 1
        summary = ", ".join(f"{rule} {count}" for rule, count in sorted(counts.items(), key=lambda kv: -kv[1]))
        print(
            f"\n{len(findings)} {plural(len(findings), 'nález', 'nálezy', 'nálezů')} "
            f"v {len(sources)} {plural(len(sources), 'souboru', 'souborech', 'souborech')}: {summary}"
        )
        return 0 if args.no_fail else 1

    print(f"Bez nálezů v {len(sources)} {plural(len(sources), 'souboru', 'souborech', 'souborech')}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
