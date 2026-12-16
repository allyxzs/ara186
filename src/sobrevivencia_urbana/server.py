"""Servidor local (só 127.0.0.1:1860), stdlib apenas."""

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import analisar, relatorio_demo
from .web import PAGINA_HTML

PORTA = 1860


class Manipulador(BaseHTTPRequestHandler):
    def _json(self, status, valor):
        corpo = json.dumps(valor, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def do_GET(self):
        if self.path == "/":
            corpo = PAGINA_HTML.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(corpo)))
            self.end_headers()
            self.wfile.write(corpo)
        elif self.path == "/api/health":
            self._json(200, {"ok": True, "agente": "ara186", "porta": PORTA})
        elif self.path == "/api/demo":
            self._json(200, relatorio_demo())
        else:
            self._json(404, {"erro": "rota não encontrada"})

    def do_POST(self):
        if self.path != "/api/analisar":
            self._json(404, {"erro": "rota não encontrada"})
            return
        try:
            tamanho = int(self.headers.get("Content-Length", 0))
            entrada = json.loads(self.rfile.read(tamanho).decode("utf-8"))
            self._json(200, analisar(entrada))
        except (ValueError, json.JSONDecodeError) as e:
            self._json(400, {"erro": str(e)})

    def log_message(self, *args):  # silêncio: painel local não precisa de log
        pass


def criar_servidor(porta=PORTA):
    return ThreadingHTTPServer(("127.0.0.1", porta), Manipulador)


def servir():
    servidor = criar_servidor()
    print(f"ARA 186 · Sobrevivência Urbana em http://127.0.0.1:{PORTA} (Ctrl+C para parar)")
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        pass
