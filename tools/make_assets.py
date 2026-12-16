#!/usr/bin/env python3
"""Gera logo.svg, print.png e demo.gif do ARA 186 (PIL, offline).

Print da mochila escura premium, acento âmbar, compartimentos-cartão
com costura tracejada.
"""
import os

from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ASSETS = os.path.join(RAIZ, "assets")
FONTE = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONTE_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FUNDO = (10, 7, 3)
CARTAO = (30, 23, 12)
BORDA = (84, 66, 38)
TEXTO = (253, 246, 236)
MUTED = (194, 168, 126)
AMBAR = (255, 176, 46)
VERDE = (55, 224, 139)
VERMELHO = (255, 92, 108)


def fonte(tam, negrito=True):
    return ImageFont.truetype(FONTE if negrito else FONTE_R, tam)


def tracejado(d, caixa, cor):
    x0, y0, x1, y1 = caixa
    passo = 16
    for x in range(x0, x1, passo):
        d.line([x, y0, min(x + 9, x1), y0], fill=cor, width=3)
        d.line([x, y1, min(x + 9, x1), y1], fill=cor, width=3)
    for y in range(y0, y1, passo):
        d.line([x0, y, x0, min(y + 9, y1)], fill=cor, width=3)
        d.line([x1, y, x1, min(y + 9, y1)], fill=cor, width=3)


def desenhar(score):
    w, h = 1280, 800
    img = Image.new("RGB", (w, h), FUNDO)
    d = ImageDraw.Draw(img, "RGBA")
    for i in range(60):
        r = 520 - i * 8
        d.ellipse([w - 240 - r, -320 - r, w - 240 + r, -320 + r], fill=(255, 176, 46, 3))
    d.rounded_rectangle([48, 40, 124, 116], 20, fill=AMBAR)
    d.text((86, 78), "186", font=fonte(30), fill=(42, 26, 0), anchor="mm")
    d.text((146, 52), "Sobrevivência Urbana", font=fonte(42), fill=TEXTO)
    d.text((148, 104), "Preparo para imprevistos na cidade · mochila local",
           font=fonte(20, False), fill=MUTED)
    for i, rotulo in enumerate(["Mochila", "Plano do cenário", "Montar a minha"]):
        x = 48 + i * 270
        d.rounded_rectangle([x, 150, x + 248, 202], 26,
                            fill=AMBAR if i == 0 else CARTAO, outline=BORDA, width=2)
        d.text((x + 124, 176), rotulo, font=fonte(19),
               fill=(42, 26, 0) if i == 0 else TEXTO, anchor="mm")
    cartoes = [("PREPARO", f"{score}/100", "pronto · essenciais 14/16"),
               ("ÁGUA NECESSÁRIA", "28,5 L", "3 pessoas × 3 dias + pet"),
               ("COMIDA", "18.000 kcal", "2.000 kcal por pessoa/dia"),
               ("PESO DA MOCHILA", "7,49 kg", "Apagão prolongado")]
    for i, (titulo, valor, det) in enumerate(cartoes):
        x = 48 + i * 300
        d.rounded_rectangle([x, 232, x + 282, 400], 24, fill=CARTAO, outline=BORDA, width=2)
        d.text((x + 26, 258), titulo, font=fonte(17), fill=MUTED)
        d.text((x + 26, 292), valor, font=fonte(46), fill=AMBAR if i == 0 else TEXTO)
        d.text((x + 26, 358), det, font=fonte(17, False), fill=MUTED)
    compartimentos = [("Água", 67, AMBAR), ("Comida", 67, AMBAR),
                      ("Saúde", 25, VERMELHO), ("Luz & energia", 50, AMBAR),
                      ("Documentos & dinheiro", 67, AMBAR), ("Higiene", 50, AMBAR),
                      ("Ferramentas", 40, VERMELHO), ("Comunicação", 50, AMBAR)]
    for i, (nome, pct, cor) in enumerate(compartimentos):
        x = 48 + (i % 4) * 300
        y = 428 + (i // 4) * 156
        d.rounded_rectangle([x, y, x + 282, y + 138], 22, fill=(24, 18, 8))
        tracejado(d, [x + 6, y + 6, x + 276, y + 132], (150, 108, 40))
        d.text((x + 24, y + 24), nome, font=fonte(19), fill=TEXTO)
        d.text((x + 258, y + 24), f"{pct}%", font=fonte(19), fill=cor, anchor="ra")
        d.rounded_rectangle([x + 24, y + 66, x + 258, y + 82], 8, fill=(42, 33, 19))
        d.rounded_rectangle([x + 24, y + 66, x + 24 + int(234 * pct / 100), y + 82], 8, fill=cor)
        d.text((x + 24, y + 96), "compartimento auditado", font=fonte(15, False), fill=MUTED)
    return img


def main():
    os.makedirs(ASSETS, exist_ok=True)
    logo = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128">
<rect width="128" height="128" rx="28" fill="#0a0703"/>
<path d="M38 44 a26 26 0 0 1 52 0" fill="none" stroke="#ffb02e" stroke-width="7"/>
<rect x="28" y="42" width="72" height="66" rx="18" fill="none" stroke="#ffb02e" stroke-width="7"/>
<rect x="44" y="66" width="40" height="30" rx="10" fill="none" stroke="#ffb02e" stroke-width="5" stroke-dasharray="7 6"/>
<line x1="28" y1="60" x2="100" y2="60" stroke="#ffb02e" stroke-width="5" stroke-dasharray="7 6"/>
</svg>
"""
    with open(os.path.join(ASSETS, "logo.svg"), "w", encoding="utf-8") as f:
        f.write(logo)
    # score real da demo é conferido no README; print usa o mesmo valor
    desenhar(88).save(os.path.join(ASSETS, "print.png"))
    quadros = [desenhar(s).resize((854, 534)) for s in
               (12, 30, 48, 64, 76, 88, 88, 88, 92, 96, 100, 100)]
    quadros[0].save(os.path.join(ASSETS, "demo.gif"), save_all=True,
                    append_images=quadros[1:], duration=380, loop=0)
    print("assets gerados: logo.svg, print.png, demo.gif")


if __name__ == "__main__":
    main()
