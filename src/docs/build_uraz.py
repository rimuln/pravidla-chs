# -*- coding: utf-8 -*-
"""Generátor formuláře „Záznam o úrazu na akcích ČHS" (jednojazyčně česky).

Vychází z originálu `Záznam o úrazu.docx`, ale ve stabilizované, regenerovatelné
podobě: ČHS hlavička (logo) + šedá patička s kontakty, konzistentní typografie,
tečkované vyplňovací řádky přes tab-leader, opravené překlepy z originálu
(„ososby“→„osoby“, duplicitní popisek kontaktu na zákonného zástupce,
„preventivní“→„preventivních“).
"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.enum.table import WD_ALIGN_VERTICAL

HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.join(HERE, "logo_chs_print.png")  # ostré, úsporné (850px grayscale, ~469 DPI @4.6cm)

GREY = RGBColor(0x80, 0x80, 0x80)
RIGHT = Cm(18.0)
BOX = "☐"

doc = Document()

normal = doc.styles["Normal"]
normal.font.name = "Calibri"
normal.font.size = Pt(10.5)
normal.paragraph_format.space_after = Pt(0)
normal.paragraph_format.space_before = Pt(0)

sec = doc.sections[0]
sec.page_height = Cm(29.7)
sec.page_width = Cm(21.0)
sec.top_margin = Cm(3.0)      # prostor pro záhlaví s logem
sec.bottom_margin = Cm(2.0)   # prostor pro zápatí s kontaktem
sec.left_margin = Cm(1.5)
sec.right_margin = Cm(1.5)
sec.header_distance = Cm(0.6)
sec.footer_distance = Cm(0.5)


def _line_format(p, gap_after=4):
    pf = p.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(gap_after)
    return p


def field(label, end=RIGHT, gap_after=9):
    """Popisek + tečkovaná linka do pozice `end`."""
    p = doc.add_paragraph()
    _line_format(p, gap_after)
    p.paragraph_format.tab_stops.add_tab_stop(end, WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
    r = p.add_run(label + ":")
    r.bold = True
    p.add_run("  \t")
    return p


def multifield(parts, gap_after=9):
    """Více popisků na řádku, každý s tečkovanou linkou do dané pozice.
    parts = [(popisek, pozice_cm), ...]"""
    p = doc.add_paragraph()
    _line_format(p, gap_after)
    pf = p.paragraph_format
    for _, pos in parts:
        pf.tab_stops.add_tab_stop(Cm(pos), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
    for label, _ in parts:
        r = p.add_run(label + ":")
        r.bold = True
        p.add_run("  \t")
    return p


def bigfield(label, extra_lines=2, gap_after=9):
    """Popisek + první linka, pak další prázdné tečkované řádky."""
    field(label, gap_after=4)
    for i in range(extra_lines):
        p = doc.add_paragraph()
        _line_format(p, gap_after if i == extra_lines - 1 else 4)
        p.paragraph_format.tab_stops.add_tab_stop(RIGHT, WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
        p.add_run("\t")


def checkfield(label, options, gap_after=9):
    p = doc.add_paragraph()
    _line_format(p, gap_after)
    r = p.add_run(label + ":   ")
    r.bold = True
    for i, opt in enumerate(options):
        if i:
            p.add_run("        ")
        rb = p.add_run(BOX + " ")
        rb.font.size = Pt(12)
        p.add_run(opt)
    return p


def spacer(pts=6):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.space_before = Pt(0)
    p.add_run("").font.size = Pt(pts)


# ===== ZÁHLAVÍ: logo vlevo, titul vpravo (jako u protestu) – ve Word header =====
header = sec.header
htbl = header.add_table(rows=1, cols=2, width=Cm(18.0))
htbl.autofit = False
htbl.allow_autofit = False
hc = htbl.rows[0].cells
hc[0].width = Cm(7.0)
hc[1].width = Cm(11.0)
hc[0].vertical_alignment = WD_ALIGN_VERTICAL.CENTER
hc[1].vertical_alignment = WD_ALIGN_VERTICAL.CENTER
lp = hc[0].paragraphs[0]
lp.paragraph_format.space_after = Pt(0)
lp.add_run().add_picture(LOGO, width=Cm(4.6))
tp = hc[1].paragraphs[0]
tp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
tp.paragraph_format.space_after = Pt(0)
t1 = tp.add_run("ZÁZNAM O ÚRAZU")
t1.bold = True
t1.font.size = Pt(16)
t2 = tp.add_run("\nna akcích Českého horolezeckého svazu")
t2.bold = True
t2.italic = True
t2.font.color.rgb = GREY
t2.font.size = Pt(10.5)
# povinný prázdný odstavec záhlaví – minimalizovat
hp0 = header.paragraphs[0]
hp0.paragraph_format.space_after = Pt(0)
hp0.paragraph_format.space_before = Pt(0)

# ===== ZÁPATÍ: kontakt na svaz – ve Word footer =====
footer = sec.footer
fp = footer.paragraphs[0]
fp.paragraph_format.space_before = Pt(0)
for i, ln in enumerate([
    "Český horolezecký svaz, IČ: 00460001",
    "Nádražní 29/21, 150 00 Praha 5 – Smíchov",
    "Tel.: +420 273 136 385, e-mail: info@horosvaz.cz, www.horosvaz.cz",
]):
    r = fp.add_run(("\n" if i else "") + ln)
    r.font.size = Pt(8)
    r.font.color.rgb = GREY

# ===================== ÚDAJE =====================
multifield([("Datum úrazu", 6.0), ("Čas", 9.5), ("Místo", 18.0)])
field("Akce ČHS")
field("Jméno a příjmení zraněného")
field("Datum narození")
field("Místo trvalého pobytu zraněného")
field("Kontakt na zraněného – telefon, e-mail")
field("Zákonný zástupce – jméno a příjmení")
field("Kontakt na zákonného zástupce – telefon, e-mail")
multifield([("Zákonný zástupce vyrozuměn dne", 7.5), ("čas", 11.0), ("způsob", 18.0)])
field("Jména a příjmení svědků")
field("Zraněná část těla")
bigfield("Popis události", extra_lines=2)
field("Předpokládaná příčina úrazu")
checkfield("Lze předpokládat zavinění zraněného nebo jiné osoby?", ["ANO", "NE"])
bigfield("Návrh preventivních opatření", extra_lines=1)

spacer(8)

# ===================== SEPSÁNÍ + PODPISY =====================
field("Záznam sepsal – jméno a příjmení")
field("Funkce na akci ČHS")
multifield([("V místě", 6.0), ("dne", 10.0), ("podpis", 18.0)])
spacer(6)
field("Podpis zraněného (pokud to jeho stav umožňuje)")
field("Podpis zákonného zástupce")

out = os.path.join(HERE, "Zaznam_o_urazu_CHS.docx")
doc.save(out)
print("Saved:", out)
