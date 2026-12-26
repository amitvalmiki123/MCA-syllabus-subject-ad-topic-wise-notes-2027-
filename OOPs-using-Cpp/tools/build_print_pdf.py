"""Build a print-ready PDF from the highlighted MD notes (Units 1-3 + Quick Revision).

Pipeline: MD -> HTML (python-markdown) -> Platypus flowables (ReportLab)
          mermaid blocks -> PNG diagrams (matplotlib, see diagrams.py)
Output:   OOPs-using-Cpp/pdf/OOPs-CPP-Complete-Notes-Print.pdf
Run:      python3 OOPs-using-Cpp/tools/build_print_pdf.py
"""
import pathlib
import re
import sys
from xml.sax.saxutils import escape

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from diagrams import render_all

import markdown
from bs4 import BeautifulSoup, NavigableString, Tag
from PIL import Image as PILImage

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, HRFlowable, Image,
                                NextPageTemplate, PageBreak, PageTemplate,
                                Paragraph, Preformatted, Spacer, Table, TableStyle)
from reportlab.platypus.tableofcontents import TableOfContents

ROOT = pathlib.Path(__file__).resolve().parents[1]          # OOPs-using-Cpp/
REPO = ROOT.parent
ASSETS = pathlib.Path("/tmp/oops_pdf_assets")
OUT = ROOT / "pdf" / "OOPs-CPP-Complete-Notes-Print.pdf"
PAGE_W, PAGE_H = A4
FRAME_W = PAGE_W - 96

NAVY = HexColor("#1E3A8A")
BLUE_BG = HexColor("#EAF1FF")
LIGHT_LINE = HexColor("#CBD5E1")
INK = HexColor("#1F2937")
MUTED = HexColor("#64748B")

# ---------------- fonts ----------------
_mpl_fonts = pathlib.Path("/usr/local/lib/python3.11/dist-packages/matplotlib/mpl-data/fonts/ttf")
_FONTDIRS = [pathlib.Path("/usr/share/fonts/truetype/dejavu"), _mpl_fonts]
def _font_file(name):
    for d in _FONTDIRS:
        f = d / name
        if f.exists():
            return str(f)
    raise FileNotFoundError(name)
pdfmetrics.registerFont(TTFont("DVS", _font_file("DejaVuSans.ttf")))
pdfmetrics.registerFont(TTFont("DVSB", _font_file("DejaVuSans-Bold.ttf")))
pdfmetrics.registerFont(TTFont("DVSO", _font_file("DejaVuSans-Oblique.ttf")))
pdfmetrics.registerFont(TTFont("DVSBO", _font_file("DejaVuSans-BoldOblique.ttf")))
pdfmetrics.registerFont(TTFont("Mono", _font_file("DejaVuSansMono.ttf")))
pdfmetrics.registerFont(TTFont("MonoB", _font_file("DejaVuSansMono-Bold.ttf")))
pdfmetrics.registerFontFamily("DVS", normal="DVS", bold="DVSB", italic="DVSO", boldItalic="DVSBO")

# ---------------- styles ----------------
def st(name, **kw):
    base = dict(fontName="DVS", fontSize=10.5, leading=15.5, textColor=INK,
                alignment=4, spaceBefore=0, spaceAfter=6)  # 4 = JUSTIFY
    base.update(kw)
    return ParagraphStyle(name, **base)

S_BODY = st("Body")
S_BODY_LEFT = st("BodyLeft", alignment=0)
S_H1BANNER = st("H1Banner", fontName="DVSB", fontSize=17, leading=21, textColor=white, alignment=0, spaceAfter=0)
S_H1SUB = st("H1Sub", fontName="DVSO", fontSize=11, leading=14, textColor=HexColor("#BFDBFE"), alignment=0, spaceAfter=0)
S_H1 = st("H1", fontName="DVSB", fontSize=17, leading=21, textColor=white, alignment=0,
          spaceBefore=0, spaceAfter=6, keepWithNext=1,
          backColor=NAVY, borderPadding=(10, 8, 10))
