import ijson
import json
import pandas as pd

def main():
    csvCartas = []
    criarCSVCores()
    csvCartaCores = []
    csvTipos = []
    csvCartasTipos = []
    csvEdicoes = []
    csvFormatos = []
    csvCartaFormato = []

    with open("raw/AllPrintings.json", "rb") as arquivo:
        tiposAdicionados = {}
        formatosAdicionados = {}
        formatoContagem = 1
        tipoContagem = 1
        edicoes = ijson.kvitems(arquivo, "data")
        for sigla, dadosEdicoes in edicoes:
            nomeEdicao = dadosEdicoes.get("name")
            dataLancamento = dadosEdicoes.get("releaseDate")
            tipoEdicao = dadosEdicoes.get("type")
            tamanho = dadosEdicoes.get("baseSetSize")
            
            csvEdicoes.append({
                "Sigla": sigla,
                "Nome": nomeEdicao,
                "Lancamento": dataLancamento,
                "Tipo": tipoEdicao,
                "Tamanho": tamanho
            })

            cartas = dadosEdicoes.get("cards", [])
            for carta in cartas:
                if not "paper" in carta.get("availability", []):
                    continue
                uuid = carta.get("uuid")
                nome = carta.get("name").title()
                cmc = carta.get("convertedManaCost", 0.0)
                raridade = carta.get("rarity")
                numeroEdicao = carta.get("number")
                cores = carta.get("colorIdentity", [])

                tiposPrincipais = carta.get("types", [])
                subtipos = carta.get("subtypes", [])
                supertipos = carta.get("supertypes", [])
                todosTipos = tiposPrincipais + subtipos + supertipos
                
                poder = limparStatus(carta.get("power"))
                defesa = limparStatus(carta.get("toughness"))

                formatos = carta.get("legalities", {})

                for formato, status in formatos.items():
                    if not formato in formatosAdicionados:
                        formatosAdicionados[formato] = formatoContagem
                        csvFormatos.append({
                            "FormatoID": formatoContagem,
                            "FormatoNome":formato
                        })
                        formatoContagem += 1
                    formatoId = formatosAdicionados[formato]
                    csvCartaFormato.append({
                        "UUID": uuid,
                        "FormatoID": formatoId,
                        "Status": status 
                    })

                for tipo in todosTipos:
                    if not tipo in tiposAdicionados:
                        tiposAdicionados[tipo] = tipoContagem
                        csvTipos.append({
                            "TipoID": tipoContagem,
                            "Tipo": tipo
                        })
                        tipoContagem += 1
                    idTipo = tiposAdicionados[tipo]
                    csvCartasTipos.append({
                        "UUID": uuid,
                        "TipoID": idTipo
                    })

                if not cores:
                    csvCartaCores.append({
                        "UUID": uuid,
                        "CorID": "I"
                    })
                else:
                    for corID in cores:
                        csvCartaCores.append({
                            "UUID": uuid,
                            "CorID": corID
                        })

                csvCartas.append({
                    "UUID": uuid,
                    "Nome": nome,
                    "CMC": cmc,
                    "Raridade": raridade,
                    "nEdicao": numeroEdicao,
                    "Poder": poder,
                    "Defesa": defesa,
                    "Edicao": sigla
                    })
    criarCSVCartas(csvCartas)
    criarCSVCartaCor(csvCartaCores)
    criarCSVTipos(csvTipos)
    criarCSVCartaTipo(csvCartasTipos)
    criarCSVEdicoes(csvEdicoes)
    criarCSVFormatos(csvFormatos)
    criarCSVCartasFormatos(csvCartaFormato)

def limparStatus(valor):
    if valor is None:
        return None
    valor = str(valor)
    if "*" in valor or "+" in valor or "-" in valor:
        return 0.0
    try:
        return float(valor)
    except ValueError:
        return 0.0

def criarCSVCores():
    dadosCores = {
        "CorID": ["I", "U", "W", "G", "B", "R"],
        "CorNome": ["Incolor", "Azul", "Branco", "Verde", "Preto", "Vermelho"]
    }
    df = pd.DataFrame(dadosCores)
    df.to_csv("data/cores.csv", index=False, encoding="utf-8")

def criarCSVCartas(cartaLista):
    df = pd.DataFrame(cartaLista)
    df.to_csv("data/cartas.csv", index=False, encoding="utf-8")

def criarCSVCartaCor(relacaoLista):
    df = pd.DataFrame(relacaoLista)
    df.to_csv("data/relacionamentoCartaCores.csv", index=False, encoding="utf-8")

def criarCSVTipos(tipoLista):
    df = pd.DataFrame(tipoLista)
    df.to_csv("data/tipos.csv", index=False, encoding="utf-8")

def criarCSVCartaTipo(relacaoLista):
    df = pd.DataFrame(relacaoLista)
    df.to_csv("data/relacionamentoCartaTipos.csv", index=False, encoding="utf-8")

def criarCSVEdicoes(edicoesLista):
    df = pd.DataFrame(edicoesLista)
    df.to_csv("data/edicoes.csv", index=False, encoding="utf-8")

def criarCSVFormatos(formatosLista):
    df = pd.DataFrame(formatosLista)
    df.to_csv("data/formatos.csv", index=False, encoding="utf-8")

def criarCSVCartasFormatos(relacaoLista):
    df = pd.DataFrame(relacaoLista)
    df.to_csv("data/relacionamentoCartaFormato.csv", index=False, encoding="utf-8")

if __name__ == "__main__":
    main()