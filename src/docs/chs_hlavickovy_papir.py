# -*- coding: utf-8 -*-
"""Hlavičkový papír ČHS 2026 pro dokumenty generované přes python-docx.

Podle oficiální šablony „ČHS hlavičkový papír 2026“ (Word): záhlaví a patička jsou obrázky přes celou šířku A4
na výšku, ukotvené ke stránce za textem. Obrázky jsou převzaté beze změny (chs_hlavicka.png, chs_paticka.jpg).
Šablona nemá variantu na šířku, takže na širší stránce zůstávají obrázky v šířce A4: záhlaví vlevo, patička
uprostřed (vzor patičky nejde prodloužit, pod řádky textu má bílá pole).
"""
import os

from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Emu

HERE = os.path.dirname(os.path.abspath(__file__))
HLAVICKA = os.path.join(HERE, "chs_hlavicka.png")
PATICKA = os.path.join(HERE, "chs_paticka.jpg")
SIRKA_A4 = Cm(21.0)
VYSKA_HLAVICKY = Emu(SIRKA_A4 * 256 // 2048)   # 2,63 cm
VYSKA_PATICKY = Emu(SIRKA_A4 * 250 // 1819)    # 2,89 cm
# minimální okraje, aby text nezasahoval do obrázků
OKRAJ_NAHORE = Cm(3.2)
OKRAJ_DOLE = Cm(3.3)


def _ukotvi(inline_shape, pozice_h, pozice_v):
    """Převede vložený obrázek (wp:inline) na ukotvený ke stránce za textem (wp:anchor)."""
    inline = inline_shape._inline
    anchor = parse_xml(
        f'<wp:anchor {nsdecls("wp")} distT="0" distB="0" distL="0" distR="0" simplePos="0" '
        f'relativeHeight="251658240" behindDoc="1" locked="0" layoutInCell="1" allowOverlap="1">'
        f'<wp:simplePos x="0" y="0"/>'
        f'<wp:positionH relativeFrom="page">{pozice_h}</wp:positionH>'
        f'<wp:positionV relativeFrom="page">{pozice_v}</wp:positionV>'
        f'</wp:anchor>')
    zbytek = [el for el in inline if el.tag not in (qn('wp:extent'), qn('wp:effectExtent'))]
    anchor.append(inline.extent)
    anchor.append(parse_xml(f'<wp:effectExtent {nsdecls("wp")} l="0" t="0" r="0" b="0"/>'))
    anchor.append(parse_xml(f'<wp:wrapNone {nsdecls("wp")}/>'))
    for el in zbytek:  # docPr, cNvGraphicFramePr, graphic
        anchor.append(el)
    inline.getparent().replace(inline, anchor)


def pouzij(section, header_run=None, footer_run=None):
    """Vloží hlavičkový papír do sekce. Obrázky se ukotví do zadaných běhů textu v záhlaví/zápatí
    (jinak do prvního odstavce) a upraví se okraje, aby do nich text nezasahoval."""
    hr = header_run or section.header.paragraphs[0].add_run()
    fr = footer_run or section.footer.paragraphs[0].add_run()
    _ukotvi(hr.add_picture(HLAVICKA, width=SIRKA_A4),
            '<wp:posOffset>0</wp:posOffset>', '<wp:posOffset>0</wp:posOffset>')
    _ukotvi(fr.add_picture(PATICKA, width=SIRKA_A4),
            '<wp:align>center</wp:align>', '<wp:align>bottom</wp:align>')
    section.top_margin = max(section.top_margin, OKRAJ_NAHORE)
    section.bottom_margin = max(section.bottom_margin, OKRAJ_DOLE)