S_H1SUB2 = st("H1Sub2", fontName="DVSO", fontSize=10.5, leading=13, textColor=MUTED, alignment=1, spaceBefore=9, spaceAfter=10)
S_H2 = st("H2", fontName="DVSB", fontSize=14.5, leading=18, textColor=NAVY,
          spaceBefore=16, spaceAfter=8, keepWithNext=1,
          backColor=HexColor("#EAF0FA"), borderPadding=(8, 6, 8))
S_H3 = st("H3", fontName="DVSB", fontSize=12, leading=15, textColor=HexColor("#3730A3"),
          spaceBefore=11, spaceAfter=4, keepWithNext=1)
S_H3DEF = st("H3Def", parent=S_H3, textColor=HexColor("#B45309"))
S_H3EASY = st("H3Easy", parent=S_H3, textColor=HexColor("#0F766E"))
S_H3CODE = st("H3Code", parent=S_H3, textColor=HexColor("#4338CA"))
S_H4 = st("H4", fontName="DVSB", fontSize=11, leading=14, textColor=INK,
          spaceBefore=9, spaceAfter=3, keepWithNext=1)
S_CELL = st("Cell", fontSize=9, leading=12.5, alignment=0, spaceAfter=0)
S_CELLH = st("CellH", fontName="DVSB", fontSize=9, leading=12.5, alignment=0, spaceAfter=0, textColor=white)
S_QUOTE = st("Quote", fontSize=10.5, leading=15, alignment=0, spaceAfter=4)
S_COVER_T = st("CoverT", fontName="DVSB", fontSize=27, leading=32, textColor=white, alignment=1, spaceAfter=4)
S_COVER_S = st("CoverS", fontSize=14, leading=18, textColor=white, alignment=1, spaceAfter=2)
S_COVER_M = st("CoverM", fontSize=10.5, leading=14, textColor=HexColor("#BFDBFE"), alignment=1, spaceAfter=0)
S_TOC_HEAD = st("TocHead", fontName="DVSB", fontSize=22, leading=26, textColor=NAVY, spaceAfter=6)

# ---------------- emoji / glyph fixes ----------------
EMOJI_MAP = [
    ("🧑‍💻", "▸ "), ("📌", "◆ "), ("💡", "● "), ("⭐", "★"),
    ("✅", "✓"), ("❌", "✗"), ("⚠️", "⚠"),
    ("🎯", ""), ("🔑", ""), ("🎤", ""), ("🚀", ""),
    ("🔵", "●"), ("🟢", "●"), ("🟡", "●"), ("⚪", "●"),
    ("\ufe0f", ""), ("\u200d", ""),
]

def fix_text(text):
    for old, new in EMOJI_MAP:
        text = text.replace(old, new)
    text = "".join(c for c in text if ord(c) <= 0xFFFF)  # drop any remaining astral emoji
    return text

# ---------------- inline HTML -> reportlab markup ----------------
def inline_rec(node):
    if isinstance(node, NavigableString):
        return escape(str(node)).replace("\n", " ")
    if not isinstance(node, Tag):
        return ""
    name = node.name
    if name == "br":
        return "<br/>"
    inner = "".join(inline_rec(c) for c in node.children)
    if name in ("b", "strong"):
        return f"<b>{inner}</b>"
    if name in ("i", "em"):
        return f"<i>{inner}</i>"
    if name == "code":
        return f'<font face="Mono" size="8.8" color="#0F766E">{escape(node.get_text())}</font>'
    if name == "a":
        href = node.get("href", "")
        if href.endswith(".md") or href.startswith("#"):
            return inner
        return f'<a href="{escape(href, {chr(34): "&quot;"})}" color="#1D4ED8"><u>{inner}</u></a>'
    if name in ("p", "div", "span", "font"):
        return inner
    return inner

def inline_of(tag):
    # <p> children joined with <br/> when multiple block children
    kids = [c for c in tag.children if not (isinstance(c, NavigableString) and str(c).strip() == "")]
    blocks = [c for c in kids if isinstance(c, Tag) and c.name == "p"]
    if len(blocks) > 1:
        return "<br/>".join("".join(inline_rec(c) for c in b.children) for b in blocks)
    return "".join(inline_rec(c) for c in tag.children)

