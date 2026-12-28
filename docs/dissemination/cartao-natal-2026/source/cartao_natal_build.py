#!/usr/bin/env python3
# © 2026 Fernando Rodrigues de Jácomo. Produzido no âmbito do Projecto Comunitário de Milreu.
# Consultar RIGHTS.md. A atribuição não transfere direitos de terceiros (fotografia: ver crédito).
"""Cartão de Boas Festas 2026 para WhatsApp e Facebook (PNG sRGB).

Gera: quadrado 1080×1080 (publicação no Facebook e envio no WhatsApp) e vertical 1080×1920
(estado do WhatsApp e história do Facebook). Fotografia MM202606 (1897) do Museu de Memórias, com crédito.
Cores dos tokens v0.2; Fraunces/Spectral/Archivo de ~/Library/Fonts (não distribuídas).
Uso: python3 cartao_natal_build.py
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parents[1]
FONTS = Path.home() / "Library/Fonts"
PHOTO = ROOT / "public/media/museum/originals/MM202606.png"
LOGO = ROOT / "public/media/exhibition/updated/logos/logo-projeto-comunitario-milreu.png"

PAPER50, PAPER100 = "#FFFCF7", "#F7F1E7"
INK950, INK700, INK500 = "#1E1A17", "#453D36", "#766D64"
RED700, RED500 = "#7E251C", "#A83227"

TITLE = "Boas Festas"
MSG = ("Obrigado a todos os que, em 2026, partilharam fotografias, memórias e tempo "
       "com o Projecto Comunitário de Milreu. Feliz Natal e um bom 2027.")
CAPTION = ("Escavações arqueológicas nas Ruínas de Milreu, 1897. "
           "Página ALDEIA DE ESTOI — CULTURA E PATRIMÓNIO, gerida por Luís Barriga.")
SITE = "projectomilreu.pt"


def font(name, size, axes=None):
    f = ImageFont.truetype(str(FONTS / name), size)
    if axes:
        f.set_variation_by_axes(axes)
    return f


def wrap(draw, text, f, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=f) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    return lines + [cur]


def photo(box_w, box_h, crop):
    im = Image.open(PHOTO).convert("RGB").crop(crop)
    return im.resize((box_w, box_h), Image.LANCZOS)


def logo(h):
    lg = Image.open(LOGO).convert("RGBA")
    return lg.resize((round(lg.width * h / lg.height), h), Image.LANCZOS)


def card(W, H, m, ph, crop, sz):
    im = Image.new("RGB", (W, H), PAPER50)
    d = ImageDraw.Draw(im)
    y = m
    p = photo(W - 2 * m, ph, crop)
    im.paste(p, (m, y))
    y += ph + 14
    fc = font("Archivo.ttf", sz["cap"], [400, 100])
    for ln in wrap(d, CAPTION, fc, W - 2 * m):
        d.text((m, y), ln, font=fc, fill=INK500)
        y += round(sz["cap"] * 1.3)
    y += sz["gap"]
    ft = font("Fraunces.ttf", sz["title"], [144, 400, 0, 0])
    d.text((m, y), TITLE, font=ft, fill=RED700)
    y += round(sz["title"] * 1.15)
    fm = font("Spectral-Regular.ttf", sz["msg"])
    for ln in wrap(d, MSG, fm, W - 2 * m):
        d.text((m, y), ln, font=fm, fill=INK950)
        y += round(sz["msg"] * 1.38)
    # rodapé: regra vermelha fina (assinatura), logótipo sem alterações, endereço do site
    lh = sz["logo"]
    by = H - m - lh
    d.rectangle([m, by - 22, W - m, by - 20], fill=RED500)
    lg = logo(lh)
    im.paste(lg, (m, by), lg)
    fs = font("Archivo.ttf", sz["site"], [600, 100])
    tw = d.textlength(SITE, font=fs)
    d.text((W - m - tw, by + lh / 2), SITE, font=fs, fill=INK700, anchor="lm")
    assert y < by - 30, f"texto sobrepõe o rodapé ({y} ≥ {by - 30})"
    return im


def main():
    sq = card(1080, 1080, 56, 560, (0, 452, 3508, 2481),
              {"cap": 16, "gap": 14, "title": 84, "msg": 29, "logo": 112, "site": 26})
    st = card(1080, 1920, 80, 800, (500, 0, 3353, 2481),
              {"cap": 21, "gap": 110, "title": 132, "msg": 40, "logo": 170, "site": 34})
    sq.save(OUT / "cartao_natal_2026_quadrado_1080x1080.png", optimize=True)
    st.save(OUT / "cartao_natal_2026_vertical_1080x1920.png", optimize=True)
    print("OK", OUT)


if __name__ == "__main__":
    main()
