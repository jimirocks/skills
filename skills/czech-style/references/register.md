# Registr a typografie

Registr rozhoduje dřív než slovosled. Když text mluví špatnou rovinou, žádná oprava vět to nespasí.

## Jak vybrat registr

Zeptej se na tři věci:

1. **Komu to mluví?** Jednomu člověku, skupině, publiku na síti, klientovi.
2. **Kde to vyjde?** Post, web, dokumentace, e-mail, smlouva, slidy.
3. **Co říká projekt?** `AGENTS.md`, style guide, existující texty. Projekt má přednost.

Když projekt nic neříká, drž se tohohle defaultu:

- **Spisovná, ale ne knižní.** Žádné `jenž`, `tudíž`, `nikoliv`.
- **Hovorovost dělej slovníkem a rytmem, ne koncovkami.** `Dobrej`, `říkaj`, `bysme` do psaného textu nepatří, pokud to není záměrný hlas postavy.
- **Vykání pro publikum.** Tykání jen když ho projekt používá nebo když je to komunitní text pro vývojáře.

## Vykání a tykání

Vyber v první větě a drž do konce. Týká se to imperativů i přivlastnění.

Špatně: Nainstaluj si aplikaci. Poté prosím zadejte své údaje.
Dobře: Nainstaluj si aplikaci. Pak zadej údaje.

Špatně: Když chcete začít, klikni na tlačítko.
Dobře: Když chcete začít, klikněte na tlačítko.

**`vy` vs `Vy`:** projekt rozhoduje. Běžný text a peer tón používají malé `vy`. Oficiální dopis, smlouva a formální oslovení používají velké `Vy`. Nemíchej to v jednom dokumentu.

## Spisovná a obecná

| Rovina | Kde patří | Příklad |
|---|---|---|
| Spisovná | web, dokumentace, články, formální e-mail | `Můžete to zkusit znovu.` |
| Hovorová spisovná | posty, newsletter, peer text | `Zkuste to znovu, většinou to projde.` |
| Obecná čeština | mluvený projev, citace, záměrný hlas | `Zkuste to zas, většinou to projde.` |

Obecná čeština v psaném textu působí, jako když někdo přepisuje nahrávku. Když ji použiješ, musí to být záměr a v celém textu.

## Anglické termíny

Nepřekládej, co obor používá v angličtině. `Prompt`, `review`, `workflow`, `skill`, `runbook`, `deploy`, `build`, `checkpoint`, `handoff`, `fallback`, `CLI`, `app`, `repo` nech být.

Překládej, co má v češtině běžný ekvivalent a anglické slovo tam je jen z pohodlnosti. `Meeting` → `schůzka`, `deadline` → `termín`, `insight` → `poznatek`, `alignment` → `shoda`.

**Rod výpůjček:** drž se zakončení a buď konzistentní v celém projektu.

- mužský neživotný: `ten commit`, `ten branch`, `ten merge`, `ten build`, `ten pull request`
- ženský: `ta issue`, `ta pipeline`
- střední nebo mužský: `to repo` / `ten repo`. Vyber jeden a drž.

**Skloňování:** když to morfologie dovolí, skloňuj. `do repa`, `v repu`, `před mergem`, `po commitu`. Nesklonné zůstává to, co české pády neumí: `do CLI`, `v IDE`, `s API`.

**Verbifikované anglicismy:** v dev textu jsou přirozené. `Commitnout`, `pushnout`, `mergovat`, `deployovat`, `debugovat`, `refaktorovat`. Ve formálním textu pro klienta použij český ekvivalent (`zapsat změny`, `nasadit`, `odladit`).

**Česká věta zůstává česká.** Anglické slovo se do ní dosazuje jako podstatné jméno nebo sloveso, ne jako kus anglické gramatiky.

Špatně: V rámci challenge budete implementing a new workflow.
Dobře: Ve cvičení si vyzkoušíte nový workflow.

**Jedna podoba na dokument.** Nemíchej `kontext` a `context`, `inženýr` a `engineer`, `dodávání` a `delivery`. Vyber podobu a drž ji. Když anglické slovo skloňuješ, skloňuj ho celé a správně: `featury`, `refaktoringy` v dev textu projdou, `engineera` ne — patří tam `inženýra`, nebo `engineer` nesklonně.

**Zkratky neskloňuj na sílu.** `PR` zůstává `PR`. `PRů` je horší než `pull requestů`.

## Poznámky, které se čtou nahlas

Komentáře ve slidech, bloky `Doslova:`, osnovy a scénáře nejsou interní. Přednášející je čte nahlas. Projdi je stejně jako publikovaný text: čárky před `že`, `aby`, `když`, `jak`, `co`; shoda rodu; žádné `tahle člověk`. Chyba v poznámce se z pódia neopraví.

