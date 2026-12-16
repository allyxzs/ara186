![Demonstração do ARA 186](assets/demo.gif)

# ARA 186 · Sobrevivência Urbana

![Logo](assets/logo.svg)

**Preparo para imprevistos na cidade — a mochila certa, antes de precisar dela.**

Família 1xx · Fundamentos & Aprendizado. Agente local e privado em Python
(só biblioteca padrão): quantas pessoas, quantos dias de autonomia e o que
já tem na mochila viram litros de água, calorias, score de preparo,
faltantes essenciais e plano antes/durante/depois para o cenário que te
preocupa.

## O que ele faz

- **Dimensionamento honesto**: 3 L de água e 2.000 kcal por pessoa/dia,
  com acréscimo para pet e bebê.
- **Mochila em 8 compartimentos**: Água, Comida, Saúde, Luz & energia,
  Documentos & dinheiro, Higiene, Ferramentas e Comunicação — 27 itens
  catalogados com peso e marca de essencial.
- **Score de preparo 0–100** pelos essenciais presentes, com nível
  (`pronto`, `quase lá`, `frágil`, `começando do zero`) e lista de
  faltantes essenciais em ordem.
- **5 cenários urbanos com plano**: apagão prolongado, enchente, onda de
  calor, falta de água e evacuação rápida — antes, durante e depois.
- **Extras de verdade**: pet, bebê, medicamentos contínuos e revisão
  semestral da mochila.
- **Interface-mochila** escura premium com acento âmbar, compartimentos-
  cartão com costura tracejada de zíper, números grandes e pílulas.

## Demonstração (saída real, determinística)

```text
ARA 186 · Sobrevivência Urbana — Apagão prolongado
3 pessoa(s) × 3 dia(s) · preparo 88/100 (pronto) · essenciais 14/16
Água necessária: 28.5 L · comida: 18000 kcal · mochila atual ≈ 7.49 kg

Compartimentos da mochila:
  Água                    67%  (2 dentro, 1 faltando)
  Comida                  67%  (2 dentro, 1 faltando)
  Saúde                   25%  (1 dentro, 3 faltando)
  Luz & energia           50%  (2 dentro, 2 faltando)
  Documentos & dinheiro   50%  (2 dentro, 2 faltando)
  Higiene                 50%  (2 dentro, 2 faltando)
  Ferramentas             40%  (2 dentro, 3 faltando)
  Comunicação             50%  (1 dentro, 1 faltando)

Faltantes essenciais (nesta ordem):
  • [Saúde] Medicamentos de uso contínuo (reserva de 7 dias)
  • [Documentos & dinheiro] Contatos de emergência anotados no papel

Plano — antes:
  • Power bank e lanterna sempre carregados
  • Água reserva fora da geladeira (geladeira fechada segura ~4 h)
Plano — durante:
  • Desligue aparelhos da tomada para evitar surto na volta
  • Use lanterna, não vela perto de cortina/papel
  • Coma primeiro o que estraga da geladeira
Plano — depois:
  • Descarte comida que ficou acima de 5 °C por mais de 2 h
  • Recarregue tudo e anote o que faltou

Extras e manutenção:
  • Pet: ração e água para o período, guia, cópia da carteirinha de vacinação e foto dele com você.
  • Medicamentos contínuos: reserva de 7 dias na mochila e receita fotografada + no papel.
  • Revise a mochila a cada 6 meses: validade da comida/água, pilhas e tamanho das roupas das crianças.
Nota: preparo é probabilidade, não garantia. Em emergência real, ligue 193 (bombeiros), 192 (SAMU) ou 190 (polícia) — mochila nenhuma substitui socorro.
```

## Mochila

![Print da mochila](assets/print.png)

![Gráfico dos compartimentos](assets/grafico.svg)

## Como rodar

Pré-requisito: Python 3.12+.

```sh
./bin/ara186 demo                                 # auditoria fictícia
./bin/ara186 analisar exemplo/casa-exemplo.json   # sua casa (JSON)
./bin/ara186 grafico assets/grafico.svg           # gráfico determinístico
./bin/ara186 serve                                # http://127.0.0.1:1860
./bin/ara186 --version
make check                                        # testes + gráfico byte a byte
```

O JSON traz `pessoas`, `dias`, `cenario` (`apagao`, `enchente`,
`onda_de_calor`, `sem_agua`, `evacuacao`), `tem_pet`, `tem_bebe`,
`medicamentos_continuos` e `itens_presentes` (ids do catálogo). Veja
`exemplo/casa-exemplo.json`.

## API local

| Rota | O que devolve |
|---|---|
| `GET /` | mochila |
| `GET /api/health` | `{"ok":true,"agente":"ara186","porta":1860}` |
| `GET /api/demo` | relatório da demo em JSON |
| `POST /api/analisar` | relatório do JSON enviado |

## Testes

```sh
make test   # python3 -m unittest discover -s tests -v
```

Cobrem núcleo (água/comida, pet/bebê, score, compartimentos, cenários,
erros), demo/gráfico determinísticos e servidor (health, página, demo e POST).

## Privacidade e ressalva honesta

Tudo roda em `127.0.0.1:1860`, sem rede externa, sem CDN e sem telemetria.
Preparo é **probabilidade, não garantia** — e em emergência real o número
é 193 (bombeiros), 192 (SAMU) ou 190 (polícia). Mochila nenhuma substitui
socorro; ela só te dá tempo e calma até ele chegar.

## Licença

MIT © 2026 allyxzs — veja [LICENSE](LICENSE).
