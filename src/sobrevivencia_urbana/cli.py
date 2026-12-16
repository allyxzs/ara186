"""CLI do ARA 186: demo, analisar, grafico, serve, --version."""

import json
import sys

from .core import analisar, grafico_svg, relatorio_demo, texto_relatorio
from .server import servir

VERSAO = "1.0.0"

USO = """ARA 186 · Sobrevivência Urbana — preparo para imprevistos na cidade

Uso:
  ara186 demo                       auditoria fictícia determinística
  ara186 analisar <arquivo.json>    sua casa (veja exemplo/)
  ara186 grafico [saida.svg]        gráfico dos compartimentos
  ara186 serve                      mochila em http://127.0.0.1:1860
  ara186 --version"""


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if not args:
        print(USO, file=sys.stderr)
        return 2
    comando = args[0]
    if comando in ("--version", "-v"):
        print(f"ara186 {VERSAO}")
        return 0
    if comando == "demo":
        sys.stdout.write(texto_relatorio(relatorio_demo()))
        return 0
    if comando == "analisar":
        if len(args) < 2:
            print("uso: ara186 analisar <arquivo.json>", file=sys.stderr)
            return 2
        try:
            with open(args[1], encoding="utf-8") as f:
                entrada = json.load(f)
            sys.stdout.write(texto_relatorio(analisar(entrada)))
            return 0
        except (OSError, ValueError) as e:
            print(f"erro: {e}", file=sys.stderr)
            return 1
    if comando == "grafico":
        saida = args[1] if len(args) > 1 else "assets/grafico.svg"
        with open(saida, "w", encoding="utf-8") as f:
            f.write(grafico_svg(relatorio_demo()))
        print(f"gráfico escrito em {saida}")
        return 0
    if comando == "serve":
        servir()
        return 0
    print(USO, file=sys.stderr)
    return 2
