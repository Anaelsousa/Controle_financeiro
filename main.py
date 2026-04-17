from funcoes import adicionar_gasto, listar_gastos, calcular_total, apagar_gasto, editar_gasto, mostrar_moeda
from arquivo import salvar_dados, carregar_dados
from utils import menu, pausa, ler_float, ler_indice

lista_gastos = carregar_dados()

while True:
    menu()
    opcao = ler_float("Escolha: ")
    if opcao == 1:
        descricao = input("Digite a descrição do gasto:")
        valor = ler_float("Digite o valor: ")
        adicionar_gasto(lista_gastos, descricao, valor)
        print("Adicionado com sucesso")
    elif opcao == 2:
        listar_gastos(lista_gastos)
    elif opcao == 3:
        if lista_gastos:
            total = calcular_total(lista_gastos)
            print(f"Você gastou um total de R${mostrar_moeda(total)}")
        else:
            print("Nenhum gasto adicionado.")
    elif opcao ==4:
        listar_gastos(lista_gastos)
        indice = ler_indice(lista_gastos, "Digite o número do gasto que deseja editar: ", "Gasto não encomtrado")
        print(f"Editando {lista_gastos[indice]["descricao"]} de R${lista_gastos[indice]["valor"]:.2f}")
        nova_desc = input("Digite a nova descrição: ")
        novo_valor = ler_float("Digiite o novo valor: ")
        editar_gasto(lista_gastos, indice, nova_desc, novo_valor)
    elif opcao == 5:
        listar_gastos(lista_gastos)
        indice = ler_indice(lista_gastos, "Digite o numero do gasto para excluir: ", "Gasto não encontrado")
        apagar_gasto(lista_gastos, indice)
    elif opcao == 0:
        break
    else:
        print("Opção inválida")
    salvar_dados(lista_gastos)
    pausa()

print("Fim do programa")
