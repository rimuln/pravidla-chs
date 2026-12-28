# -*- coding: utf-8 -*-
"""Generátor jednostránkového letáku „Protest na závodě ČHS – desatero nejen pro rodiče".

Výtah z Pravidel sportovního lezení ČHS 2027 (kap. 3, 8 a 9) pro rodiče a doprovod:
co dělat, když hlavní rozhodčí po prohlídce videozáznamu změní hodnocení závodníka,
jak a s kým se podává protest, proč je rozhodnutí odvolací poroty konečné a co hrozí
za nevhodné chování rodiče nebo trenéra.

Odkazy na články pravidel je nutné při změně pravidel zkontrolovat – viz CLAUDE.md.
Layout je vyladěný na 1 stranu A4; přidáš-li obsah, uber odsazení nebo velikost písma.
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.enum.table import WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.join(HERE, "logo_chs_print.png")

GREY = RGBColor(0x80, 0x80, 0x80)
DARK = RGBColor(0x33, 0x33, 0x33)
RED = RGBColor(0xA6, 0x1B, 0x1B)

doc = Document()

normal = doc.styles["Normal"]
normal.font.name = "Calibri"
normal.font.size = Pt(9.5)
normal.font.color.rgb = DARK
normal.paragraph_format.space_after = Pt(0)
normal.paragraph_format.space_before = Pt(0)

sec = doc.sections[0]
sec.page_height = Cm(29.7)
sec.page_width = Cm(21.0)
sec.top_margin = Cm(2.7)      # prostor pro záhlaví s logem
sec.bottom_margin = Cm(1.6)   # prostor pro zápatí s kontaktem
sec.left_margin = Cm(1.5)
sec.right_margin = Cm(1.5)
sec.header_distance = Cm(0.6)
sec.footer_distance = Cm(0.5)


def ref(p, text):
    """Odkaz na článek pravidel – malé šedé kurzívou."""
    r = p.add_run(" (" + text + ")")
    r.italic = True
    r.font.size = Pt(8)
    r.font.color.rgb = GREY
    return r


def point(num, lead, text, rules=None, indent=0.75):
    """Číslovaný bod: tučný úvod + text + odkaz na pravidla."""
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.left_indent = Cm(indent)
    pf.first_line_indent = Cm(-indent)
    pf.space_after = Pt(4)
    pf.tab_stops.add_tab_stop(Cm(indent), WD_TAB_ALIGNMENT.LEFT)
    rn = p.add_run("%s.\t" % num)
    rn.bold = True
    rl = p.add_run(lead + " ")
    rl.bold = True
    p.add_run(text)
    if rules:
        ref(p, rules)
    return p


def bullet(container, lead, text, rules=None, indent=0.45):
    """Odrážka uvnitř rámečku."""
    p = container.add_paragraph()
    pf = p.paragraph_format
    pf.left_indent = Cm(indent)
    pf.first_line_indent = Cm(-indent)
    pf.space_after = Pt(2.5)
    pf.tab_stops.add_tab_stop(Cm(indent), WD_TAB_ALIGNMENT.LEFT)
    p.add_run("•\t")
    if lead:
        rl = p.add_run(lead + " ")
        rl.bold = True
    p.add_run(text)
    if rules:
        ref(p, rules)
    return p


def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tcPr.append(shd)


def cell_margins(cell, top=100, start=140, bottom=100, end=140):
    """Vnitřní okraje buňky v twips (1/20 bodu)."""
    tcPr = cell._tc.get_or_add_tcPr()
    mar = OxmlElement("w:tcMar")
    for tag, val in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        el = OxmlElement("w:" + tag)
        el.set(qn("w:w"), str(val))
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    tcPr.append(mar)


def box(fill="F2F2F2"):
    """Jednobuňkový rámeček přes celou šířku sazby."""
    t = doc.add_table(rows=1, cols=1)
    t.autofit = False
    t.allow_autofit = False
    c = t.rows[0].cells[0]
    c.width = Cm(18.0)
    shade(c, fill)
    cell_margins(c)
    c.paragraphs[0]._p.getparent().remove(c.paragraphs[0]._p)  # zahodit prázdný odstavec
    return c


def boxtitle(container, text, color=None):
    p = container.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(10)
    r.font.color.rgb = color or DARK
    return p


def spacer(pts=6):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.space_before = Pt(0)
    p.add_run("").font.size = Pt(pts)


# ===== ZÁHLAVÍ: logo vlevo, titul vpravo =====
header = sec.header
htbl = header.add_table(rows=1, cols=2, width=Cm(18.0))
htbl.autofit = False
htbl.allow_autofit = False
hc = htbl.rows[0].cells
hc[0].width = Cm(6.0)
hc[1].width = Cm(12.0)
hc[0].vertical_alignment = WD_ALIGN_VERTICAL.CENTER
hc[1].vertical_alignment = WD_ALIGN_VERTICAL.CENTER
lp = hc[0].paragraphs[0]
lp.paragraph_format.space_after = Pt(0)
lp.add_run().add_picture(LOGO, width=Cm(4.2))
tp = hc[1].paragraphs[0]
tp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
tp.paragraph_format.space_after = Pt(0)
t1 = tp.add_run("PROTEST NA ZÁVODĚ ČHS")
t1.bold = True
t1.font.size = Pt(16)
t2 = tp.add_run("\ndesatero nejen pro rodiče")
t2.bold = True
t2.italic = True
t2.font.color.rgb = GREY
t2.font.size = Pt(10.5)
hp0 = header.paragraphs[0]
hp0.paragraph_format.space_after = Pt(0)
hp0.paragraph_format.space_before = Pt(0)

# ===== ZÁPATÍ =====
footer = sec.footer
fp = footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
fp.paragraph_format.space_before = Pt(0)
for i, ln in enumerate([
    "Výtah z Pravidel sportovního lezení ČHS 2027, kapitoly 3, 8 a 9 – plné znění: www.horosvaz.cz/pravidla-sportovniho-lezeni",
    "Český horolezecký svaz, Nádražní 29/21, 150 00 Praha 5 – Smíchov, info@horosvaz.cz",
]):
    r = fp.add_run(("\n" if i else "") + ln)
    r.font.size = Pt(7.5)
    r.font.color.rgb = GREY

# ===================== ÚVOD =====================
intro = box("EDF2F7")
ip = intro.add_paragraph()
ip.paragraph_format.space_after = Pt(0)
r = ip.add_run("Situace: ")
r.bold = True
ip.add_run(
    "rozhodčí u stěny zapíše hodnocení a sporný moment si u výsledku označí. Hlavní rozhodčí ho pak ověří "
    "z oficiálního videozáznamu a hodnocení potvrdí, nebo změní – i v neprospěch závodníka. Není to chyba ani "
    "„přepisování výsledků“, ale postup, který pravidla přímo předepisují"
)
ref(ip, "3.14, 4.12, 5.13")
ip.add_run(". Nesouhlasíte-li s výsledkem, platí následující:")

spacer(5)

# ===================== DESATERO =====================
point(1, "Počkejte na oficiální výsledkovou listinu.",
      "Průběžná čísla na obrazovce, v mobilní aplikaci ani slovo rozhodčího u stěny nejsou konečná. "
      "Platí až výsledková listina zveřejněná a podepsaná hlavním rozhodčím – teprve od jejího vyhlášení běží lhůta.",
      "3.15.1, 9.5.1")

point(2, "Na protest máte 5 minut.",
      "Protest proti umístění a výsledku daného kola je nutné podat nejpozději do 5 minut od vyhlášení oficiálních "
      "výsledků. Později už protest podat nelze a výsledek je uzavřený.",
      "9.5.1")

point(3, "Jde-li o ukončení pokusu přímo při lezení, protestuje se okamžitě.",
      "Závodník může protestovat ústně a bez poplatku, doprovod jen písemně, a to do zahájení pokusu dalšího závodníka "
      "(v boulderu do konce následující rotace). Do rozhodnutí nesmí závodník opustit soutěžní prostor, jinak přijde "
      "o další pokusy.",
      "9.4")

point(4, "Protest podává vedoucí týmu, písemně.",
      "Jako rodič ho můžete podat pouze tehdy, jste-li vedoucím týmu závodníka nebo registrovaným oficiálním doprovodem. "
      "Není-li vedoucí týmu přítomen, podá protest sám závodník.",
      "9.1.3.b, 9.5.1")

point(5, "Komunikujete výhradně s hlavním rozhodčím.",
      "Jemu se protest podává, jemu se platí protestné a on oznamuje rozhodnutí. Traťový a boulderový rozhodčí, stavěči, "
      "výsledkový servis ani pořadatel o výsledku nerozhodují – nemá smysl je přesvědčovat.",
      "1.5.1.a, 9.5.1")

point(6, "Použijte formulář a uveďte konkrétní článek pravidel.",
      "Protest musí být česky, na formuláři ČHS (nebo na papíru se stejnými údaji), podepsaný, se jménem závodníka "
      "a s článkem pravidel, který byl podle vás porušen. Bez toho může být rovnou označen jako neplatný.",
      "9.1.1–9.1.5")

point(7, "Protestné je 500 Kč, v 2. a 3. lize mládeže 100 Kč.",
      "Platí se hlavnímu rozhodčímu současně s podáním protestu. Je-li protest uznán, peníze se vracejí; není-li uznán, "
      "propadají. U neplatného i „nerozhodnutelného“ protestu a u protestu proti bezpečnosti se poplatek neplatí.",
      "9.7, 9.1.5, 9.2.3, 9.3.1")

point(8, "Rozhoduje odvolací porota, ne jeden člověk.",
      "Tvoří ji hlavní rozhodčí, delegát ČHS a hlavní stavěč; pokud sporné rozhodnutí udělal hlavní rozhodčí, rozhoduje "
      "porota bez něj. U sporného chytu si pustí videozáznam pokusu jen daného závodníka.",
      "9.2.2, 9.5.2")

point(9, "Video vidí jen porota.",
      "Záznam si smí pustit jen hlavní rozhodčí, pomocní rozhodčí, hlavní stavěč a delegát ČHS; rodič ani trenér na jeho "
      "přehrání nárok nemá a video z mobilu není důkaz. Jsou-li důkazy neprůkazné nebo se porota neshodne jednomyslně, "
      "protest je „nerozhodnutelný“ a platí původní rozhodnutí.",
      "3.14.4, 9.2.3")

point(10, "Rozhodnutí odvolací poroty je konečné.",
      "Nepodléhá dalšímu protestu ani odvolání. Neuznaným protestem věc končí – výsledek nezmění pořadatel, komise "
      "soutěžního lezení ani disciplinární komise ČHS. Ta neřeší hodnocení výkonu, ale provinění osob; odvolat se k ní "
      "proti výsledku nelze.",
      "9.6.1, 8.1.3")

spacer(6)

# ===================== CHOVÁNÍ =====================
b = box("FBEDED")
boxtitle(b, "CHOVÁNÍ RODIČE A TRENÉRA SE PŘENÁŠÍ NA ZÁVODNÍKA", RED)

bullet(b, "Rodič i trenér jsou členy týmu.",
       "Hlavní rozhodčí je oprávněn diskvalifikovat kteréhokoli člena týmu a vedoucí týmu odpovídá za chování celého "
       "týmu. Za chování dospělého tak může doplatit i závodník.",
       "8.3.1, slovník pojmů")

bullet(b, "Do soutěžního prostoru nemáte přístup.",
       "Rodiče patří do prostoru pro diváky, trenéři nanejvýš do izolační a rozcvičovací zóny. Hlavní rozhodčí může "
       "kohokoli, kdo jedná v rozporu s pravidly, vykázat a do vyklizení závod přerušit.",
       "3.8.1, 8.6.1")

bullet(b, "Žlutá karta",
       "za nesportovní chování, urážlivé výrazy nebo neuposlechnutí pokynů činovníků. Doprovod se žlutou kartou ztrácí "
       "po zbytek závodu přístup do všech zón soutěžního prostoru; dvě žluté karty jedné osoby na jedné akci znamenají "
       "diskvalifikaci za chování, třetí žlutá karta v sezoně zákaz startu na dalším rankingovém závodě.",
       "8.2, 8.4.2.e, 8.5.2")

bullet(b, "Červená karta – diskvalifikace za chování (DQB)",
       "za hrubé, výhružné nebo násilné chování vůči rozhodčím, pořadatelům, členům týmů i komukoli dalšímu, a to i mimo "
       "soutěžní prostor – v celém dějišti závodu i na ubytování. Znamená okamžité vyloučení ze všech akcí dané soutěže.",
       "8.4.1–8.4.3")

bullet(b, "Následuje disciplinární komise ČHS.",
       "Hlavní rozhodčí předá písemné vyjádření vedoucímu týmu a případ může postoupit dál. Komise ukládá napomenutí, "
       "důtku, pokutu, zastavení činnosti až vyloučení ze svazu.",
       "8.1.3, 8.4.1")

spacer(4)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Nejlepší protest je ten, který není potřeba: mluvte s trenérem, ne s rozhodčím u stěny, "
              "a rozhodnutí porotě nechte. Děkujeme!")
r.italic = True
r.font.size = Pt(8.5)
r.font.color.rgb = GREY

out = os.path.join(HERE, "Protest_desatero_rodice.docx")
doc.save(out)
print("Saved:", out)
