from ProjetoFazendaComFuncao.main import login

while True:
    print("\n1-Login 0-Sair")
    op = input("Digite aqui: ")

    if op == "1":
        logado = login()

        if not logado:
            print("Erro login")
            continue

        while True:
            if logado[2] == "ADM":
                print(f"\n💰 Saldo: {logado[3]}")
                print("1-Comprar Animal")
                print("2-Produzir")
                print("3-Fabricar")
                print("4-Estoque")
                print("5-Resumo")
                print("6-Saúde")
                print("7-Vender Animal")
                print("8-Contratar")
                print("9-Listar Função")
                print("10-Demitir")
                print("11-Passar Dia")
                print("0-Sair")

                op2 = input()

                if op2 == "1":
                    comprar_animal(logado)
                elif op2 == "2":
                    produzir()
                elif op2 == "3":
                    fabricar()
                elif op2 == "4":
                    ver_estoque()
                elif op2 == "5":
                    resumo_animais()
                elif op2 == "6":
                    relatorio_saude()
                elif op2 == "7":
                    vender_animal(logado)
                elif op2 == "8":
                    contratar_funcionario()
                elif op2 == "9":
                    listar_funcionarios()
                elif op2 == "10":
                    demitir_funcionario()
                elif op2 == "11":
                    passar_dia(logado)
                elif op2 == "0":
                    break

            elif logado[2] == "CLIENTE":
                print(f"\n💳 Carteira: {logado[3]}")
                print("1-Vitrine 2-Comprar Produto 3-Comprar Animal 0-Sair")

                op3 = input()

                if op3 == "1":
                    vitrine()
                elif op3 == "2":
                    comprar_produto(logado)
                elif op3 == "3":
                    comprar_animal_cliente(logado)
                elif op3 == "0":
                    break

    elif op == "0":
        break