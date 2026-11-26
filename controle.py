from dados import dados, registrar


def retirar_itens(marcados, evento):
    """Retira os itens selecionados e devolve os nomes que já estavam em evento."""
    ja_fora = []
    for indice in marcados:
        item = dados["itens"][indice]
        if item["status"] == "Em evento":
            ja_fora.append(item["nome"])
        else:
            item["status"] = "Em evento"
            item["evento"] = evento
            registrar(
                f"SAÍDA: {item['nome']} de {item['local']} > "
                f"{item['sala']} para {evento}"
            )
    return ja_fora


def devolver_itens(marcados):
    for indice in marcados:
        item = dados["itens"][indice]
        if item["status"] == "Em evento":
            evento = item["evento"]
            item["status"] = "No local"
            item["evento"] = ""
            registrar(
                f"VOLTA: {item['nome']} do evento {evento} "
                f"para {item['local']} > {item['sala']}"
            )


def texto_o_que_esta_fora():
    linhas = []
    for item in dados["itens"]:
        if item["status"] == "Em evento":
            linhas.append(f"{item['nome']}  →  {item['evento']}")
    if not linhas:
        return "Tudo está guardado no lugar!"
    return "\n".join(linhas)
