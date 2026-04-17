def mostrar_moeda(num=0.0):
    texto = f"{num:.2f}".replace(".", ",")
    return texto

def adicionar_gasto(lista, descricao, valor):
    lista.append({"descricao":descricao, "valor":valor})

def listar_gastos(lista):
    if not lista:
        print("Não á nenhum gasto adicionado.")
        return False
    else:
        print("Lista de gastos:")
        for i, gasto in enumerate(lista, start=1):
            print(f"{i}° gasto: {gasto['descricao']}, R${mostrar_moeda(gasto['valor'])}")
        return True

def calcular_total(lista):
    total = 0
    for gasto in lista:
        total += gasto["valor"]
    return total

def apagar_gasto(lista, i):
    try:
        gasto = lista .pop(i)
        print(f"{gasto['descricao']} de R${mostrar_moeda(gasto['valor'])} excluido com sucesso")
    except IndexError:
        print("Gasto não encontrado")

def editar_gasto(lista, i, nova_desc, novo_valor):
    try:
        lista[i] = {"descricao":nova_desc, "valor":novo_valor}
        print(f"{lista[i]['descricao']} editado com sucesso")
    except IndexError:
        print("Gasto não encontrado")

