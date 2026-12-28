# Pravidla sportovního lezení ČHS

Zdrojové texty pravidel sportovního lezení ČHS a prováděcích předpisů. Z nich se automaticky generují PDF a HTML, které se zveřejňují na webu ČHS.

## Kde co najdu

| Co | Kde |
|---|---|
| **Platná pravidla** (aktuální rok) | https://www.horosvaz.cz/pravidla-sportovniho-lezeni/ |
| **Pravidla minulých let** | odkazy dole na téže stránce (`/2025/`, `/2026/` …) |
| **Návrh na příští rok** (průběžně se mění) | https://www.horosvaz.cz/pravidla-sportovniho-lezeni/2027/ |
| **Zdrojové texty návrhu** | větev [SL2027](https://github.com/rimuln/pravidla-chs/tree/SL2027/src/asciidoc) |
| **Kdo co kdy změnil** | [historie změn ve větvi SL2027](https://github.com/rimuln/pravidla-chs/commits/SL2027) |

Návrh na webu se aktualizuje sám, zhruba **3–5 minut po každé uložené změně**. Verze návrhu má v záhlaví přívlastek `NÁVRH` (např. `verze 1.7.172-NÁVRH`).

## Jak to funguje

- Pro každý ročník je jedna pracovní **větev** (jakási pracovní kopie) pojmenovaná `SL<rok>`, letos **`SL2027`**. Do ní se zapisují všechny úpravy návrhu.
- Hlavní větev `main` obsahuje vydanou verzi. Do ní nikdo kromě správce zapisovat nemůže. Správce ji po schválení návrhu převezme z `SL2027` a tím se pravidla vydají na web.
- Nic se nemůže ztratit: každá uložená změna se dá dohledat a vrátit.

## Úpravy přímo v prohlížeči (bez instalace)

Potřebuješ účet na GitHubu a pozvánku od správce do repozitáře (přijde e-mailem).

### Oprava textu

1. Otevři [složku s texty ve větvi SL2027](https://github.com/rimuln/pravidla-chs/tree/SL2027/src/asciidoc).
   **Vlevo nahoře musí být vybraná větev `SL2027`**, ne `main`. Kdyby tam bylo `main`, klikni na ni a vyber `SL2027`.
2. Klikni na soubor, který chceš upravit (přehled souborů je níž).
3. Vpravo nahoře nad textem klikni na **tužku ✏️** (Edit this file).
4. Uprav text. Záložka **Preview** ukáže, jak bude text vypadat.
5. Vpravo nahoře klikni na zelené **Commit changes…**
6. Do pole *Commit message* napiš krátce, co a proč jsi změnil(a), např. `Boulder: oprava lhůty pro protest na 5 minut`.
   Nech vybrané **Commit directly to the `SL2027` branch** a potvrď **Commit changes**.
7. Za pár minut je změna vidět v návrhu na webu.

> Když GitHub místo toho nabídne „Create a new branch / Propose changes“, jsi nejspíš ve větvi `main`. Nic se neděje – změnu klidně odešli jako návrh (pull request) a správce ji převezme. Příště ale nejdřív přepni na `SL2027`.

### Rychlá připomínka (bez změny textu)

- **K jedné konkrétní změně:** otevři [historii změn](https://github.com/rimuln/pravidla-chs/commits/SL2027), klikni na změnu, najeď myší na řádek a klikni na modré **+**. Napiš komentář a ulož. Komentář k celé změně jde napsat úplně dole na téže stránce.
- **Obecný podnět** („v pravidlech chybí…“, „nesouhlasím s…“): založ [nový Issue](https://github.com/rimuln/pravidla-chs/issues/new) – stačí nadpis a popis.
- Kohokoli můžeš do komentáře přizvat napsáním `@` a jeho jména na GitHubu.

Na systematické pročtení všech změn je lepší review – viz další kapitola.

### Větší úpravy více souborů najednou

Na stránce repozitáře stiskni klávesu **`.`** (tečka). Otevře se editor ve stylu Visual Studio Code přímo v prohlížeči ([github.dev](https://github.dev/rimuln/pravidla-chs/tree/SL2027)), kde lze upravit víc souborů a uložit je jednou změnou: vlevo ikona větvení → napsat popis → **Commit & Push**. Opět pozor, aby dole vlevo byla větev `SL2027`.

## Review – pročtení a připomínkování změn

Všechny změny návrhu oproti platným pravidlům jsou pohromadě v **pull requestu „Pravidla 2027“** (návrh na převzetí větve `SL2027` do `main`). Najdeš ho na záložce [Pull requests](https://github.com/rimuln/pravidla-chs/pulls). Je to hlavní místo pro diskusi: komentáře zůstanou u řádků, ke kterým patří, a všichni je vidí pohromadě. Pull request se průběžně doplňuje o každou novou úpravu ve větvi `SL2027`.

### Jak na to

1. Otevři pull request a přepni na záložku **Files changed**.
   Zeleně je nový text, červeně odstraněný. Vlevo je seznam změněných souborů.
2. **Komentář k řádku:** najeď myší na řádek a klikni na modré **+** (víc řádků najednou: klikni na **+** u prvního a táhni myší dolů).
   - **Add single comment** – komentář se odešle hned (vhodné pro jednu rychlou poznámku).
   - **Start a review** – komentáře se sbírají a odešlou se najednou, až budeš hotový(á). Vhodné, když procházíš víc věcí.
3. **Návrh konkrétního znění:** v okně komentáře klikni na ikonu **±** (*Add a suggestion*). Objeví se původní text – přepiš ho tak, jak by měl znít. Autor pak návrh převezme jedním kliknutím (**Commit suggestion**), nic se nemusí přepisovat ručně.
4. Hotové soubory si můžeš odškrtnout políčkem **Viewed** – sbalí se a příště uvidíš jen to, co se od té doby změnilo.
5. Nakonec vpravo nahoře **Submit review** (případně *Review changes*), napiš shrnutí a vyber:
   - **Comment** – jen připomínky,
   - **Approve** – za mě souhlas,
   - **Request changes** – takhle to vydat nejde, je potřeba upravit.

### Odpovědi a vyřízení připomínek

- Na komentář se odpovídá přímo pod ním (**Reply…**), diskuse tak zůstane u daného místa.
- Když je připomínka vyřešená (text opraven nebo dohodnuto, že zůstane), klikne autor nebo správce na **Resolve conversation**. Vyřízené připomínky se sbalí a nepletou se.
- Přehled všech komentářů a nových úprav je na záložce **Conversation**.
- Aby ti chodila upozornění e-mailem, klikni v pull requestu vpravo na **Subscribe** (případně na stránce repozitáře **Watch**).

### Bez pull requestu

Rozdíl mezi návrhem a platnou verzí je vidět i v [porovnání main…SL2027](https://github.com/rimuln/pravidla-chs/compare/main...SL2027) a změny posledních dnů v [historii změn](https://github.com/rimuln/pravidla-chs/commits/SL2027). Komentovat jde i tam (viz výše), ale komentáře se pak rozptýlí po jednotlivých změnách.

## Přehled souborů (`src/asciidoc/`)

| Soubor | Obsah |
|---|---|
| `pravidla_sl.adoc` | hlavní dokument pravidel – jen skládá kapitoly dohromady |
| `pravidla_kapitoly/_obecna_pravidla.adoc` | obecná pravidla |
| `pravidla_kapitoly/_obtiznost.adoc` | lezení na obtížnost |
| `pravidla_kapitoly/_boulder.adoc` | bouldering |
| `pravidla_kapitoly/_boulder_obtiznost.adoc` | kombinace boulder & obtížnost |
| `pravidla_kapitoly/_rychlost.adoc` | lezení na rychlost |
| `pravidla_kapitoly/_protesty.adoc` | protesty |
| `pravidla_kapitoly/_disciplinarni_rizeni.adoc` | disciplinární řízení |
| `pravidla_kapitoly/_antidoping.adoc` | antidoping |
| `pravidla_kapitoly/_poradatel.adoc` | pořadatel |
| `pravidla_kapitoly/_chs.adoc` | Český horolezecký svaz |
| `pravidla_kapitoly/_slovnik_pojmu.adoc` | slovník pojmů, **definice kategorií (ročníky narození)** |
| `provadeci_predpisy_dospeli.adoc` | prováděcí předpisy – dospělí |
| `provadeci_predpisy_mladez_1_liga.adoc` … `_3_liga.adoc` | prováděcí předpisy – 1. až 3. liga mládeže |
| `provadeci_predpisy_mladez_oblastni_liga.adoc` | prováděcí předpisy – oblastní ligy |
| `vyjimky_z_pravidel_*.adoc` | výjimky z pravidel pro jednotlivé ligy |
| `souhrn_zmen_2027.adoc` | **souhrn změn pro příští rok** – sem patří stručný záznam o každé podstatné změně |
| `index.adoc` | úvodní stránka s odkazy na dokumenty |

Soubory nepřejmenovávej, nemaž a nepřidávej – to raději řekni správci.

## Jak se píše text (AsciiDoc – tahák)

Texty jsou v jednoduchém formátu [AsciiDoc](https://docs.asciidoctor.org/asciidoc/latest/syntax-quick-reference/). Většinou stačí psát obyčejný text a řídit se tím, jak vypadá okolí.

| Napíšu | Vyjde |
|---|---|
| `== Nadpis`, `=== Podnadpis` | nadpisy (počet `=` = úroveň) |
| `*tučně*`, `_kurzíva_` | **tučně**, _kurzíva_ |
| `* položka`, `** podpoložka` | odrážky |
| `. krok`, `.. podkrok` | číslovaný seznam |
| `https://www.horosvaz.cz[web ČHS]` | odkaz s textem |
| `<<#omezeni-startu,Omezení startu>>` | odkaz na jiné místo v dokumentu |
| `// poznámka` | poznámka pro autory – **na webu ani v PDF se nezobrazí** |

Zásady:

- **Mezi odstavci nech prázdný řádek.** Řádky jdoucí hned po sobě se spojí do jednoho odstavce.
- Před seznamem a za ním nech také prázdný řádek.
- Neměň řádky začínající `:` (nastavení dokumentu), `include::` (vkládání kapitol) ani `[#…]` (kotvy pro odkazy).
- Tabulky (`|===`) upravuj opatrně: každá buňka začíná `|` a počet buněk v řádku musí sedět.
- Nejsi si jistý(á)? Napiš místo úpravy poznámku `// TODO: …` nebo komentář – správce to doladí.

## Když se něco pokazí

- Po uložení se na záložce [Actions](https://github.com/rimuln/pravidla-chs/actions) spustí sestavení. Zelená ✅ = vše v pořádku, červený ❌ = v textu je chyba, kterou se nepodařilo zpracovat. Dej vědět správci, případně svoji poslední změnu vrať (otevři soubor, ✏️, oprav zpět, Commit).
- Hotové PDF/HTML konkrétního sestavení lze stáhnout i z Actions: klikni na běh → dole *Artifacts*.

## Bez účtu na GitHubu

Pošli správci e-mail s popisem, co je potřeba opravit (ideálně s odkazem na článek pravidel).

## Pro správce

Technické podrobnosti (build, publikace na web, verzování, nastavení GitHubu) jsou v [CLAUDE.md](CLAUDE.md).

Změny jen servisních souborů (README, CLAUDE.md, `src/docs/`, `build.sh` …) build ani nahrání na web nespouštějí. Jakoukoli jinou změnu lze bez buildu uložit se značkou `[skip ci]` ve zprávě commitu.
