"""ARA 186 · Sobrevivência Urbana — preparo para imprevistos na cidade.

Núcleo puro: dimensiona água/comida por pessoas e dias, audita a mochila
de emergência por compartimentos, pontua o preparo e monta plano por
cenário. Sem rede, sem dependências.
"""

# Compartimento -> itens (id, nome, peso_g, essencial)
CATALOGO = {
    "Água": [
        ("agua_reserva", "Água mineral reserva (garrafas)", 3000, True),
        ("filtro_agua", "Filtro de água portátil ou pastilhas purificadoras", 120, True),
        ("garrafa_vazia", "Garrafa vazia resistente (1 L)", 150, False),
    ],
    "Comida": [
        ("comida_72h", "Comida não perecível para o período (barras, enlatados)", 1800, True),
        ("abridor", "Abridor de latas manual", 60, True),
        ("talheres", "Talheres e copo reutilizáveis", 120, False),
    ],
    "Saúde": [
        ("primeiros_socorros", "Kit de primeiros socorros (curativos, gaze, antisséptico)", 450, True),
        ("medicamentos", "Medicamentos de uso contínuo (reserva de 7 dias)", 100, True),
        ("mascaras", "Máscaras e luvas descartáveis", 80, False),
        ("protetor_solar", "Protetor solar e repelente", 180, False),
    ],
    "Luz & energia": [
        ("lanterna", "Lanterna (com pilhas extras)", 220, True),
        ("powerbank", "Power bank carregado + cabos", 350, True),
        ("velas", "Velas e isqueiro/fósforos à prova d'água", 150, False),
        ("radio", "Rádio portátil a pilha/manivela", 300, False),
    ],
    "Documentos & dinheiro": [
        ("docs_copias", "Cópias dos documentos em saco impermeável", 60, True),
        ("dinheiro_vivo", "Dinheiro vivo em notas pequenas", 30, True),
        ("contatos_papel", "Contatos de emergência anotados no papel", 10, True),
        ("chaves_reserva", "Chaves reserva de casa/carro", 40, False),
    ],
    "Higiene": [
        ("higiene_basica", "Escova/pasta, sabonete, papel higiênico", 300, True),
        ("alcool_gel", "Álcool em gel", 120, False),
        ("troca_roupa", "Troca de roupa completa em saco estanque", 700, True),
        ("cobertor_termico", "Cobertor térmico de emergência", 60, False),
    ],
    "Ferramentas": [
        ("canivete", "Canivete multiferramenta", 180, True),
        ("fita_adesiva", "Fita adesiva (silver tape)", 200, False),
        ("corda", "Corda fina (10 m)", 250, False),
        ("apito", "Apito de emergência", 20, True),
        ("sacos_lixo", "Sacos de lixo reforçados", 100, False),
    ],
    "Comunicação": [
        ("celular_carregado", "Celular carregado + plano de encontro combinado", 200, True),
        ("mapa_papel", "Mapa da cidade em papel com rotas marcadas", 50, False),
    ],
}

CENARIOS = {
    "apagao": {
        "nome": "Apagão prolongado",
        "antes": ["Power bank e lanterna sempre carregados", "Água reserva fora da geladeira (geladeira fechada segura ~4 h)"],
        "durante": ["Desligue aparelhos da tomada para evitar surto na volta", "Use lanterna, não vela perto de cortina/papel", "Coma primeiro o que estraga da geladeira"],
        "depois": ["Descarte comida que ficou acima de 5 °C por mais de 2 h", "Recarregue tudo e anote o que faltou"],
    },
    "enchente": {
        "nome": "Enchente / alagamento",
        "antes": ["Mochila e documentos em lugar alto", "Saiba a rota a pé para o ponto alto mais próximo"],
        "durante": ["Nunca atravesse água acima do tornozelo — 15 cm derrubam, 60 cm levam carro", "Desligue o disjuntor se a água entrar em casa", "Água de enchente é contaminada: não beba, não deixe criança brincar"],
        "depois": ["Fotografe danos antes de limpar", "Desinfete tudo que a água tocou; jogue comida e remédio atingidos"],
    },
    "onda_de_calor": {
        "nome": "Onda de calor",
        "antes": ["Água extra e sais de reidratação na mochila", "Identifique o cômodo mais fresco e lugares públicos climatizados"],
        "durante": ["Beba água antes da sede; idosos e crianças primeiro", "Sinais de insolação: pele seca e quente, confusão — resfrie e procure atendimento", "Nunca deixe pessoa ou pet em carro fechado, nem por minutos"],
        "depois": ["Reponha água e eletrólitos", "Revise quem mora sozinho no prédio/rua"],
    },
    "sem_agua": {
        "nome": "Falta de água na rede",
        "antes": ["Reserva mínima de 3 L por pessoa por dia", "Baldes limpos e pastilhas purificadoras"],
        "durante": ["Priorize beber e cozinhar; banho vira pano úmido", "Reaproveite água do banho para descarga", "Ferva ou purifique água de fonte duvidosa"],
        "depois": ["Esvazie e limpe recipientes improvisados", "Reponha a reserva antes de relaxar"],
    },
    "evacuacao": {
        "nome": "Evacuação rápida (incêndio, vazamento de gás)",
        "antes": ["Mochila perto da porta, não no fundo do armário", "Duas rotas de saída combinadas com todos da casa", "Ponto de encontro fora do prédio, todo mundo sabe onde"],
        "durante": ["Saiu, não volta buscar nada — documento nenhum vale uma vida", "Fumaça: abaixe-se, pano úmido no rosto, nunca use elevador", "Cheiro de gás: não acenda luz nem fósforo; saia e ligue 193 de fora"],
        "depois": ["Só retorne com liberação dos bombeiros/defesa civil", "Avise familiares pelo ponto de encontro, não voltando ao local"],
    },
}

