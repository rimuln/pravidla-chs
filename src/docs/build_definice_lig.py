# -*- coding: utf-8 -*-
"""Generátor přehledu „Definice úrovní ligových soutěží ČHS 2027“ (A4 na šířku, 1 strana na úroveň).

Aktualizace dokumentu ČHS z dubna 2025 (https://www.horosvaz.cz/res/archive/489/095595.pdf).
Texty vycházejí z prováděcích předpisů v src/asciidoc – při jejich změně je nutné tabulku zkontrolovat.
"""
import os
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.join(HERE, "logo_chs_print.png")
OUT = os.path.join(HERE, "Definice_urovni_soutezi_CHS_2027.docx")
WEB = "https://www.horosvaz.cz/pravidla-sportovniho-lezeni/"
KAT = ["U9", "U11", "U13", "U15", "U17", "U19", "U21", "Dospělí"]
W_LABEL, W_SUB, W_R, W_RESP = 4.8, 0.92, 1.7, 5.2
N = 19  # popisek + 8×2 (B, O) + R + odpovědná osoba

ZP, RU, KA = "Zapletalová Adéla", "Růžičková Kateřina", "Kaftanová Barbora"
NA, SDS, PO = "Návrat Lumír", "Sekce domácích soutěží ČHS", "pořadatel"
SZ = "sportovec / zákonný zástupce"
PROP = "dle pokynů pořadatele (v propozicích)"
NE = "není možná"
REG_OL = "předregistrační systém Výsledkového servisu, nebo vlastní systém pořadatele (dle propozic)"
LIC = ("Závodní registrace (licence)", "povinná; nevztahuje se na sportovce bez českého občanství", "oddíl")
BEZ_LIC = ("Závodní registrace (licence)", "není požadována", "X")
ONLINE = ("Registrace – oddíloví členové", "elektronicky přes modul Předseda (ČHS); předregistrační systém Výsledkového servisu pro individuální přihlášky", "oddíl; závodník")
PROHLIDKA = ("Zdravotní prohlídka", "platná v den závodu, zadaná v modulu Předseda; prohlášení nestačí", SZ + "; oddíl")
VRACENI = "převodem; žádost podat nejpozději do půlnoci 7. dne po závodě"
VYSL = [("Výsledky – zpracování", "pouze přes program „Výsledkový servis“ od L&M Návratovi", NA),
        ("Výsledky – import", "automaticky (API VS → Vizus)", NA)]
SEZNAM = WEB + "zebricek/omezeni_2027.pdf"

