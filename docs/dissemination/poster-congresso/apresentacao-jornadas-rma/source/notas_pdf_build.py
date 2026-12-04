# © 2026 Fernando Rodrigues de Jácomo. Produzido no âmbito do Projecto Comunitário de Milreu. Consultar RIGHTS.md.
"""Gera o PDF A4 de leitura (letra grande) a partir de NOTAS_APRESENTACAO_5MIN.md.

Uso: PYTHONPATH=<pydeps: reportlab> python3 source/notas_pdf_build.py [ficheiro.md] [--compacto]
Sem argumento, usa NOTAS_APRESENTACAO_5MIN.md. O PDF sai ao lado do .md.
Fontes lidas de ~/Library/Fonts (não distribuídas; só incorporadas no PDF).
"""
import re
import sys
from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import HRFlowable, ListFlowable, ListItem, Paragraph, SimpleDocTemplate, Spacer

HERE = Path(__file__).resolve().parents[1]
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
COMPACT = "--compacto" in sys.argv   # folha única: letra e espaços menores
SRC = HERE / (ARGS[0] if ARGS else "NOTAS_APRESENTACAO_5MIN.md")
OUT = SRC.with_suffix(".pdf")
FONTS = Path.home() / "Library/Fonts"
# Cores do design system (tokens v0.2, sem novos valores): tinta e vermelho de assinatura
INK, MUTED, RED = HexColor("#1E1A17"), HexColor("#5E554D"), HexColor("#A83227")  # ink.950, ink.600, red.500

pdfmetrics.registerFont(TTFont("Spectral", str(FONTS / "Spectral-Regular.ttf")))
pdfmetrics.registerFont(TTFont("Spectral-It", str(FONTS / "Spectral-Italic.ttf")))
pdfmetrics.registerFont(TTFont("Spectral-Md", str(FONTS / "Spectral-Medium.ttf")))
pdfmetrics.registerFont(TTFont("Fraunces", str(FONTS / "Fraunces.ttf")))
pdfmetrics.registerFont(TTFont("Archivo", str(FONTS / "Archivo.ttf")))
pdfmetrics.registerFontFamily("Spectral", normal="Spectral", bold="Spectral-Md", italic="Spectral-It", boldItalic="Spectral-Md")

st = {
    "h1": ParagraphStyle("h1", fontName="Fraunces", fontSize=22, leading=27, textColor=INK, spaceAfter=8),
    "h2": ParagraphStyle("h2", fontName="Archivo", fontSize=12.5, leading=16, textColor=RED, spaceBefore=14, spaceAfter=6),
    "say": ParagraphStyle("say", fontName="Spectral", fontSize=15, leading=22, textColor=INK, spaceAfter=8),
    "cue": ParagraphStyle("cue", fontName="Archivo", fontSize=10.5, leading=14, textColor=MUTED, spaceAfter=6),
    "meta": ParagraphStyle("meta", fontName="Spectral", fontSize=11, leading=15, textColor=INK, spaceAfter=3),
    "li": ParagraphStyle("li", fontName="Spectral", fontSize=12, leading=16.5, textColor=INK),
}


if COMPACT:
    for k, (fs, ld) in {"h1": (18, 22), "h2": (11, 14), "meta": (10.5, 13.5), "li": (10.5, 13.8)}.items():
        st[k].fontSize, st[k].leading = fs, ld
    st["h2"].spaceBefore, st["h2"].spaceAfter = 8, 3


def inline(t):
    t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"\*(.+?)\*", r"<i>\1</i>", t)
    t = re.sub(r"`(.+?)`", r"\1", t)
    return t


def build():
    lines = SRC.read_text(encoding="utf-8").splitlines()
    story, bullets, in_script = [], [], False

    def flush():
        nonlocal bullets
        if bullets:
            story.append(ListFlowable([ListItem(Paragraph(inline(b), st["li"]), leftIndent=12) for b in bullets],
                                      bulletType="bullet", start="•", leftIndent=12, bulletFontName="Archivo"))
            story.append(Spacer(1, 2 if COMPACT else 6))
            bullets = []

    for ln in lines:
        s = ln.strip()
        if s.startswith("<!--") or not s:
            flush()
            continue
        if s == "---":
            flush()
            story.append(HRFlowable(width="100%", thickness=0.6, color=MUTED, spaceBefore=6, spaceAfter=10))
            continue
        if s.startswith("# "):
            story.append(Paragraph(inline(s[2:]), st["h1"]))
        elif s.startswith("## "):
            flush()
            in_script = bool(re.match(r"## \d\.", s))
            story.append(Paragraph(inline(s[3:]), st["h2"]))
        elif s.startswith("- "):
            bullets.append(s[2:])
        elif s.startswith("["):
            story.append(Paragraph(inline(s), st["cue"]))
        else:
            story.append(Paragraph(inline(s), st["say"] if in_script else st["meta"]))
    flush()

    def footer(c, d):
        c.saveState()
        c.setFont("Archivo", 8)
        c.setFillColor(MUTED)
        c.drawString(20 * mm, 12 * mm, "Projecto Comunitário de Milreu · notas de apresentação do poster · RASCUNHO")
        c.drawRightString(A4[0] - 20 * mm, 12 * mm, f"{d.page}")
        c.restoreState()

    doc = SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=22 * mm, rightMargin=22 * mm, topMargin=18 * mm,
                            bottomMargin=20 * mm, title=SRC.stem.replace("_", " ").title(),
                            author="Fernando Rodrigues de Jácomo")
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    print(OUT)


if __name__ == "__main__":
    build()
