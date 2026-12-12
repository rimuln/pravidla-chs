# -*- coding: utf-8 -*-
"""Generátor formuláře 'Podání protestu na závodě ČHS / Appeal Form' (bilingvní CZ/EN)."""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_ALIGN_VERTICAL, WD_ROW_HEIGHT_RULE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.join(HERE, "logo_chs_print.png")  # ostré, úsporné (850px grayscale)

GREY = RGBColor(0x80, 0x80, 0x80)
BLACK = RGBColor(0x00, 0x00, 0x00)
LABEL_SHADE = "EFEFEF"
BOX = "☐"  # ☐

doc = Document()

# --- styly ---
normal = doc.styles["Normal"]
normal.font.name = "Calibri"
normal.font.size = Pt(9.5)
normal.paragraph_format.space_after = Pt(0)
normal.paragraph_format.space_before = Pt(0)

# --- okraje A4 ---
sec = doc.sections[0]
sec.page_height = Cm(29.7)
sec.page_width = Cm(21.0)
sec.top_margin = Cm(1.2)
sec.bottom_margin = Cm(1.0)
sec.left_margin = Cm(1.5)
sec.right_margin = Cm(1.5)


def shade(cell, hex_color=LABEL_SHADE):
    tcPr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear")
    sh.set(qn("w:fill"), hex_color)
    tcPr.append(sh)


def set_widths(table, widths):
    table.autofit = False
    table.allow_autofit = False
    for row in table.rows:
        for i, w in enumerate(widths):
            row.cells[i].width = w


def no_space(p):
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.space_before = Pt(1)
    return p


def bilabel(cell, cz, en, bold=True):
    """Popisek: CZ (tučně) + EN (šedě, menší) pod ním."""
    cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    p = cell.paragraphs[0]
    no_space(p)
    r = p.add_run(cz)
    r.bold = bold
    r.font.size = Pt(9)
    if en:
        r2 = p.add_run("\n" + en)
        r2.italic = True
        r2.font.color.rgb = GREY
        r2.font.size = Pt(7.5)


def opts(cell, items, label_cz=None, label_en=None):
    """Buňka s checkboxy: ☐ CZ / EN   ☐ ..."""
    cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    p = cell.paragraphs[0]
    no_space(p)
    first = True
    if label_cz:
        bilabel_inline(p, label_cz, label_en)
        first = False
    for cz, en in items:
        if not first:
            p.add_run("    ")
        first = False
        rb = p.add_run(BOX + " ")
        rb.font.size = Pt(11)
        rc = p.add_run(cz)
        rc.font.size = Pt(9)
        if en:
            re_ = p.add_run(" / " + en)
            re_.italic = True
            re_.font.color.rgb = GREY
            re_.font.size = Pt(8)


def bilabel_inline(p, cz, en):
    r = p.add_run(cz)
    r.bold = True
    r.font.size = Pt(9)
    if en:
        r2 = p.add_run(" / " + en)
        r2.italic = True
        r2.font.color.rgb = GREY
        r2.font.size = Pt(8)