def strip_alert_token(tag):
    for s in tag.strings:
        t = str(s)
        m = re.match(r"\s*\[!(IMPORTANT|TIP|WARNING|NOTE)\]\s*", t)
        if m:
            s.replace_with(NavigableString(t[m.end():]))
            return m.group(1)
        if t.strip():
            return None
    return None

# ---------------- component builders ----------------
ALERT_STYLE = {
    "IMPORTANT": (HexColor("#2F4AA8"), HexColor("#EAF1FF"), "◆ IMPORTANT — Exam Definition"),
    "TIP": (HexColor("#15803D"), HexColor("#EAF7EF"), "● TIP — Yaad Rakho"),
    "WARNING": (HexColor("#B45309"), HexColor("#FFF4E0"), "⚠ WARNING — Dhyaan Do"),
    "NOTE": (HexColor("#64748B"), HexColor("#F2F4F7"), "● NOTE"),
}

def alert_box(blockquote):
    kind = strip_alert_token(blockquote) or "NOTE"
    accent, bg, label = ALERT_STYLE.get(kind, ALERT_STYLE["NOTE"])
    paras = blockquote.find_all("p", recursive=False)
    content = []
    content.append(Paragraph(f'<font color="{accent.hexval()}"><b>{label}</b></font>',
                             st("AlertLbl", fontName="DVSB", fontSize=9, leading=12, spaceAfter=3, textColor=accent)))
    if paras:
        for p in paras:
            content.append(Paragraph(inline_of(p), S_QUOTE))
    else:
        content.append(Paragraph(inline_of(blockquote), S_QUOTE))
    t = Table([["", content]], colWidths=[7, FRAME_W - 7])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("BACKGROUND", (0, 0), (0, 0), accent),
        ("BOX", (0, 0), (-1, -1), 0.8, accent),
        ("INNERPADDING", (0, 0), (-1, -1), 0),
        ("LEFTPADDING", (1, 0), (1, 0), 10),
        ("RIGHTPADDING", (1, 0), (1, 0), 10),
        ("TOPPADDING", (1, 0), (1, 0), 8),
        ("BOTTOMPADDING", (1, 0), (1, 0), 6),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROUNDEDCORNERS", [4, 4, 4, 4]),
    ]))
    return t

def heading_flow(tag, text):
    if tag == "h2":
        return Paragraph(text, S_H2)
    if tag == "h4":
        return Paragraph(text, S_H4)
    # h3
    if "◆" in text:
        return Paragraph(text, S_H3DEF)
    if "●" in text and "Easy" in text:
        return Paragraph(text, S_H3EASY)
    if "▸" in text:
        return Paragraph(text, S_H3CODE)
    return Paragraph(text, S_H3)

def bullet_style(level):
    return ParagraphStyle(f"Bullet{level}", parent=S_BODY_LEFT,
                          leftIndent=18 + level * 17, firstLineIndent=-12,
                          spaceAfter=3, alignment=0)

def flatten_list(node, level, out):
    ordered = node.name == "ol"
    for idx, li in enumerate(node.find_all("li", recursive=False), 1):
        nested = [c for c in li.children if isinstance(c, Tag) and c.name in ("ul", "ol")]
        parts = [c for c in li.children if not (isinstance(c, Tag) and c.name in ("ul", "ol"))]
        paras = [c for c in parts if isinstance(c, Tag) and c.name == "p"]
        if len(paras) > 1:
            txt = "<br/>".join("".join(inline_rec(c) for c in p.children) for p in paras)
        else:
            txt = "".join(inline_rec(c) for c in parts)
        bullet = f"{idx}." if ordered else ("•" if level == 0 else "▸")
        out.append(Paragraph(f"{bullet}&nbsp;&nbsp;{txt}", bullet_style(level)))
        for nst in nested:
            flatten_list(nst, level + 1, out)

