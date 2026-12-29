# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Czech Climbing Federation (ČHS) competition rules and regulations, written in AsciiDoc. The repository produces official PDF and HTML documents for sport climbing rules, implementing regulations for adult and youth leagues.

Language of all content is **Czech**.

## Build Commands

**HTML generation (Maven + AsciidoctorJ):**
```bash
mvn -B process-resources
```
Output: `target/generated-docs/*.html`

**PDF generation (Docker):**
```bash
docker run --rm -v $(pwd):/documents/ asciidoctor/docker-asciidoctor:1.108.1 \
  asciidoctor-pdf -r asciidoctor-mathematical -a compress -a mathematical-format=svg -v src/asciidoc/*.adoc
```

**PDF generation (local asciidoctor-pdf):**
```bash
bash build.sh
```
Output: `target/generated-docs/*.pdf`

There are no tests or linters configured.

## Publikace na web (CI/CD)

Produkce: https://www.horosvaz.cz/pravidla-sportovniho-lezeni/ – root obsahuje aktuální ročník, podsložky `2021/`, `2022/` … archivy minulých ročníků (kopie tehdejšího rootu).

Workflow `.github/workflows/publikace.yml` (HTML přes Maven, PDF v Docker image, nahrání přes lftp skriptem `.github/scripts/publikace.sh`):

| událost | výsledek |
|---|---|
| push do větve `SL20xx` | návrh do `/<rok>/` na webu, verze `1.<rok-2020>.<build>-NÁVRH` (environment `navrh`) |
| PR do `main` | jen build (kontrola) |
| push / merge do `main` | release do rootu po schválení (environment `produkce`): archivace rootu minulého ročníku do `/<rok-1>/` (jen jednou, podle verze v rootu, s opravou odkazů na předchozí roky), nahrání rootu (nemaže složky `20xx/` ani cizí soubory), smazání návrhu `/<rok>/` |

- **Rok** = nejvyšší `src/asciidoc/souhrn_zmen_YYYY.adoc`. Nový ročník tedy začíná větví `SL<rok>` a přidáním souhrnu změn; název větve musí rok odpovídat.
- **Verze** = `1.<rok-2020>.<BUILD_BASE + číslo běhu>`, datum = den buildu. Maven je přebírá přes `-Drules.revnumber` / `-Drules.revdate` (lokálně se bere `project.version` z `pom.xml`).
- Index odkazuje na `pravidla-pdf.zip` a `pravidla-html.zip`, workflow je vytváří při každé publikaci.
- **Servisní změny** (`README.md`, `CLAUDE.md`, `src/docs/**`, `build.sh`, `convert.cmd`, `.gitignore`) workflow nespouští (`paths-ignore` u push i PR). Cokoli jiného lze přeskočit značkou `[skip ci]` ve zprávě commitu; ručně jde build vždy spustit přes *Run workflow* (`workflow_dispatch`).
- **Práva:** ruleset „main – jen správce“ (push/merge do `main` jen role admin), ruleset pro `SL20*` zakazuje smazání a force-push; spolupracovníci (write) commitují do `SL<rok>`. Review probíhá v pull requestu `SL<rok>` → `main` (postup pro neprogramátory v README).
- **Nastavení v GitHubu:** repository secrets `CHS_PRAVIDLA_HOSTNAME` (hostname, případně s protokolem `sftp://…`; bez protokolu se doplní `ftp://`), `CHS_PRAVIDLA_USERNAME`, `CHS_PRAVIDLA_PASSWORD`; repository variable `CHS_PRAVIDLA_DIR` (cesta ke složce pravidel na serveru), volitelně `FTP_SSL` = `force` (výchozí, FTPS) nebo `allow`. Environment `produkce` s povinným schválením. Bez hostname nebo cesty workflow nahrání přeskočí; release do složky bez `pravidla_sl.html` skript zastaví (pojistka proti špatné cestě).

## Architecture

### Document structure

