# Trabalho supermercado python (M1)
# Grupo:
# Guilherme Krieger Ferreira , código de pessoa: 8463832
# Victor Hugo Nicolau, código de pessoa: 8220018
# Thifany Ribeiro Rodrigues, código de pessoa: 8220590

arroz = 25.50
feijao = 8.90
oleo = 7.0
cafe = 50.0
leite = 4.50

cont_arroz = 0
cont_feijao = 0
cont_oleo = 0
cont_cafe = 0
cont_leite = 0

preco_arroz = 0
preco_feijao = 0
preco_oleo = 0
preco_cafe = 0
preco_leite = 0

valor_total = 0

while True:
    print("****MENU SUPERMERCADO****")
    print("1. Adicionar itens ao carrinho")
    print("2. Ver total da compra")
    print("3. Finalizar compra")
    opcao = input("Escolha uma opção (1-3): ").strip()

    if opcao == '1':
        print("Itens disponíveis no estoque: arroz, feijão, óleo, café, leite")
        item = input("Digite o nome do item para adicionar: ").lower().strip()

        if item == 'arroz':
            entrada = False
            while entrada == False:
                quantidade = input(
                    "Digite a quantidade de arroz que deseja adcionar: ").strip()
                if quantidade.isnumeric():
                    entrada = True
                else:
                    print("Quantidade inválida. Tente novamente.")
                    entrada = False
                    continue
                quantidade = int(quantidade)
                if quantidade <= 0:
                    print("Quantidade inválida. Tente novamente.")
                    entrada = False
                    continue
                else:
                    entrada = True

            cont_arroz += quantidade
            preco_arroz += (arroz * quantidade)

            if cont_arroz > 3:
                print("Desconto de 3% aplicado no arroz por compra acima de 3 unidades.")

            print(f"{quantidade} unidade(s) de Arroz adcionada(s)")
        elif item == 'feijao' or item == 'feijão':
            entrada = False
            while entrada == False:
                quantidade = input(
                    "Digite a quantidade de feijão que deseja adcionar: ").strip()
                if quantidade.isnumeric():
                    entrada = True
                else:
                    print("Quantidade inválida. Tente novamente.")
                    entrada = False
                    continue
                quantidade = int(quantidade)
                if quantidade <= 0:
                    print("Quantidade inválida. Tente novamente.")
                    entrada = False
                    continue
                else:
                    entrada = True

            cont_feijao += quantidade
            preco_feijao += (feijao * quantidade)

            if cont_feijao > 3:
                print(
                    "Desconto de 3% aplicado no feijão por compra acima de 3 unidades.")

            print(f"{quantidade} unidade(s) de feijão adicionada(s)")
        elif item == 'oleo' or item == 'óleo':
            entrada = False
            while entrada == False:
                quantidade = input(
                    "Digite a quantidade de óleo que deseja adcionar: ").strip()
                if quantidade.isnumeric():
                    entrada = True
                else:
                    print("Quantidade inválida. Tente novamente.")
                    entrada = False
                    continue
                quantidade = int(quantidade)
                if quantidade <= 0:
                    print("Quantidade inválida. Tente novamente.")
                    entrada = False
                    continue
                else:
                    entrada = True

            cont_oleo += quantidade
            preco_oleo += (oleo * quantidade)

            if cont_oleo > 3:
                print("Desconto de 3% aplicado no óleo por compra acima de 3 unidades.")

            print(f"{quantidade} unidade(s) de oleo adicionada(s)")
        elif item == 'cafe' or item == 'café':
            entrada = False
            while entrada == False:
                quantidade = input(
                    "Digite a quantidade de café que deseja adcionar: ").strip()
                if quantidade.isnumeric():
                    entrada = True
                else:
                    print("Quantidade inválida. Tente novamente.")
                    entrada = False
                    continue
                quantidade = int(quantidade)
                if quantidade <= 0:
                    print("Quantidade inválida. Tente novamente.")
                    entrada = False
                    continue
                else:
                    entrada = True

            cont_cafe += quantidade
            preco_cafe += (cafe * quantidade)

            if cont_cafe > 3:
                print("Desconto de 3% aplicado no café por compra acima de 3 unidades.")

            print(f"{quantidade} unidade(s) de café adicionada(s)")
        elif item == 'leite':
            entrada = False
            while entrada == False:
                quantidade = input(
                    "Digite a quantidade de leite que deseja adcionar: ").strip()
                if quantidade.isnumeric():
                    entrada = True
                else:
                    print("Quantidade inválida. Tente novamente.")
                    entrada = False
                    continue
                quantidade = int(quantidade)
                if quantidade <= 0:
                    print("Quantidade inválida. Tente novamente.")
                    entrada = False
                    continue
                else:
                    entrada = True

            cont_leite += quantidade
            preco_leite += (leite * quantidade)

            if cont_leite > 3:
                print("Desconto de 3% aplicado no leite por compra acima de 3 unidades.")

            print(f"{quantidade} unidade(s) de leite adicionada(s)")
        else:
            print("Item não encontrado. Digite um item disponível no estoque.")

    elif opcao == '2':
        valor_total = preco_arroz + preco_feijao + preco_oleo + preco_cafe + preco_leite
        print(f"O valor total atual da compra é: R$ {valor_total:.2f}")

    elif opcao == '3':
        # Calcula desconto

        if cont_arroz > 3:
            preco_arroz = preco_arroz - (preco_arroz * (0.03))
        if cont_cafe > 3:
            preco_cafe = preco_cafe - (preco_cafe * (0.03))
        if cont_feijao > 3:
            preco_feijao = preco_feijao - (preco_feijao * (0.03))
        if cont_leite > 3:
            preco_leite = preco_leite - (preco_leite * (0.03))
        if cont_oleo > 3:
            preco_oleo = preco_oleo - (preco_oleo * (0.03))

        valor_total = preco_arroz + preco_feijao + preco_oleo + preco_cafe + preco_leite

        desconto = 0
        if valor_total > 200:
            desconto = 15
        elif 100 <= valor_total <= 200:
            desconto = 10

        # Exibe recibo
        print("========================= RECIBO ========================")
        print("-------------------- ITENS COMPRADOS --------------------")
        print("Qtd. \tProduto \t\t(Preço Un.)\tSubtotal")
        print("---------------------------------------------------------")
        if cont_arroz >= 1:
            print(f"{cont_arroz} \tArroz \t\t\t(R$ {arroz})\tR$ {preco_arroz:.2f}")

            if cont_arroz > 3:
                print("\t-> Desconto de 3% por volume aplicado .")
        if cont_feijao >= 1:
            print(
                f"{cont_feijao} \tFeijão \t\t\t(R$ {feijao})\tR$ {preco_feijao:.2f}")

            if cont_feijao > 3:
                print("\t-> Desconto de 3% por volume aplicado .")
        if cont_oleo >= 1:
            print(f"{cont_oleo} \tÓleo \t\t\t(R$ {oleo})\tR$ {preco_oleo:.2f}")

            if cont_oleo > 3:
                print("\t-> Desconto de 3% por volume aplicado .")
        if cont_cafe >= 1:
            print(f"{cont_cafe} \tCafé \t\t\t(R$ {cafe})\tR$ {preco_cafe:.2f}")

            if cont_cafe > 3:
                print("\t-> Desconto de 3% por volume aplicado .")
        if cont_leite >= 1:
            print(f"{cont_leite} \tLeite \t\t\t(R$ {leite})\tR$ {preco_leite:.2f}")

            if cont_leite > 3:
                print("\t-> Desconto de 3% por volume aplicado .")
        print("---------------------------------------------------------")
        print(f"Total Bruto: \t\t\t\t\tR$ {valor_total:.2f}")
        if desconto > 0:
            print(
                f"Desconto da compra ({desconto})%: \t\t\t R$ {(valor_total * desconto/100):.2f}")
        else:
            print("Nenhum desconto aplicado.")
        print("---------------------------------------------------------")
        print(
            f"Valor Final a Pagar: \t\t\t\tR$ {valor_total - (valor_total * desconto/100):.2f}")
        print("=========================================================")
        print("Volte sempre!")
        break

    else:
        print("Opção inválida. Escolha uma opção entre 1 e 3.")