def styled_table(table_tag):
    rows = []
    thead = table_tag.find("thead")
    header_cells = None
    if thead:
        tr = thead.find("tr")
        if tr:
            header_cells = tr.find_all(["th", "td"])
    body_rows = []
    tbody = table_tag.find("tbody") or table_tag
    for tr in tbody.find_all("tr", recursive=False):
        cells = tr.find_all(["td", "th"], recursive=False)
        if cells:
            body_rows.append(cells)
    if header_cells is None and body_rows and all(c.name == "th" for c in body_rows[0]):
        header_cells = body_rows.pop(0)
    all_rows = ([header_cells] if header_cells else []) + body_rows
    if not all_rows:
        return Spacer(1, 6)
    ncol = max(len(r) for r in all_rows)
    weights = []
    for ci in range(ncol):
        mx = 8
        for r in all_rows:
            if ci < len(r):
                mx = max(mx, min(len(r[ci].get_text(" ", strip=True)), 48))
        weights.append(mx)
    total = sum(weights)
    widths = [FRAME_W * w / total for w in weights]
    data = []
    for ri, r in enumerate(all_rows):
        row = []
        for ci in range(ncol):
            cell = r[ci] if ci < len(r) else None
            if cell is None:
                row.append("")
                continue
            style = S_CELLH if (header_cells is not None and ri == 0) else S_CELL
            txt = inline_of(cell).strip()
            row.append(Paragraph(txt if txt else "—", style))
        data.append(row)
    t = Table(data, colWidths=widths, repeatRows=1 if header_cells is not None else 0)
    cmds = [
        ("GRID", (0, 0), (-1, -1), 0.5, LIGHT_LINE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]
    if header_cells is not None:
        cmds += [("BACKGROUND", (0, 0), (-1, 0), NAVY),
                 ("ROWBACKGROUNDS", (0, 1), (-1, -1), [white, HexColor("#F3F6FC")])]
    else:
        cmds += [("ROWBACKGROUNDS", (0, 0), (-1, -1), [white, HexColor("#F3F6FC")])]
    t.setStyle(TableStyle(cmds))
    return t

def code_block(pre_tag):
    text = pre_tag.get_text().rstrip("\n")
    lines = text.split("\n")
    maxlen = max((len(x) for x in lines), default=10)
    size = min(8.4, (FRAME_W - 20) / (maxlen * 0.602)) if maxlen else 8.4
    size = max(size, 6.1)
    style = ParagraphStyle("Code", fontName="Mono", fontSize=size, leading=size * 1.38,
                           textColor=HexColor("#111827"), alignment=0, spaceAfter=0)
    inner = Table([[Preformatted(text, style)]], colWidths=[FRAME_W])
    inner.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), HexColor("#F6F7F9")),
        ("BOX", (0, 0), (-1, -1), 0.7, HexColor("#D5DBE5")),
        ("LEFTPADDING", (0, 0), (-1, -1), 9),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("ROUNDEDCORNERS", [4, 4, 4, 4]),
    ]))
    return inner

def diagram_image(path):
    with PILImage.open(path) as im:
        w, h = im.size
    scale = min(FRAME_W / w, 720 / h, 1.15)
    img = Image(str(path), width=w * scale, height=h * scale)
    img.hAlign = "CENTER"
    return img

# ---------------- doc template ----------------
class PrintDoc(BaseDocTemplate):
    def afterFlowable(self, flowable):
        toc = getattr(flowable, "_toc_entry", None)
        if toc:
            level, text = toc
            self.notify("TOCEntry", (level, text, self.page))
            return
        if isinstance(flowable, Paragraph) and flowable.style.name == "H1":
            text = re.sub(r"\s+", " ", flowable.getPlainText()).strip()
            self.notify("TOCEntry", (0, text, self.page))
            return
        if isinstance(flowable, Paragraph) and flowable.style.name == "H2":
            text = flowable.getPlainText()
            text = re.sub(r"\s+", " ", text).strip()
            self.notify("TOCEntry", (1, text, self.page))

