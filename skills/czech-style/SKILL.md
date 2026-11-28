---
name: Czech style
description: Český text, který zní česky a ne jako překlad. Použij při psaní, překladu nebo revizi jakéhokoli českého textu (posty, web, dokumentace, e-maily, slidy) na odstranění kalků, anglického slovosledu, nominalizací a nadbytečných zájmen.
---

# Český text

Cíl je čeština, kterou by Čech napsal, ne přeložil. Ne „lidský“ text, ne obcházení detektorů.

## Kdy použít

- Píšeš nebo upravuješ český text pro publikum.
- Překládáš z angličtiny do češtiny.
- Text vznikl s AI a má jít ven.

## Kdy ne

- Kód, JSON, konfigurace.
- Právní a úřední text, kde je pasivum norma.
- Citace a přímá řeč. Tam se nezasahuje.
- Projekt má vlastní pravidla registru. Ta mají přednost.

## Postup

1. **Registr první.** Zjisti, komu text mluví, jestli vyká nebo tyká a jak je odborný. Detaily v `references/register.md`.
2. **Napiš draft.** Pravidla drž už při psaní. „Humanizace“ na konci nefunguje, jen vymění synonyma.
3. **Překladový pass.** Projdi text po větách se sedmi otázkami níž.
4. **Lexikální pass.** Projdi `references/kalky.md` a `references/slova.md`. Ber je jako signály, ne zákazy.
5. **Přečti nahlas.** Kde se zadýcháš, rozděl větu. Kde zní pochodovka, změň rytmus.
6. **Ohlas změny.** Krátce: co jsi přestavěl a proč.

## Sedm otázek na každou větu

1. **Kdo co dělá?** Když to není vidět, schovává se tam pasivum nebo nominalizace.
2. **Je nová informace na konci?** Čeština jde od známého k novému.
3. **Nezačíná každá věta podmětem?** Pět vět se stejným začátkem je překlad.
4. **Není tam `svůj`, `tento` nebo `já`, které čeština zahodí?**
5. **Znělo by to i mimo přeložený článek?** Kalk poznáš podle toho, že ho Čech použije jen v titulcích.
6. **Nese akci sloveso, nebo podstatné jméno?** `dojde k načtení` → `načte se`.
7. **Sedí registr?** Vykání a tykání se nemíchá. Knižní výrazy do chatu nepatří.

## Co rozhoduje

**Téma → réma.** Známé na začátek, nové na konec. Slovosled v češtině nese informaci, není to libovůle.

**Sloveso nese akci.** `Provádí kontrolu` → `kontroluje`. `Dojde k rozhodnutí` → `rozhodneme`.

**Zájmeno jen když nese informaci.** `Svůj` u každého podstatného jména a `tento` na začátku každé věty jsou otisk angličtiny.

**Kalk poznáš podle kontextu.** `Dává smysl` není špatně proto, že je to kalk, ale protože se tak mluví hlavně v překladu. Když to Čech řekne přirozeně, nech to.

**Jeden registr.** Vyber vykání nebo tykání, spisovnou nebo hovorovou rovinu, a drž ji do konce.

**Rytmus.** Střídej dlouhou a krátkou větu. Tři stejně dlouhé věty za sebou zní strojově.

**Hustota rozhoduje.** Jeden kontrast je pointa, pět je tik. Vzor, který se opakuje víc než třikrát na 1 000 slov, zkrať na polovinu.

## Nepřehánět

- Technické anglicismy, které obor používá, jsou v pořádku. `Prompt`, `review`, `deploy`, `build`, `workflow` nepřekládej.
- Nezakazuj přesný termín jen proto, že je na seznamu. Seznam je signál, ne zákon.
- Nepřidávej do formálního textu `hele`, `prostě`, `no`. Hovorovost dělej slovníkem a rytmem, ne vsuvkami.
- Nevymýšlej idiomy. Špatně použitý idiom je horší než kalk.
- Zachovej autorův hlas. Cíl je jeho čeština bez nešvarů, ne tvoje čeština.
- Když je text v pořádku, nech ho být. Pass, který mění všechno, škodí.
- Poznámky, které se čtou nahlas (`Doslova:`, komentáře ve slidech), projdi stejně jako publikovaný text. Chyba se z pódia neopraví.

## Soubory

- `references/slovosled.md` – slovosled, zájmena, nominalizace, pasivum, knižní rejstřík.
- `references/kalky.md` – kalky, vazby, slovesné fráze, anglická kostra věty, falešní přátelé.
- `references/slova.md` – výplňová slova, openery, rétorické vzory a jejich hustota.
- `references/register.md` – vykání, spisovná × obecná, anglické termíny, typografie.
- `references/testy.md` – před/po.
- `scripts/check_czech.py` – mechanická kontrola a hustota vzorů, jen report.

## Zdroje

Převzato a upraveno z těchto zdrojů. Licence: MIT, atribuce níže.

- `thatmike1/humanizer-cz`, `references/patterns.cs.md` (MIT) – česká gramatická vrstva.
- `ondrej-svec/harness-lab`, `content/style-guide.md` a `content/czech-reject-list.md` (MIT) – kalky, nominalizace, typografie.
- `nowork-ai/anti-ai-slop-cz` (MIT, © Filip Dřímalka) – lexikální vrstva.
- Pavel Kovařík, [Nepiš jako robot](https://pavelkovarik.cz/nepis-jako-robot/) – 19+1 chyb, kontrola proti noworku.
- Aleš Klégr a Ivana Bozděchová, *Lexikální anglicismy v češtině* (Karolinum 2024, CC BY 4.0) – rozsah a typologie kalků.
- [Internetová jazyková příručka](https://prirucka.ujc.cas.cz/), [Naše řeč](http://nase-rec.ujc.cas.cz/), [CzechEncy](https://www.czechency.org/slovnik/) – normativní a lingvistické podložení.
