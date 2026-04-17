# Controle Financeiro Pessoal 💰

Um sistema simples e eficiente em Python para gerenciar gastos diários, desenvolvido para praticar conceitos de lógica de programação, modularização e persistência de dados.

## 🚀 Funcionalidades

- **Adicionar Gastos:** Registre uma descrição e o valor do gasto.
- **Listagem Detalhada:** Visualize todos os gastos formatados em moeda brasileira (R$).
- **Cálculo de Total:** Veja a soma de todas as despesas registradas.
- **Edição e Exclusão:** Altere ou remova registros facilmente através de índices validados.
- **Persistência de Dados:** Todos os dados são salvos automaticamente em um arquivo `dados.json`.

## 📦 Estrutura do Projeto

O projeto é modularizado para manter o código limpo e organizado:

- `main.py`: Onde o loop principal acontece e as opções do menu são gerenciadas.
- `funcoes.py`: Contém o "core" das operações (adicionar, listar, somar, editar e apagar).
- `arquivo.py`: Gerencia a leitura e escrita no arquivo JSON para salvar os dados.
- `utils.py`: Funções de utilidade para interface, como limpeza de tela, pausas e validações de entrada de números.

## 🛠️ Como Usar

1. **Execução:** Rode o arquivo `main.py` no seu terminal.
2. **Menu Interativo:**
   - Use a opção `1` para cadastrar uma nova despesa.
   - Use a opção `2` para ver sua lista atual (útil para identificar o número de um gasto que deseja excluir ou editar).
   - Use a opção `3` para ter um resumo rápido do seu saldo total de gastos.
   - Use as opções `4` ou `5` para modificar ou remover itens da lista usando o índice (ex: 1 para o primeiro gasto).
3. **Sair:** A opção `0` encerra o programa com segurança, garantindo que tudo foi salvo.