def cover_bg(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(NAVY)
    canvas.rect(0, 0, PAGE_W, 30, stroke=0, fill=1)
    canvas.setFillColor(white)
    canvas.setFont("DVS", 8.5)
    canvas.drawCentredString(PAGE_W / 2, 12, "MCA Sem-I  •  OOPs using C++  •  Units 1–3 (Print Notes)")
    canvas.setFillColor(HexColor("#F59E0B"))
    canvas.rect(0, 30, PAGE_W, 4, stroke=0, fill=1)
    canvas.restoreState()

def body_bg(canvas, doc):
    canvas.saveState()
    canvas.setFont("DVS", 7.5)
    canvas.setFillColor(MUTED)
    canvas.drawString(48, PAGE_H - 32, "OOPs using C++ — Units 1, 2 & 3")
    canvas.drawRightString(PAGE_W - 48, PAGE_H - 32, "MCA6.5DCCT105 • MCA Sem-I")
    canvas.setStrokeColor(LIGHT_LINE)
    canvas.setLineWidth(0.7)
    canvas.line(48, PAGE_H - 39, PAGE_W - 48, PAGE_H - 39)
    canvas.drawString(48, 32, "Print Notes — Definitions, Examples & Diagrams")
    canvas.drawRightString(PAGE_W - 48, 32, f"Page {canvas.getPageNumber()}")
    canvas.line(48, 41, PAGE_W - 48, 41)
    canvas.restoreState()

def banner_table(title, subtitle=None):
    cells = [Paragraph(escape(title), S_H1BANNER)]
    if subtitle:
        cells.append(Paragraph(escape(subtitle), S_H1SUB))
    t = Table([[cells]], colWidths=[FRAME_W])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), NAVY),
        ("LEFTPADDING", (0, 0), (-1, -1), 14),
        ("RIGHTPADDING", (0, 0), (-1, -1), 14),
        ("TOPPADDING", (0, 0), (-1, -1), 11),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 11),
        ("ROUNDEDCORNERS", [6, 6, 6, 6]),
    ]))
    t._toc_entry = (0, re.sub(r"\s+", " ", title).strip())
    return t

def cover_story():
    story = []
    story.append(Spacer(1, 18))
    banner = Table([
        [Paragraph("OOPs using C++", S_COVER_T)],
        [Paragraph("Complete Topic-wise Notes — Units 1, 2 &amp; 3", S_COVER_S)],
        [Paragraph("MCA Semester-I &nbsp;•&nbsp; Paper MCA6.5DCCT105 &nbsp;•&nbsp; MGSU Bikaner Syllabus (2026-27)", S_COVER_M)],
    ], colWidths=[FRAME_W])
    banner.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), NAVY),
        ("TOPPADDING", (0, 0), (-1, 0), 20),
        ("BOTTOMPADDING", (0, -1), (-1, -1), 18),
        ("LEFTPADDING", (0, 0), (-1, -1), 18),
        ("RIGHTPADDING", (0, 0), (-1, -1), 18),
        ("ROUNDEDCORNERS", [8, 8, 8, 8]),
    ]))
    story.append(banner)
    story.append(Spacer(1, 22))
    info = [
        [Paragraph("<b>Paper</b>", S_CELL), Paragraph("MCA6.5DCCT105 — OOPs using C++/Java (C++ part: Units 1–3)", S_CELL)],
        [Paragraph("<b>Coverage</b>", S_CELL), Paragraph("Unit 1: OOP Concepts &nbsp;•&nbsp; Unit 2: C++ Basics &nbsp;•&nbsp; Unit 3: Classes, Inheritance &amp; Polymorphism &nbsp;•&nbsp;+ Exam Quick Revision", S_CELL)],
        [Paragraph("<b>Har Topic me</b>", S_CELL), Paragraph("Highlighted Definition → Easy Explanation → Diagram → Example Code + Output → Difference Table", S_CELL)],
        [Paragraph("<b>Exam Pattern</b>", S_CELL), Paragraph("Section A: 1-mark (MCQ/Fill) &nbsp;•&nbsp; Section B: 5-mark (150 words) &nbsp;•&nbsp; Section C: 15-mark (400 words)", S_CELL)],
    ]
    tinfo = Table(info, colWidths=[110, FRAME_W - 110])
    tinfo.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), HexColor("#EAF0FA")),
        ("BOX", (0, 0), (-1, -1), 0.8, NAVY),
        ("INNERGRID", (0, 0), (-1, -1), 0.5, LIGHT_LINE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 9),
        ("RIGHTPADDING", (0, 0), (-1, -1), 9),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("ROUNDEDCORNERS", [6, 6, 6, 6]),
    ]))
    story.append(tinfo)
    story.append(Spacer(1, 18))
    how = [[Paragraph(
        "<b>Kaise padho:</b> Har unit ko pehle ek baar poora padho — definition wale highlighted boxes samjho, "
        "phir example code dekho. Exam se pehle raat ko sirf aakhri hisse ki <b>Quick Revision</b> padhna. "
        "★ wale boxes aur tables hi Section B/C ke sabse zyada aane wale sawal hain — unko pakka rat lo.",
        st("HowTo", fontSize=10.5, leading=15.5, textColor=HexColor("#78350F")))]]
    thow = Table(how, colWidths=[FRAME_W])
    thow.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), HexColor("#FFF4E0")),
        ("BOX", (0, 0), (-1, -1), 0.8, HexColor("#B45309")),
        ("LEFTPADDING", (0, 0), (-1, -1), 12),
        ("RIGHTPADDING", (0, 0), (-1, -1), 12),
        ("TOPPADDING", (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
        ("ROUNDEDCORNERS", [6, 6, 6, 6]),
    ]))
    story.append(thow)
    story.append(Spacer(1, 16))
    story.append(Paragraph(
        "MD version (GitHub par padhne ke liye) bhi repo me hai — folder: <b>OOPs-using-Cpp/</b>. "
        "Print ke liye yehi PDF sahi hai kyunki diagrams yahan image banke aate hain.",
        st("CoverNote", fontSize=9.5, leading=13.5, textColor=MUTED, alignment=1)))
    return story

