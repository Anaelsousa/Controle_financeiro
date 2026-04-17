import os

def menu():
    os.system("cls")
    print("Controle financeiro\n", "-"*50)
    print("Menu principal")
    print("1 para adicionar gasto")
    print("2 para listar gastos")
    print("3 para ver total gasto")
    print("4 para editar gasto")
    print("5 para excluir um gasto")
    print("0 para sair")

def pausa():
    input("Pressione enter para continuar")

def ler_float(mensagem):
    while True:
        try:
            valor = float(input(mensagem))
            break
        except ValueError:
            print("Digite somente números")
    return valor

def ler_indice(lista, mensagem, mensagem_erro="Indice não encontrado"):
    while True:
        try:
            indice= int(input(mensagem))
            if 1 <= indice <= len(lista):
                break
            else:
                print(mensagem_erro)
        except ValueError:
            print("Digite apenas números inteiros")
    return indice-1