def section_title(num, cz, en, note_cz=None, note_en=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(f"{num}. {cz}")
    r.bold = True
    r.font.size = Pt(11)
    r2 = p.add_run("  /  " + en)
    r2.bold = True
    r2.italic = True
    r2.font.color.rgb = GREY
    r2.font.size = Pt(9.5)
    if note_cz:
        r3 = p.add_run(f"   ({note_cz} / {note_en})")
        r3.italic = True
        r3.font.color.rgb = GREY
        r3.font.size = Pt(8)


# ======================= HLAVIČKA =======================
htbl = doc.add_table(rows=1, cols=2)
htbl.autofit = False
htbl.allow_autofit = False
hc = htbl.rows[0].cells
hc[0].width = Cm(5.0)
hc[1].width = Cm(13.0)
hc[0].vertical_alignment = WD_ALIGN_VERTICAL.CENTER
hc[1].vertical_alignment = WD_ALIGN_VERTICAL.CENTER
run = hc[0].paragraphs[0].add_run()
run.add_picture(LOGO, width=Cm(3.7))
tp = hc[1].paragraphs[0]
tp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
t1 = tp.add_run("PODÁNÍ PROTESTU NA ZÁVODĚ ČHS")
t1.bold = True
t1.font.size = Pt(15)
t2 = tp.add_run("\nAPPEAL FORM")
t2.bold = True
t2.italic = True
t2.font.color.rgb = GREY
t2.font.size = Pt(11)
doc.add_paragraph().paragraph_format.space_after = Pt(2)

# ======================= 1. OBECNÉ INFO =======================
section_title(1, "Obecné informace", "General Information", "povinné", "required")
t = doc.add_table(rows=4, cols=4)
t.style = "Table Grid"
set_widths(t, [Cm(3.6), Cm(5.4), Cm(3.6), Cm(5.4)])

# Řádek 1: Závod přes celou šířku + kompaktní disciplíny
bilabel(t.rows[0].cells[0], "Závod", "Competition")
zcell = t.rows[0].cells[1].merge(t.rows[0].cells[3])
zcell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
# řádek pro název závodu – prázdný, vzdušný prostor na ruční vyplnění
namep = zcell.paragraphs[0]
no_space(namep)
namep.paragraph_format.space_after = Pt(6)
# disciplíny – kompaktní řádek pod názvem
dp = zcell.add_paragraph()
no_space(dp)
rl = dp.add_run("Disciplína / ")
rl.bold = True
rl.font.size = Pt(8)
rl2 = dp.add_run("Discipline")
rl2.italic = True
rl2.font.color.rgb = GREY
rl2.font.size = Pt(7.5)
dp.add_run(":  ").font.size = Pt(8)
for cz, en in [("Boulder", None), ("Obtížnost", "Lead"), ("Rychlost", "Speed")]:
    rb = dp.add_run(BOX + " ")
    rb.font.size = Pt(9.5)
    rc = dp.add_run(cz)
    rc.font.size = Pt(8)
    if en:
        re_ = dp.add_run(" / " + en)
        re_.italic = True
        re_.font.color.rgb = GREY
        re_.font.size = Pt(7.5)
    dp.add_run("    ").font.size = Pt(8)
# vyšší řádek, aby měl název dost místa
t.rows[0].height = Cm(1.3)
t.rows[0].height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST

# Řádek 2: Datum a čas | hodnota | Kategorie | hodnota  (50/50)
bilabel(t.rows[1].cells[0], "Datum a čas", "Date and time")
no_space(t.rows[1].cells[1].paragraphs[0])
bilabel(t.rows[1].cells[2], "Kategorie", "Category")
no_space(t.rows[1].cells[3].paragraphs[0])
# Řádek 3: Skupina přes celou šířku
bilabel(t.rows[2].cells[0], "Skupina", "Group (if applicable)")
sval = t.rows[2].cells[1].merge(t.rows[2].cells[3])
no_space(sval.paragraphs[0])
# Řádek 4: Kolo přes celou šířku + checkboxy
bilabel(t.rows[3].cells[0], "Kolo", "Round")
kval = t.rows[3].cells[1].merge(t.rows[3].cells[3])
opts(kval, [("Kvalifikace", "Qualification"), ("Semifinále", "Semifinal"),
            ("Finále", "Final"), ("Jiné", "Other")])
# šedé popisky
for lc in (t.rows[0].cells[0], t.rows[1].cells[0], t.rows[1].cells[2],
           t.rows[2].cells[0], t.rows[3].cells[0]):
    shade(lc)

# ======================= 2. PROTEST =======================
section_title(2, "Protest", "Appeal / Challenge", "povinné", "required")

# Odvolatel
p = doc.add_paragraph()
no_space(p)
bilabel_inline(p, "Odvolatel", "Appellant")
ta = doc.add_table(rows=1, cols=2)
ta.style = "Table Grid"
set_widths(ta, [Cm(9.0), Cm(9.0)])
bilabel(ta.rows[0].cells[0], "Příjmení a jméno", "Last name")
bilabel(ta.rows[0].cells[1], "Oddíl / tým", "Team")

# Předmět
p = doc.add_paragraph()
no_space(p)
bilabel_inline(p, "Předmět protestu", "Subject")
p.add_run(" ").font.size = Pt(9)
sup = p.add_run("¹")  # ¹
sup.font.size = Pt(7)
sup.font.color.rgb = GREY

ts = doc.add_table(rows=3, cols=4)
ts.style = "Table Grid"
set_widths(ts, [Cm(6.5), Cm(4.5), Cm(3.0), Cm(4.0)])
bilabel(ts.rows[0].cells[0], "Příjmení a jméno", "Last name")
bilabel(ts.rows[0].cells[1], "Oddíl / tým", "Team")
bilabel(ts.rows[0].cells[2], "Startovní č.", "Bib")
opts(ts.rows[0].cells[3], [("Pro", "For"), ("Proti", "Against")])
bilabel(ts.rows[1].cells[0], "Cesta / boulder č.", "Route no.")
opts(ts.rows[1].cells[1], [("Top", "Top"), ("Chyt / zóna", "Hold/Zone")])
opts(ts.rows[1].cells[2], [("Plus", "Plus")])
opts(ts.rows[1].cells[3], [("Jiné", "Other")])
# řádek Požadovaný výsledek přes celou šířku
ts.rows[2].cells[0].merge(ts.rows[2].cells[3])
opts_cell = ts.rows[2].cells[0]
pp = opts_cell.paragraphs[0]
no_space(pp)
bilabel_inline(pp, "Požadovaný výsledek", "Desired outcome")
for _ in range(2):
    no_space(opts_cell.add_paragraph(""))
ts.rows[2].height = Cm(1.4)
ts.rows[2].height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST

# ======================= 3. DOPLŇUJÍCÍ INFO =======================
section_title(3, "Doplňující informace", "Supplementary Information")
t3 = doc.add_table(rows=1, cols=1)
t3.style = "Table Grid"
set_widths(t3, [Cm(18.0)])
cell = t3.rows[0].cells[0]
for _ in range(3):
    no_space(cell.add_paragraph(""))

# ======================= 4. PROHLÁŠENÍ A PODPIS =======================
section_title(4, "Prohlášení a podpis", "Declaration and signature", "povinné", "required")
decl = doc.add_paragraph()
no_space(decl)
rd = decl.add_run("Beru na vědomí, že protestné činí 500 Kč, hradí se Hlavnímu rozhodčímu při podání protestu "
                  "a v případě neuznání protestu se nevrací (čl. 9.7). Rozhodnutí odvolací poroty je konečné (čl. 9.6).")
rd.font.size = Pt(9)
rd2 = decl.add_run("\nI acknowledge that the appeal fee is CZK 500, payable to the Chief Judge upon filing, "
                   "and is non-refundable if the appeal is not upheld (Art. 9.7). The Appeal Jury's decision is final (Art. 9.6).")
rd2.italic = True
rd2.font.color.rgb = GREY
rd2.font.size = Pt(8)

sigp = doc.add_paragraph()
sigp.paragraph_format.space_before = Pt(8)
no_space(sigp)
rs = sigp.add_run("Podpis (odvolatel) / ")
rs.font.size = Pt(9)
rsi = sigp.add_run("Signature (Appellant)")
rsi.italic = True
rsi.font.color.rgb = GREY
rsi.font.size = Pt(8)
sigp.add_run(": _______________________________      ").font.size = Pt(9)
rt = sigp.add_run("Datum a čas / ")
rt.font.size = Pt(9)
rti = sigp.add_run("Date/Time (hh:mm)")
rti.italic = True
rti.font.color.rgb = GREY
rti.font.size = Pt(8)
sigp.add_run(": ____________________").font.size = Pt(9)

# ======================= 5. ROZHODNUTÍ =======================
section_title(5, "Rozhodnutí", "Decision", "vyplní odvolací porota", "to be completed by the Appeal Jury")
dec = doc.add_paragraph()
no_space(dec)
opts(dec_cell := doc.tables[-1] if False else None, []) if False else None
# checkboxy stavů
for cz, en, sep in [("Přijat", "Successful", True), ("Zamítnut", "Unsuccessful", True),
                    ("Neplatný", "Invalid", True), ("Nerozhodnutelný", "Undetermined", False)]:
    rb = dec.add_run(BOX + " ")
    rb.font.size = Pt(11)
    rc = dec.add_run(cz)
    rc.font.size = Pt(9)
    re_ = dec.add_run(" / " + en)
    re_.italic = True
    re_.font.color.rgb = GREY
    re_.font.size = Pt(8)
    if sep:
        dec.add_run("        ")
sup2 = dec.add_run("  ²")
sup2.font.size = Pt(7)
sup2.font.color.rgb = GREY

# zdůvodnění
zp = doc.add_paragraph()
zp.paragraph_format.space_before = Pt(3)
no_space(zp)
bilabel_inline(zp, "Zdůvodnění rozhodnutí odvolací poroty", "Reasoning of the Appeal Jury")
t5 = doc.add_table(rows=1, cols=1)
t5.style = "Table Grid"
set_widths(t5, [Cm(18.0)])
cell = t5.rows[0].cells[0]
for _ in range(3):
    no_space(cell.add_paragraph(""))

# podpisy poroty
sp = doc.add_paragraph()
sp.paragraph_format.space_before = Pt(4)
no_space(sp)
bilabel_inline(sp, "Podpisy členů odvolací poroty", "Signatures of the Appeal Jury")
tj = doc.add_table(rows=2, cols=3)
tj.style = "Table Grid"
set_widths(tj, [Cm(6.0), Cm(6.0), Cm(6.0)])
bilabel(tj.rows[0].cells[0], "Hlavní rozhodčí", "Chief Judge")
bilabel(tj.rows[0].cells[1], "Delegát ČHS", "ČHS Delegate")
bilabel(tj.rows[0].cells[2], "Hlavní stavěč", "Chief Routesetter")
for c in tj.rows[0].cells:
    shade(c)
for c in tj.rows[1].cells:
    no_space(c.paragraphs[0])
    c.add_paragraph("")  # prostor na podpis

# ======================= POZNÁMKY =======================
fn = doc.add_paragraph()
fn.paragraph_format.space_before = Pt(8)
no_space(fn)
notes = [
    ("¹ Protest podává písemně Hlavnímu rozhodčímu vedoucí týmu, v jeho nepřítomnosti soutěžící (čl. 9.1.3, 9.5.1). "
     "Protest proti uveřejněným výsledkům je nutné podat do 5 minut od vyhlášení umístění (čl. 9.5.1); "
     "proti ukončení pokusu před zahájením pokusu dalšího soutěžícího (čl. 9.4).",
     "An appeal is filed in writing to the Chief Judge by the team manager, or the competitor in their absence "
     "(Art. 9.1.3, 9.5.1). An appeal against published results must be filed within 5 minutes of the placings "
     "being announced (Art. 9.5.1); against an attempt termination before the next competitor starts (Art. 9.4)."),
    ("² Přijat = protest uznán, protestné se vrací (čl. 9.6, 9.7); Zamítnut = neuznán, protestné se nevrací (čl. 9.7); "
     "Neplatný (čl. 9.1.4–9.1.5) a Nerozhodnutelný (čl. 9.2.3) = formulář se vrací a protestné se neplatí.",
     "Successful = appeal upheld, fee refunded (Art. 9.6, 9.7); Unsuccessful = not upheld, fee not refunded (Art. 9.7); "
     "Invalid (Art. 9.1.4–9.1.5) and Undetermined (Art. 9.2.3) = form returned, no fee charged."),
]
for cz, en in notes:
    r = fn.add_run(cz + "\n")
    r.font.size = Pt(7.5)
    r.font.color.rgb = GREY
    r2 = fn.add_run(en + "\n")
    r2.italic = True
    r2.font.size = Pt(7)
    r2.font.color.rgb = GREY

out = os.path.join(HERE, "Protest_formular_CHS.docx")
doc.save(out)
print("Saved:", out)