# ---------------- MD conversion ----------------
class Converter:
    def __init__(self, diagram_paths):
        self.diagram_paths = diagram_paths
        self.seen_h1 = False

    def banner(self, h1_tag, subtitle=None):
        title = re.sub(r"\s+", " ", h1_tag.get_text(" ", strip=True)).strip()
        flow = []
        if self.seen_h1:
            flow.append(PageBreak())
        self.seen_h1 = True
        flow.append(Paragraph(escape(title), S_H1))
        if subtitle:
            flow.append(Paragraph(escape(subtitle), S_H1SUB2))
        return flow

    def convert_children(self, parent, out):
        for child in parent.children:
            if isinstance(child, NavigableString):
                if str(child).strip():
                    out.append(Paragraph(escape(str(child).strip()), S_BODY))
                continue
            if not isinstance(child, Tag):
                continue
            name = child.name
            if name == "div":
                h1 = child.find("h1")
                if h1:
                    h3 = child.find("h3")
                    sub = h3.get_text(" ", strip=True) if h3 else None
                    out.extend(self.banner(h1, sub))
                    continue
                self.convert_children(child, out)
            elif name == "h1":
                out.extend(self.banner(child))
            elif name in ("h2", "h3", "h4"):
                txt = inline_of(child).strip()
                if txt:
                    out.append(heading_flow(name, txt))
            elif name == "p":
                raw = child.get_text(" ", strip=True)
                if raw.startswith("@@SUB@@"):
                    out.append(Paragraph(escape(raw[len("@@SUB@@"):]), S_H1SUB2))
                    continue
                m = re.match(r"@@DIAGRAM:([^:]+):(\d+)@@", raw)
                if m:
                    key = (m.group(1), int(m.group(2)))
                    path = self.diagram_paths.get(key)
                    if path:
                        out.append(diagram_image(path))
                        out.append(Spacer(1, 8))
                    continue
                txt = inline_of(child).strip()
                if txt:
                    out.append(Paragraph(txt, S_BODY))
            elif name == "blockquote":
                out.append(alert_box(child))
                out.append(Spacer(1, 8))
            elif name in ("ul", "ol"):
                flatten_list(child, 0, out)
                out.append(Spacer(1, 4))
            elif name == "table":
                out.append(styled_table(child))
                out.append(Spacer(1, 8))
            elif name == "pre":
                out.append(code_block(child))
                out.append(Spacer(1, 8))
            elif name == "hr":
                out.append(HRFlowable(width="100%", thickness=0.8, color=LIGHT_LINE,
                                      spaceBefore=6, spaceAfter=10))
            elif name in ("span", "font"):
                self.convert_children(child, out)
            else:
                # generic container: recurse
                if child.find(["p", "ul", "ol", "table", "pre", "blockquote", "h1", "h2", "h3", "h4", "div"]):
                    self.convert_children(child, out)
                else:
                    txt = inline_of(child).strip()
                    if txt:
                        out.append(Paragraph(txt, S_BODY))