- `src/asciidoc/index.adoc` — landing page linking all documents
- `src/asciidoc/pravidla_sl.adoc` — main rules document, includes chapter files via `:includedir: pravidla_kapitoly`
- `src/asciidoc/pravidla_kapitoly/_*.adoc` — individual rule chapters (boulder, lead/difficulty, speed, disciplinary, protests, glossary, etc.)
- `src/asciidoc/provadeci_predpisy_*.adoc` — implementing regulations per league level (adults, youth 1st/2nd/3rd league, regional)
- `src/asciidoc/vyjimky_z_pravidel_*.adoc` — rule exemptions for specific youth leagues
- `src/asciidoc/souhrn_zmen_*.adoc` — annual change summaries

### Localization and theming

- `locale/_attributes.adoc` / `locale/_attributes-cs.adoc` — Czech i18n attributes (included at top of each document)
- `theme/chs-theme.yml` — PDF theme customization (headings, fonts)

### Key conventions

- Chapter files are prefixed with `_` (AsciiDoc include convention)
- All `.adoc` files set `:lang: cs` and include locale attributes as first lines
- Version/date injected via Maven properties (`revnumber`, `revdate`) or GitHub Actions
- PDF generation is handled by Docker workflow (Maven PDF execution is commented out in pom.xml)

## Žebříček závodníků (`src/asciidoc/zebricek/`)

Interaktivní žebříček ČHS (čisté HTML + JS, bez backendu): `index.html` + `data.json`. Maven ho jako statický soubor
zkopíruje do `target/generated-docs/zebricek/`, workflow ho nahraje s webem a index na něj odkazuje; při release se
archivuje s rootem do složky roku, takže každý ročník pravidel má svůj žebříček.

**Ručně neupravovat** — generuje se z interního toolu v lezeni-repo (`analyza-prostupnost-lig`, gitignorováno):
pipeline 48/64/77/53 (bodování v `scripts/_bodovani.py`), pak
`python scripts/85_zebricek_verejny.py --out D:/Pracovni/pravidla-chs/src/asciidoc/zebricek`.
Odkazy na metodiku a finální dokumenty roku se nastavují v tom skriptu (`METODIKA_URL`, `DOKUMENTY`).

PDF dokumenty ve stejné složce (`metodika_zebricku.pdf`, `zebricek_2026.pdf`, `omezeni_2027.pdf`) jsou na hlavičkovém
papíru ČHS 2026 (`src/docs/chs_hlavickovy_papir.py`, obrázky převzaté z oficiální šablony Wordu) a generují se z veřejné verze, aby seznam omezených
počítal stejný kód jako stránka:
`node scripts/86_omezeni_export.js <zebricek/index.html> <zebricek/data.json> data/processed/omezeni_2027_export.json`,
pak `python scripts/87_zebricek_pdf.py --out D:/Pracovni/pravidla-chs/src/asciidoc/zebricek` (docx → PDF přes MS Word).
Odkazují na ně index, prováděcí předpisy 2. a 3. ligy a souhrn změn.

## Formulář protestu (`src/docs/`)

Dvojjazyčný (CZ/EN) formulář **„Podání protestu na závodě ČHS / Appeal Form"** — jedna strana A4, hlavička s logem ČHS. Strukturou vychází z oficiálního IFSC Appeal Form, ale je přizpůsobený pravidlům ČHS (kapitola 9): **Kategorie** a **Skupina** jsou volná textová pole (ČHS má mnoho kategorií, na rozdíl od WC, kde jsou checkboxy), porotu tvoří Hlavní rozhodčí / Delegát ČHS / Hlavní stavěč.

Ve stejné složce je i **„Záznam o úrazu na akcích ČHS"** (jednojazyčně česky, ČHS hlavička + patička s kontakty, tečkované vyplňovací řádky) — generátor `build_uraz.py`, výstup `Zaznam_o_urazu_CHS.{docx,pdf}`. Stabilizovaná verze originálu `Záznam o úrazu.docx` (opravené překlepy: „jiné osoby", „preventivních opatření", „Kontakt na zákonného zástupce").