## Typografie

Tohle čtenář vidí v první větě. Jsou to nejrychlejší signály, jestli text psal Čech.

**Pomlčka a spojovník**

Tři znaky, tři role:

| Znak | Název | Kde |
|---|---|---|
| `-` | spojovník | těsná spojení: `e-mail`, `Praha-Smíchov`, `‑li` |
| `–` | pomlčka | rozsah a vztah: `23–26`, `Praha–Brno`, `6–8 sezení` |
| `—` | dlouhá pomlčka | vsuvka, přístavek, přestávka v řeči: `Celý tým — včetně nováčků — dorazil.` |

Dlouhá pomlčka v češtině chyba není. [Internetová jazyková příručka](https://prirucka.ujc.cas.cz/?id=165) ji výslovně připouští a doporučuje tohle rozdělení: `–` na rozsahy a vztahy, `—` na vsuvky. Podmínka je jednotnost v celém dokumentu. Vyber si jednu konvenci a drž ji:

- **Střídmá:** všude `–`. `Celý tým – včetně nováčků – dorazil.` `V letech 2019–2026 se toho změnilo hodně.`
- **Knižní:** `–` na rozsahy, `—` na vsuvky. `V letech 2019–2026 — tedy za sedm let — se toho změnilo hodně.`

Obě jsou správně. Špatně je míchat je nahodile a psát `-` místo pomlčky.

Výjimky, které se pletou:

- Bez mezer u rozsahů: `strana 23–26`, `Praha–Brno`, `8–16 h`.
- Když je jedna strana víceslovná, mezery se vracejí: `autobus Hradec Králové – Litomyšl`.
- Pomlčka místo čárky u vsuvky je v pořádku, ale nesmí jich být v odstavci víc než jedna.
- Spojovník nikdy nestojí jako pomlčka. `Jan Novák - Petr Svoboda` je chyba, patří tam `–` nebo `—`.

**Nadužívání.** Pomlčka není rytmická berlička. Když jsou v odstavci dvě a víc, většinou nahrazují čárku, dvojtečku nebo novou větu.

- Špatně: `Nástroj – který jsme nasadili – funguje – ale jen na malých datech.`
- Dobře: `Nástroj jsme nasadili a funguje. Na velkých datech ale narazí.`

Když projekt pomlčky zakazuje (třeba skill pro LinkedIn posty), platí projekt. Když ne, rozhoduje jednotnost, ne znak.

**Uvozovky a trojtečka**

- České uvozovky: `„text“`. Vnořené: `‚text‘`.
- Trojtečka je jeden znak `…`, ne tři tečky.
- V kódu a v backticích nech rovné uvozovky.

**Mezery a čísla**

- Mezi číslem a jednotkou je mezera: `50 Kč`, `99 %`, `5 MB`, `30 minut`.
- Výjimka je adjektivní použití: `99% pokrytí`, `24h provoz`.
- Po jednopísmenných předložkách (`k`, `s`, `v`, `z`, `o`, `u`, `a`, `i`) patří v HTML a v sazbě nezlomitelná mezera. V Markdownu to řeš až při exportu, ne v textu.

**Datum a čas**

- `1. dubna 2026`, v tabulce `1. 4. 2026`.
- Nikdy `01.04.2026` v souvislém textu.
- Měsíce, dny a jazyky malým: `pondělí`, `duben`, `čeština`.

**Nadpisy**

- Sentence case: velké jen první slovo a vlastní jména. `Jak nastavit prostředí`, ne `Jak Nastavit Prostředí`.
- Platí i pro labely, callouty a slidy. Výjimka jsou názvy produktů (`GitHub Actions`, `Docker`).

**Formátování**

- Příkazy, názvy souborů, cesty a klíče do backticků.
- Názvy produktů v běžném textu bez backticků a bez uvozovek.
- Technický termín při prvním výskytu může dostat české ukotvení v závorce: `zásobník (*stack*)`. Ne u každého výskytu.

## Kontrola před publikací

1. Zní to jako přirozená čeština?
2. Pochopí to čtenář napoprvé?
3. Nepřekládám něco, co má zůstat v angličtině?
4. Nezní to jako marketing nebo korporát?
5. Je z textu jasné, co má člověk udělat?
6. Sedí vykání, rod a rovina v celém textu?

## Zdroje

- `ondrej-svec/harness-lab`, `content/style-guide.md` (MIT), sekce Typografie, Code-switching, Registr.
- `AGENTS.md` projektu, pravidla registru pro daný obsah.
- [Internetová jazyková příručka](https://prirucka.ujc.cas.cz/), [Mozilla Czech Localization Style Guide](https://mozilla-l10n.github.io/styleguides/cs/general.html).