def load_story(paths, diagram_paths):
    conv = Converter(diagram_paths)
    story = []
    for path in paths:
        stem = path.stem
        text = fix_text(path.read_text())
        text = re.sub(
            r'<div align="center">\s*#\s*(.+?)\s*###\s*\*(.+?)\*\s*</div>',
            lambda m: f"# {m.group(1).strip()}\n\n@@SUB@@{m.group(2).strip()}\n\n",
            text, flags=re.S)
        text = text.replace('<div align="center">', "").replace("</div>", "")
        counter = {"n": 0}
        def repl(m):
            counter["n"] += 1
            return f"\n\n@@DIAGRAM:{stem}:{counter['n']}@@\n\n"
        text = re.sub(r"```mermaid\n.*?```", repl, text, flags=re.S)
        html = markdown.markdown(text, extensions=["tables", "fenced_code"])
        soup = BeautifulSoup(html, "html.parser")
        conv.convert_children(soup, story)
    return story

def main():
    diagram_paths = render_all(ASSETS)
    files = [ROOT / "Unit-1-OOP-Concepts.md",
             ROOT / "Unit-2-Cpp-Basics.md",
             ROOT / "Unit-3-Classes-Inheritance-Polymorphism.md",
             ROOT / "00-Exam-Quick-Revision.md"]
    content = load_story(files, diagram_paths)

    toc = TableOfContents()
    toc.levelStyles = [
        ParagraphStyle("TOC0", fontName="DVSB", fontSize=11.5, leading=14, textColor=NAVY, leftIndent=4, spaceBefore=5, spaceAfter=0),
        ParagraphStyle("TOC1", fontName="DVS", fontSize=10, leading=11.5, textColor=INK, leftIndent=22, spaceBefore=0, spaceAfter=0),
    ]
    toc.dotsMinLevel = 0
    toc.tableStyle = TableStyle([
        ("TOPPADDING", (0, 0), (-1, -1), 1),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
    ])

    story = cover_story()
    story.append(NextPageTemplate("body"))
    story.append(PageBreak())
    story.append(Paragraph("Contents", S_TOC_HEAD))
    story.append(HRFlowable(width="100%", thickness=1.2, color=NAVY, spaceAfter=12))
    story.append(toc)
    story.append(PageBreak())
    story.extend(content)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc = PrintDoc(str(OUT), pagesize=A4,
                   leftMargin=48, rightMargin=48, topMargin=52, bottomMargin=52,
                   title="OOPs using C++ — Complete Notes (Units 1-3) — Print",
                   author="MCA Sem-I Notes (MCA6.5DCCT105)")
    frame_cover = Frame(48, 44, PAGE_W - 96, PAGE_H - 88, id="cover")
    frame_body = Frame(48, 52, PAGE_W - 96, PAGE_H - 52 - 52, id="body")
    doc.addPageTemplates([
        PageTemplate(id="cover", frames=[frame_cover], onPage=cover_bg),
        PageTemplate(id="body", frames=[frame_body], onPage=body_bg),
    ])
    doc.multiBuild(story)
    print("PDF built:", OUT, f"({OUT.stat().st_size/1024:.0f} KB)")

if __name__ == "__main__":
    main()