AGUA_L_PESSOA_DIA = 3.0
KCAL_PESSOA_DIA = 2000


def _ids_catalogo():
    return {item[0]: (comp, item) for comp, itens in CATALOGO.items() for item in itens}


def analisar(entrada):
    pessoas = int(entrada.get("pessoas", 0))
    dias = int(entrada.get("dias", 0))
    if not 1 <= pessoas <= 30:
        raise ValueError("pessoas deve estar entre 1 e 30")
    if not 1 <= dias <= 30:
        raise ValueError("dias deve estar entre 1 e 30")
    cenario_id = entrada.get("cenario", "apagao")
    if cenario_id not in CENARIOS:
        raise ValueError(f"cenário desconhecido: {cenario_id} (opções: {', '.join(CENARIOS)})")
    presentes = set(entrada.get("itens_presentes", []))
    catalogo = _ids_catalogo()
    desconhecidos = presentes - set(catalogo)
    if desconhecidos:
        raise ValueError(f"itens fora do catálogo: {', '.join(sorted(desconhecidos))}")

    agua = AGUA_L_PESSOA_DIA * pessoas * dias
    if entrada.get("tem_pet"):
        agua += 0.5 * dias
    if entrada.get("tem_bebe"):
        agua += 1.0 * dias  # fórmula/higiene do bebê
    kcal = KCAL_PESSOA_DIA * pessoas * dias

    compartimentos = []
    essenciais_total = essenciais_presentes = 0
    faltantes = []
    peso_g = 0
    for comp, itens in CATALOGO.items():
        dentro, fora = [], []
        for item_id, nome, peso, essencial in itens:
            registro = {"id": item_id, "nome": nome, "peso_g": peso, "essencial": essencial}
            if item_id in presentes:
                dentro.append(registro)
                peso_g += peso
                if essencial:
                    essenciais_presentes += 1
            else:
                fora.append(registro)
                if essencial:
                    faltantes.append({"compartimento": comp, **registro})
            if essencial:
                essenciais_total += 1
        compartimentos.append({
            "nome": comp,
            "presentes": dentro,
            "faltantes": fora,
            "completo_pct": round(100 * len(dentro) / len(itens)),
        })

    score = round(100 * essenciais_presentes / essenciais_total) if essenciais_total else 0
    if score >= 85:
        nivel = "pronto"
    elif score >= 60:
        nivel = "quase lá"
    elif score >= 35:
        nivel = "frágil"
    else:
        nivel = "começando do zero"

    cenario = CENARIOS[cenario_id]
    return {
        "pessoas": pessoas,
        "dias": dias,
        "cenario": cenario["nome"],
        "cenario_id": cenario_id,
        "agua_litros": agua,
        "comida_kcal": kcal,
        "peso_mochila_kg": round(peso_g / 1000, 2),
        "score_preparo": score,
        "nivel": nivel,
        "essenciais_presentes": essenciais_presentes,
        "essenciais_total": essenciais_total,
        "compartimentos": compartimentos,
        "faltantes_essenciais": faltantes,
        "plano": {"antes": cenario["antes"], "durante": cenario["durante"], "depois": cenario["depois"]},
        "extras": _extras(entrada),
    }