# (název, podtitul, neorganizované sloupce, označení sloupce R, řádky)
LIGY = [
    ("1. liga / ČP", "Český pohár do 15 let (U11–U15) · Český pohár mládeže (U17–U21) · Český pohár dospělých", {"U9"}, "R", [
        ("Členství ČHS", "musí být členem ČHS v oddíle; neplatí pro cizince turisty", "oddíl"),
        LIC, ONLINE,
        ("Registrace – individuální členové", NE, "X"),
        ("Registrace – nečlenové", NE, "X"),
        ("Registrace – cizinci turisti", "předregistrační systém Výsledkového servisu pro individuální přihlášky; ne na MČR U11, U13 a U15", "závodník"),
        ("Registrace – začátek", "nejdříve 19 dní před závodem, zpravidla v pondělí od 12:00", ZP),
        ("Registrace – konec", "6 dní před závodem, zpravidla v neděli ve 23:59; uvedeno v detailu závodu na webu ČHS", ZP),
        ("Registrace – po termínu", NE, "X"),
        ("Registrace – na závodě", NE, "X"),
        ("Startovné – Češi, cizinci s pobytem", "500 Kč předem, úhrada do 6 hodin po uzavření předregistrace; nelze platit v hotovosti", "Trávníková Ivana"),
        ("Startovné – cizinci turisti", "1000 Kč nebo 40 € předem na účet; nelze platit v hotovosti", "Hofmanová Martina"),
        ("Startovné – vrácení", VRACENI, ZP),
        PROHLIDKA,
        ("Propozice", "generují se automaticky + koordinátor soutěže ve spolupráci s TD, HR a pořadatelem", ZP),
        ("Žebříček ČHS, ranking", "výsledky se započítávají do rankingu seriálu a do žebříčku ČHS", NA),
        *VYSL,
        ("Omezení závodníků", "není zavedeno", SDS),
        ("Prováděcí předpisy", WEB + "provadeci_predpisy_dospeli.html\n" + WEB + "provadeci_predpisy_mladez_1_liga.html", SDS),
    ]),
    ("2. liga", "seriál závodů v jednotlivých disciplínách · kategorie U21 zahrnuje i U19", {"U9", "Dospělí", "R"}, "R", [
        ("Členství ČHS", "musí být členem ČHS v oddíle", "oddíl"),
        LIC, ONLINE,
        ("Registrace – individuální členové", NE, "X"),
        ("Registrace – nečlenové", NE, "X"),
        ("Registrace – cizinci turisti", NE, "X"),
        ("Registrace – začátek", "nejdříve 19 dní před závodem", RU),
        ("Registrace – konec", "6 dní před závodem, v neděli 23:59; uvedeno v detailu závodu na webu ČHS", RU),
        ("Registrace – po termínu", "pouze se souhlasem koordinátora a pořadatele", RU),
        ("Registrace – na závodě", NE, "X"),
        ("Startovné – Češi, cizinci s pobytem", "500 Kč předem: přes modul Předseda na účet ČHS (pořadatel fakturuje ČHS), individuální přihláška na účet pořadatele;\n800 Kč při platbě na místě", PO),
        ("Startovné – cizinci turisti", "X", "X"),
        ("Startovné – vrácení", VRACENI, PO),
        PROHLIDKA,
        ("Propozice", "nejméně 20 dní před závodem; koordinátor ve spolupráci s TD, HR a pořadatelem", RU + "; " + PO),
        ("Žebříček ČHS, ranking", "výsledky se započítávají do rankingu seriálu a do žebříčku ČHS", NA),
        *VYSL,
        ("Omezení závodníků", "závodník s omezením pro 2. a 3. ligu nesmí v dané disciplíně startovat, ani mimo soutěž\n" + SEZNAM, SDS),
        ("Prováděcí předpisy", WEB + "provadeci_predpisy_mladez_2_liga.html", SDS),
    ]),
    ("3. liga", "samostatné závody, netvoří seriál", {"R"}, "R", [
        ("Členství ČHS", "musí být členem ČHS", "oddíl; závodník"),
        BEZ_LIC,
        ("Registrace – členové se zdravotní prohlídkou v systému ČHS", "online v předregistračním systému Výsledkového servisu (odkaz v kalendáři závodů na webu ČHS)\n= garantované místo", NA + "; " + PO),
        ("Registrace – členové bez zdravotní prohlídky v systému ČHS", "pouze na místě v den závodu, se souhlasem pořadatele a s podepsaným prohlášením pro daný závod\n= negarantované místo", PO),
        ("Registrace – nečlenové", "není možná; mohou startovat v oblastních ligách", "X"),
        ("Registrace – cizinci turisti", "není možná; mohou startovat v oblastních ligách", "X"),
        ("Registrace – začátek", "nejdříve 19 dní před závodem", RU + "; " + PO),
        ("Registrace – konec", "nejpozději ve středu v týdnu před závodem; uvedeno v detailu závodu na webu ČHS", RU + "; " + PO),
        ("Registrace – po termínu", "online jako náhradník", RU + "; " + PO),
        ("Registrace – na závodě", "jen členové ČHS, se souhlasem pořadatele = negarantované místo", PO),
        ("Startovné – Češi, cizinci s pobytem", "dle propozic; doporučeno 300 Kč při předregistraci, 400 Kč na místě", PO),
        ("Startovné – cizinci turisti", "X", "X"),
        ("Startovné – vrácení", "v kompetenci pořadatele", PO),
        ("Zdravotní prohlídka", "online registrace: platná prohlídka zadaná v systému ČHS\nregistrace na místě bez prohlídky v systému: prohlášení platné jen pro daný závod (za nezletilé podepisuje zákonný zástupce)", SZ + "; " + PO),
        ("Propozice", "nejméně 20 dní před závodem", RU + "; " + PO),
        ("Žebříček ČHS", "výsledky se započítávají do žebříčku ČHS (kromě kategorie U9)", NA),
        *VYSL,
        ("Omezení závodníků", "nesmí startovat, ani mimo soutěž: závodníci na seznamu omezených (v dané disciplíně),\nčlenové SPS, SCM, VSCM a výběru reprezentace\n" + SEZNAM, SDS),
        ("Prováděcí předpisy", WEB + "provadeci_predpisy_mladez_3_liga.html", SDS),
    ]),
    ("Oblastní ligy", "samostatné závody, nezapočítávají se do žebříčku ČHS", set(), "R/K", [
        ("Členství ČHS", "členové i nečlenové ČHS", "oddíl; zákonný zástupce"),
        BEZ_LIC,
        *[("Registrace – " + x, REG_OL, PO) for x in ("oddíloví členové", "individuální členové", "nečlenové", "cizinci turisti")],
        *[("Registrace – " + x, PROP, PO) for x in ("začátek", "konec")],
        ("Registrace – po termínu", "dle rozhodnutí pořadatele", PO),
        ("Registrace – na závodě", "jen se souhlasem pořadatele = negarantované místo", PO),
        ("Startovné – Češi, cizinci s pobytem", PROP, PO),
        ("Startovné – cizinci turisti", PROP, PO),
        ("Startovné – vrácení", "v kompetenci pořadatele", PO),
        ("Zdravotní prohlídka", "platná zdravotní prohlídka, nebo podepsané prohlášení o zdravotní způsobilosti\n(za nezletilé podepisuje zákonný zástupce)", SZ + "; " + PO),
        ("Propozice", "nejméně 20 dní před závodem", KA + "; " + PO),
        ("Žebříček ČHS", "nezapočítává se", "X"),
        ("Výsledky – zpracování", "zajišťuje pořadatel; může využít aplikaci ČHS", PO),
        ("Výsledky – předání", "ve formátu XLSX koordinátorovi soutěže do 72 hodin po závodě", KA + "; " + PO),
        ("Omezení závodníků", "není zavedeno", SDS),
        ("Prováděcí předpisy", WEB + "provadeci_predpisy_mladez_oblastni_liga.html", SDS),
    ]),
]


