# Slovosled a gramatické stopy překladu

Vrstva, kterou seznam zakázaných slov nechytí. Text může mít správná slova a pořád zní přeloženě, protože je špatně postavená věta.

Většina vzorů je doložená českými zdroji (Naše řeč, CzechEncy, výzkum anglicismů). Pár je zkušenostních. Ber je jako signály k zamyšlení, ne jako zákon.

## 1. Anglický slovosled

Český slovosled není gramatický, je informační. Známé jde dopředu, nové na konec. Angličtina tlačí novou věc dopředu a podmět na první místo. Věta zůstane gramaticky správná a přesto zní cize.

Špatně: Nová verze dashboardu byla vydána včera.
Dobře: Včera jsme vydali novou verzi dashboardu.

Špatně: Tento problém byl identifikován týmem podpory.
Dobře: Problém našel tým podpory.

**Signály:** každá věta začíná podmětem, nová entita stojí na začátku, celý odstavec má stejné SVO.

**Oprava:** přesuň známé dopředu a nové na konec. Podmět nemusí být první. Když věta začíná podmětem a končí abstraktem, obrať ji.

Slovosled mění význam, ne jen důraz:

- Pavel dostal nové kolo. (Co dostal Pavel?)
- Nové kolo dostal Pavel. (Kdo dostal nové kolo?)
- Pavel dostal kolo nové. (Jaké kolo dostal Pavel?)

## 2. Nadbytečná zájmena

Čeština zahazuje podmětové zájmeno a přivlastnění, když je vztah jasný. Angličtina je potřebuje, takže je generovaný text drží. `Tento` jako spojka navíc je druhý příznak.

Špatně: Otevřete svůj prohlížeč a zadejte svou adresu. Tento krok je důležitý.
Dobře: Otevřete prohlížeč a zadejte adresu.

**Signály:** `svůj` u každého podstatného jména, `tento/tato/toto` na začátku dvou vět za sebou, `já/on/to` tam, kde to koncovka nese sama.

## 3. Nominalizace

Akce se změní na abstraktní podstatné jméno a prázdné sloveso: `dojde k`, `provádí se`, `je realizováno`. V českém byznys textu je to nejčastější chyba registru.

Špatně: Dojde ke zrychlení načítání a k optimalizaci výkonu.
Dobře: Stránka se načte za 400 ms místo dvou sekund.

Test: když jde podstatné jméno nahradit vedlejší větou s `aby`, `když`, `jak` nebo `že`, udělej to.

- Provedení konfigurace je nutné. → Nakonfigurujte systém.
- Po dokončení instalace dojde k restartu. → Až nainstalujete, systém se restartuje.
- Verifikace funkčnosti nasazeného kódu → Ověřte, že nasazený kód funguje.

**Signály:** `dojde k`, `je prováděno`, `probíhá`, `realizace`, `optimalizace`, `implementace`, `zajištění` na začátku věty. Tři a víc `-ní`/`-ost`/`-ace` v genitivu za sebou (`správa konfigurace nastavení`) znamená přestavět celou větu.

## 4. Pasivum

Čeština má dvě pasiva a v běžném textu dává přednost zvratnému (`zpracuje se`). `Být + příčestí` (`je zpracováváno`) je úřední a v řetězu je to otisk angličtiny.

Špatně: Data jsou zpracovávána na pozadí a výsledky jsou ukládány do databáze.
Dobře: Data se zpracují na pozadí a výsledky se uloží do databáze.

Pasivum nech, když původce není důležitý nebo není známý, a v právním a technickém textu, kde je norma.

## 5. Knižní rejstřík

Generovaný text utíká nahoru do knižní roviny, kterou nikdo nepoužívá v mailu ani v README. `Jenž` místo `který`, `nikoliv` místo `ne`, `tudíž`, `obdobně`, `jedná se o`.

Špatně: Jedná se o nástroj, jenž uživatelům umožňuje efektivně spravovat jejich úkoly.
Dobře: Je to appka na úkoly.

**Signály:** `jenž/jež`, `nikoliv`, `tudíž`, `obdobně`, `veškerý`, `jedná se o`, `v rámci`, `za účelem`.

## 6. Vykání a tykání

Angličtina rozdíl nemá, takže nic v zadání neurčí volbu a text přepíná. Člověk zvolí v první větě a drží.

Špatně: Nainstaluj si aplikaci. Poté prosím zadejte své přihlašovací údaje.
Dobře: Nainstaluj si aplikaci. Pak zadej přihlašovací údaje.

**Signály:** `nainstaluj` a `zadejte` v jednom odstavci, `tvůj` a `váš` u sebe.

## 7. Rod v první osobě

Čeština v minulém čase nese rod mluvčího. Angličtina ne, takže generovaný text v první osobě defaultně píše mužský rod. V CV, motivačním dopise nebo postu psaném za ženu je to chyba i příznak.

Špatně (psáno za ženu): Byl jsem zodpovědný za návrh rozhraní.
Dobře: Byla jsem zodpovědná za návrh rozhraní.

## 8. Příklonky a `se`

`Jsem`, `se`, `mi`, `to` patří na druhou pozici v klauzi. Řetěz `se` (`se zdá, že se jedná o systém, který se používá`) je otisk pasivního překladu.

Špatně: Včera se to jsem dozvěděl.
Dobře: Včera jsem se to dozvěděl.

## 9. Naskládané přívlastky

Angličtina snese tři přívlastky před podstatným jménem. Čeština je rozpadá do věty.

Špatně: správa konfigurace nastavení prostředí
Dobře: jak nastavit prostředí

Špatně: bezpečná a spolehlivá automatická aktualizace systému
Dobře: systém se aktualizuje sám a bezpečně

## 10. Opakovaný začátek

Když dvě věty za sebou začínají stejným slovem, jedna z nich potřebuje jiný začátek. Týká se to hlavně spojek (`Nicméně`, `Navíc`, `Dále`) a podmětu.

Špatně: Firma představila produkt. Firma také oznámila expanzi. Firma plánuje investice.
Dobře: Firma představila produkt a oznámila expanzi. Do investic chce dát víc.

## Zdroje

- `thatmike1/humanizer-cz`, `references/patterns.cs.md` (MIT), vzory CS1–CS7.
- `ondrej-svec/harness-lab`, `content/czech-reject-list.md` (MIT), sekce o nominalizaci a nominálních řetězech.
- [Naše řeč](http://nase-rec.ujc.cas.cz/archiv.php?art=6699), článek o kohezi v překladové češtině.
- [CzechEncy](https://www.czechency.org/slovnik/SLOVOSLED) a [Aktuální členění větné](https://www.czechency.org/slovnik/AKTU%C3%81LN%C3%8D%20%C4%8CLEN%C4%9AN%C3%8D%20V%C4%9ATN%C3%89), téma a réma.