def _extras(entrada):
    extras = []
    if entrada.get("tem_pet"):
        extras.append("Pet: ração e água para o período, guia, cópia da carteirinha de vacinação e foto dele com você.")
    if entrada.get("tem_bebe"):
        extras.append("Bebê: fraldas, fórmula/alimento, lenços e uma troca a mais — bebê não espera a crise passar.")
    if entrada.get("medicamentos_continuos"):
        extras.append("Medicamentos contínuos: reserva de 7 dias na mochila e receita fotografada + no papel.")
    extras.append("Revise a mochila a cada 6 meses: validade da comida/água, pilhas e tamanho das roupas das crianças.")
    return extras


def entrada_demo():
    return {
        "pessoas": 3,
        "dias": 3,
        "cenario": "apagao",
        "tem_pet": True,
        "tem_bebe": False,
        "medicamentos_continuos": True,
        "itens_presentes": [
            "agua_reserva", "filtro_agua", "comida_72h", "abridor",
            "primeiros_socorros", "lanterna", "powerbank", "docs_copias",
            "dinheiro_vivo", "higiene_basica", "canivete", "apito",
            "celular_carregado", "troca_roupa",
        ],
    }


def relatorio_demo():
    return analisar(entrada_demo())


def texto_relatorio(r):
    linhas = []
    linhas.append(f"ARA 186 · Sobrevivência Urbana — {r['cenario']}")
    linhas.append(
        f"{r['pessoas']} pessoa(s) × {r['dias']} dia(s) · preparo {r['score_preparo']}/100 ({r['nivel']}) · "
        f"essenciais {r['essenciais_presentes']}/{r['essenciais_total']}"
    )
    linhas.append(
        f"Água necessária: {r['agua_litros']:g} L · comida: {r['comida_kcal']} kcal · "
        f"mochila atual ≈ {r['peso_mochila_kg']} kg"
    )
    linhas.append("")
    linhas.append("Compartimentos da mochila:")
    for comp in r["compartimentos"]:
        linhas.append(f"  {comp['nome']:<22} {comp['completo_pct']:>3}%  "
                      f"({len(comp['presentes'])} dentro, {len(comp['faltantes'])} faltando)")
    if r["faltantes_essenciais"]:
        linhas.append("")
        linhas.append("Faltantes essenciais (nesta ordem):")
        for f in r["faltantes_essenciais"]:
            linhas.append(f"  • [{f['compartimento']}] {f['nome']}")
    linhas.append("")
    for fase in ("antes", "durante", "depois"):
        linhas.append(f"Plano — {fase}:")
        for passo in r["plano"][fase]:
            linhas.append(f"  • {passo}")
    linhas.append("")
    linhas.append("Extras e manutenção:")
    for e in r["extras"]:
        linhas.append(f"  • {e}")
    linhas.append(
        "Nota: preparo é probabilidade, não garantia. Em emergência real, "
        "ligue 193 (bombeiros), 192 (SAMU) ou 190 (polícia) — mochila nenhuma substitui socorro."
    )
    return "\n".join(linhas) + "\n"


def grafico_svg(r):
    """Barras de completude por compartimento. Determinístico byte a byte."""
    largura, margem, altura_linha = 880, 250, 46
    altura = 120 + len(r["compartimentos"]) * altura_linha + 30
    area = largura - margem - 90
    partes = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{largura}" height="{altura}" viewBox="0 0 {largura} {altura}">',
        '<rect width="100%" height="100%" fill="#0d0a05"/>',
        '<text x="36" y="48" font-family="sans-serif" font-size="26" font-weight="bold" fill="#fdf6ec">Sobrevivência Urbana · mochila de emergência</text>',
        f'<text x="36" y="76" font-family="sans-serif" font-size="15" fill="#c2a87e">preparo {r["score_preparo"]}/100 ({r["nivel"]}) · {r["agua_litros"]:g} L de água · {r["pessoas"]} pessoa(s) × {r["dias"]} dia(s)</text>',
    ]
    for i, comp in enumerate(r["compartimentos"]):
        y = 110 + i * altura_linha
        pct = comp["completo_pct"]
        w = round(area * pct / 100)
        cor = "#37e08b" if pct == 100 else "#ffb02e" if pct >= 50 else "#ff2d3f"
        partes.append(f'<text x="36" y="{y + 17}" font-family="sans-serif" font-size="15" fill="#f5ead6">{comp["nome"]}</text>')
        partes.append(f'<rect x="{margem}" y="{y}" width="{area}" height="18" rx="9" fill="#2a2113"/>')
        partes.append(f'<rect x="{margem}" y="{y}" width="{w}" height="18" rx="9" fill="{cor}"/>')
        partes.append(f'<text x="{margem + area + 12}" y="{y + 15}" font-family="sans-serif" font-size="15" font-weight="bold" fill="{cor}">{pct}%</text>')
    partes.append("</svg>")
    return "\n".join(partes) + "\n"