def prop(parent, tag, **attrs):
    el = OxmlElement(tag)
    for k, v in attrs.items():
        el.set(qn("w:" + k), v)
    parent.append(el)


def put(cell, text, bold=False, size=8, align=WD_ALIGN_PARAGRAPH.CENTER, fill=None, vertical=False):
    cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    for extra in cell.paragraphs[1:]:
        extra._p.getparent().remove(extra._p)
    p = cell.paragraphs[0]
    p.alignment = align
    for i, line in enumerate(text.split("\n")):
        if i:
            p.add_run().add_break()
        r = p.add_run(line)
        r.bold, r.font.size = bold, Pt(size)
        if line.startswith("http"):
            r.font.color.rgb = RGBColor(0x1F, 0x4E, 0x99)
    pr = cell._tc.get_or_add_tcPr()
    # pořadí prvků dle schématu: shd, textDirection, vAlign
    va = pr.find(qn("w:vAlign"))
    if fill:
        prop(pr, "w:shd", val="clear", color="auto", fill=fill)
    if vertical:
        prop(pr, "w:textDirection", val="btLr")
    if va is not None:
        pr.append(va)


def table(doc, liga):
    name, sub, off, rlabel, rows = liga
    t = doc.add_table(rows=3 + len(rows), cols=N)
    t.style, t.autofit, t.alignment = "Table Grid", False, WD_TABLE_ALIGNMENT.CENTER
    for c, w in zip(t.columns, [W_LABEL] + [W_SUB] * 16 + [W_R, W_RESP]):
        c.width = Cm(w)
        for cell in c.cells:
            cell.width = Cm(w)
    L, H = WD_ALIGN_PARAGRAPH.LEFT, "E3E3E3"
    put(t.cell(0, 0), name, True, 13, L, H)
    put(t.cell(0, 1).merge(t.cell(0, 17)), sub, True, 10, fill=H)
    put(t.cell(0, 18).merge(t.cell(2, 18)), "Odpovědná osoba", True, 9, fill=H)
    put(t.cell(1, 0), "věková kategorie", True, 8, L, H)
    put(t.cell(2, 0), "disciplína", True, 8, L, H)
    for i, k in enumerate(KAT):
        put(t.cell(1, 1 + 2 * i).merge(t.cell(1, 2 + 2 * i)), k, True, 9, fill=H)
        put(t.cell(2, 1 + 2 * i), "B", fill=H)
        put(t.cell(2, 2 + 2 * i), "O", fill=H)
    put(t.cell(1, 17), "Všechny", True, 8, fill=H)
    put(t.cell(2, 17), rlabel, fill=H)
    first = 3 if "U9" in off else 1
    last = 14 if "Dospělí" in off else 16 if "R" in off else 17
    for r, (label, text, resp) in enumerate(rows, 3):
        put(t.cell(r, 0), label, align=L)
        put(t.cell(r, first).merge(t.cell(r, last)), text)
        put(t.cell(r, 18), resp, align=L)
    for key, a, b in (("U9", 1, 2), ("Dospělí", 15, 16), ("R", 17, 17)):
        if key in off:
            put(t.cell(3, a).merge(t.cell(2 + len(rows), b)), "neorganizuje se", fill="EDEDED", vertical=True)
    for row in t.rows:
        prop(row._tr.get_or_add_trPr(), "w:cantSplit")