Dále je zde informační leták **„Protest na závodě ČHS – desatero nejen pro rodiče"** (1 strana A4, ČHS hlavička, 10 číslovaných bodů + červený rámeček o důsledcích chování rodiče/trenéra) — generátor `build_desatero_protesty.py`, výstup `Protest_desatero_rodice.{docx,pdf}`. Je to **výtah z pravidel** (kap. 3, 8, 9) pro doprovod závodníků: postup při změně hodnocení po prohlídce videa, lhůty a poplatky za protest, konečnost rozhodnutí odvolací poroty, karty a disciplinární komise. Každý bod cituje článek pravidel v závorce — **při změně pravidel je nutné čísla článků zkontrolovat**.

Soubory:
- `build_form.py` — generátor formuláře protestu (Python, [python-docx](https://python-docx.readthedocs.io/))
- `build_uraz.py` — generátor záznamu o úrazu (tentýž přístup, tab-leader tečkované linky)
- `build_desatero_protesty.py` — generátor desatera pro rodiče (rámečky přes 1buňkové tabulky se stínováním)
- `logo_chs_print.png` — logo do hlavičky, používají ho všechny tři generátory (vkládá se přímo do dokumentu; ostré a úsporné, 850 px, odstíny šedi)
- `logo_chs_hd.png` — zdrojové logo ve vysokém rozlišení (z něj je odvozené `logo_chs_print.png`)
- `Protest_formular_CHS.{docx,pdf}` — formulář protestu (editovatelný + finální PDF, 1 strana)
- `Zaznam_o_urazu_CHS.{docx,pdf}` — záznam o úrazu (1 strana)
- `Protest_desatero_rodice.{docx,pdf}` — desatero pro rodiče (1 strana)
- `Záznam o úrazu.docx` — originální předloha (vstup, needitujeme)

### Přegenerování

```bash
cd src/docs
python build_form.py            # → Protest_formular_CHS.docx   (vyžaduje: pip install -r requirements.txt)
python build_uraz.py            # → Zaznam_o_urazu_CHS.docx     (záznam o úrazu)
python build_desatero_protesty.py  # → Protest_desatero_rodice.docx (desatero pro rodiče)
```

Export do PDF (Windows + nainstalovaný Word, bez dalších závislostí) přes PowerShell:

```powershell
cd src/docs
$w = New-Object -ComObject Word.Application; $w.Visible = $false
$d = $w.Documents.Open("$PWD\Protest_formular_CHS.docx")
$d.SaveAs([ref]"$PWD\Protest_formular_CHS.pdf", [ref]17)   # 17 = wdFormatPDF
$d.Close($false); $w.Quit()
```

(Případně stačí `.docx` otevřít ve Wordu a dát Uložit jako → PDF.)

### Úpravy

- Popisky jsou dvojjazyčné přes pomocné funkce `bilabel()` / `bilabel_inline()` / `opts()` (CZ tučně + EN šedě kurzívou).
- **Odkazy na pravidla** v prohlášení a poznámkách pod čarou jsou navázané na kapitolu 9 (`pravidla_kapitoly/_protesty.adoc`): lhůta 5 min a podání Hl. rozhodčímu (9.1.3, 9.5.1), protestné 500 Kč a (ne)vrácení (9.7), konečnost rozhodnutí (9.6). **Při změně pravidel je nutné tyto texty ve `build_form.py` aktualizovat.**
- Stavy rozhodnutí: Přijat/Successful, Zamítnut/Unsuccessful, Neplatný/Invalid (9.1.4–9.1.5), Nerozhodnutelný/Undetermined (9.2.3).
- Layout je vyladěný na **1 stranu A4**. Když přidáš obsah a přeteče na 2. stranu, ubírej prázdné řádky v boxech (Doplňující informace / Zdůvodnění) nebo velikosti písma — viz historie laděním v komentářích.
