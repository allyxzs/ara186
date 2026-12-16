import json
import os
import sys
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from sobrevivencia_urbana.core import (  # noqa: E402
    analisar,
    entrada_demo,
    grafico_svg,
    relatorio_demo,
    texto_relatorio,
)
from sobrevivencia_urbana.server import criar_servidor  # noqa: E402


class TestNucleo(unittest.TestCase):
    def test_agua_e_comida(self):
        r = analisar({"pessoas": 4, "dias": 3, "cenario": "sem_agua", "itens_presentes": []})
        self.assertEqual(r["agua_litros"], 36)
        self.assertEqual(r["comida_kcal"], 24000)

    def test_pet_e_bebe_somam_agua(self):
        base = analisar({"pessoas": 2, "dias": 2, "itens_presentes": []})
        com = analisar({"pessoas": 2, "dias": 2, "tem_pet": True, "tem_bebe": True,
                        "itens_presentes": []})
        self.assertEqual(com["agua_litros"] - base["agua_litros"], 3.0)

    def test_score_e_nivel(self):
        vazio = analisar({"pessoas": 1, "dias": 1, "itens_presentes": []})
        self.assertEqual(vazio["score_preparo"], 0)
        self.assertEqual(vazio["nivel"], "começando do zero")
        demo = relatorio_demo()
        self.assertGreater(demo["score_preparo"], 50)
        self.assertLess(demo["score_preparo"], 100)
        self.assertTrue(demo["faltantes_essenciais"])

    def test_compartimentos_completos(self):
        r = relatorio_demo()
        self.assertEqual(len(r["compartimentos"]), 8)
        for comp in r["compartimentos"]:
            self.assertTrue(0 <= comp["completo_pct"] <= 100)

    def test_cenarios_tem_plano(self):
        for cenario in ("apagao", "enchente", "onda_de_calor", "sem_agua", "evacuacao"):
            r = analisar({"pessoas": 1, "dias": 1, "cenario": cenario, "itens_presentes": []})
            for fase in ("antes", "durante", "depois"):
                self.assertTrue(r["plano"][fase], f"{cenario}/{fase}")

    def test_erros(self):
        with self.assertRaises(ValueError):
            analisar({"pessoas": 0, "dias": 1})
        with self.assertRaises(ValueError):
            analisar({"pessoas": 1, "dias": 1, "cenario": "zumbis"})
        with self.assertRaises(ValueError):
            analisar({"pessoas": 1, "dias": 1, "itens_presentes": ["sabre_de_luz"]})

    def test_demo_deterministica(self):
        self.assertEqual(texto_relatorio(relatorio_demo()), texto_relatorio(relatorio_demo()))
        self.assertEqual(grafico_svg(relatorio_demo()), grafico_svg(relatorio_demo()))
        self.assertIn("193", texto_relatorio(relatorio_demo()))

    def test_entrada_demo_valida(self):
        r = analisar(entrada_demo())
        self.assertEqual(r["agua_litros"], 28.5)  # 3×3×3 + pet
        self.assertGreater(r["peso_mochila_kg"], 5)


class TestServidor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.servidor = criar_servidor(porta=0)
        cls.porta = cls.servidor.server_address[1]
        cls.thread = threading.Thread(target=cls.servidor.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.servidor.shutdown()

    def _get(self, caminho):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.porta}{caminho}") as r:
            return r.status, r.read().decode("utf-8")

    def test_health(self):
        status, corpo = self._get("/api/health")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(corpo), {"ok": True, "agente": "ara186", "porta": 1860})

    def test_pagina_e_demo(self):
        status, html = self._get("/")
        self.assertEqual(status, 200)
        self.assertIn("Sobrevivência", html)
        self.assertIn("compartimento", html)
        status, corpo = self._get("/api/demo")
        self.assertEqual(json.loads(corpo)["cenario_id"], "apagao")

    def test_post_analisar(self):
        dados = json.dumps(entrada_demo()).encode("utf-8")
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.porta}/api/analisar", data=dados,
            headers={"Content-Type": "application/json"}, method="POST")
        with urllib.request.urlopen(req) as r:
            self.assertEqual(r.status, 200)
            self.assertEqual(json.loads(r.read())["pessoas"], 3)
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.porta}/api/analisar", data=b"{x",
            headers={"Content-Type": "application/json"}, method="POST")
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(req)
        self.assertEqual(ctx.exception.code, 400)


if __name__ == "__main__":
    unittest.main()
