produtos = []
r = ''

while r != '0':
    print('\n======== SISTEMA DE VENDAS ========\n')

    print('''1 - Cadastrar produto
2 - Listar produtos
3 - Consultar estoque
4 - Registrar venda
0 - Sair
''')

    r = input('Escolha uma opção: ').strip()

    # CADASTRAR PRODUTO
    if r == '1':
        nomeproduto = input('Nome do produto: ').lower().strip()

        while True:
            try:
                precoproduto = float(input('Valor do produto: '))
                if precoproduto < 0:
                    print('O preço não pode ser negativo.')
                    continue
                break
            except ValueError:
                print('Digite um valor válido.')

        while True:
            try:
                estoqueproduto = int(input('Quantidade em estoque: '))
                if estoqueproduto < 0:
                    print('O estoque não pode ser negativo.')
                    continue
                break
            except ValueError:
                print('Digite uma quantidade válida.')

        produto = {
            'Nome': nomeproduto,
            'Preco': precoproduto,
            'Estoque': estoqueproduto
        }

        produtos.append(produto)

        print('Produto cadastrado!')

    
    elif r == '2':
        print('\n========== LISTA DE PRODUTOS ==========\n')

        if not produtos:
            print('Sem produtos cadastrados.')
        else:
            for produto in produtos:
                print(
                    f"Nome: {produto['Nome']} | "
                    f"Preço: R$ {produto['Preco']:.2f} | "
                    f"Estoque: {produto['Estoque']}"
                )

    
    elif r == '3':
        qualconsulta = input(
            'Qual produto deseja consultar: '
        ).lower().strip()

        encontrou = False

        for produto in produtos:
            if qualconsulta == produto['Nome']:
                encontrou = True

                print(
                    f"Nome: {produto['Nome']} | "
                    f"Preço: R$ {produto['Preco']:.2f} | "
                    f"Estoque: {produto['Estoque']}"
                )

        if not encontrou:
            print('Produto não encontrado.')

    
    elif r == '4':
        venda = input(
            'Qual produto deseja vender: '
        ).lower().strip()

        encontrou = False

        for produto in produtos:
            if venda == produto['Nome']:
                encontrou = True

                while True:
                    try:
                        qtde = int(input('Quantidade: '))

                        if qtde <= 0:
                            print('A quantidade deve ser maior que zero.')
                            continue

                        break

                    except ValueError:
                        print('Digite uma quantidade válida.')

                if qtde <= produto['Estoque']:
                    novoestoque = produto['Estoque'] - qtde
                    produto['Estoque'] = novoestoque

                    vendavalor = produto['Preco'] * qtde

                    print('\nVenda realizada!')
                    print(f'Total da venda: R$ {vendavalor:.2f}')
                    print(f"Novo estoque: {produto['Estoque']}")

                else:
                    print('Quantidade de estoque insuficiente.')

        if not encontrou:
            print('Produto não encontrado.')


    elif r != '0':
        print('Opção inválida.')

print('Encerrando o sistema...')