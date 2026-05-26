import os

opcao = 0

while True:
    os.system('cls')
    print('Controle de Estoque')
    print('1. Usuários')
    print('2. Produtos')
    print('3. Vendas')
    print('0. Sair')

    opcao = int(input('Digite a opção desejada: '))

    if(opcao == 1):
        print('Usuarios')
    elif(opcao == 2):
        print('Produtos')
    elif(opcao == 3):
        print('Vendas')
    elif(opcao == 0):
        print('Saindo...')
        break
    else:
        print('Opção inválida...')
