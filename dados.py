import json
from datetime import datetime

from config import ARQUIVO, LOCAIS


dados = {"itens": [], "consumiveis": [], "registro": []}
usuario = {"nome": ""}


def carregar():
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            dados_salvos = json.load(arquivo)
            dados.update(dados_salvos)
            LOCAIS.update(dados_salvos.get("locais", {}))
    except FileNotFoundError:
        exemplos = [
            ("Microfone", "Sede", "Sala de Podcast"),
            ("Projetor", "Sede", "Sala de Treinamentos"),
            ("Caixa de som", "Estoque", "Prateleiras"),
            ("Banner Luz", "Estoque", "Caixas de Evento"),
        ]
        for nome, local, sala in exemplos:
            dados["itens"].append({
                "nome": nome,
                "local": local,
                "sala": sala,
                "status": "No local",
                "evento": "",
            })
        dados["consumiveis"].append({
            "nome": "Café",
            "local": "Sede",
            "qtd": 6,
            "minimo": 3,
        })
        dados["consumiveis"].append({
            "nome": "Papel higiênico",
            "local": "Sede",
            "qtd": 12,
            "minimo": 8,
        })


def salvar():
    dados["locais"] = LOCAIS
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=2)


def registrar(texto):
    data = datetime.now().strftime("%d/%m/%Y")
    dados["registro"].append(data + " | " + usuario["nome"] + " | " + texto)
    salvar()
