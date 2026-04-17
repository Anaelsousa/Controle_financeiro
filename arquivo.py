import json

def salvar_dados(lista):
    with open("dados.json", "w") as arquivo:
        json.dump(lista, arquivo, indent=4)

def carregar_dados():
    try:
        with open("dados.json", "r") as arquivo:
            lista = json.load(arquivo)
            return lista
    except FileNotFoundError:
        return []