doc = Document()
st = doc.styles["Normal"]
st.font.name, st.font.size = "Calibri", Pt(8)
st.paragraph_format.space_after = st.paragraph_format.space_before = Pt(0)
s = doc.sections[0]
s.orientation = WD_ORIENT.LANDSCAPE
s.page_width, s.page_height = Cm(29.7), Cm(21.0)
s.left_margin = s.right_margin = Cm(1.5)
s.top_margin, s.bottom_margin = Cm(2.6), Cm(1.5)
s.header_distance, s.footer_distance = Cm(0.6), Cm(0.5)
hp = s.header.paragraphs[0]
hp.add_run().add_picture(LOGO, height=Cm(1.4))
r = hp.add_run("    Definice úrovní ligových soutěží ČHS 2027")
r.bold, r.font.size = True, Pt(14)
fp = s.footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = fp.add_run("B = boulder, O = obtížnost, R = rychlost, K = kombinace. Cizinec turista = cizinec bez trvalého nebo dlouhodobého pobytu v ČR. "
               "Závazné je znění pravidel a prováděcích předpisů ČHS.")
r.font.size, r.font.color.rgb = Pt(7.5), RGBColor(0x60, 0x60, 0x60)

for i, liga in enumerate(LIGY):
    if i:
        p = doc.add_paragraph()
        p.paragraph_format.page_break_before = True
        p.paragraph_format.line_spacing = Pt(1)
    table(doc, liga)
doc.core_properties.title = "Definice úrovní ligových soutěží ČHS 2027"
doc.core_properties.author = "Český horolezecký svaz"
doc.save(OUT)
print(OUT)
