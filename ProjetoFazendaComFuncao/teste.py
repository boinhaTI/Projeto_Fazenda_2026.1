import datetime

usuarios = [["b", "b", "ADM", 1000]]
tipos_animais = [["Bovino", "Leite", 50, 500], ["Galinha", "Ovo", 1, 100]]
estoque_materia = [["Leite", 0], ["Ovo", 0]]
derivados_info = [["Queijo", "Leite", 20, 45.0], ["Caixa de Ovo", "Ovo", 12, 20.0]]  # [Nome, Materia, QtdNecessaria, PrecoVenda]

meus_animais = []  # [[Tipo, Saude]]
produtos_venda = [['Queijo', 0, 45.0], ["Caixa de Ovo", 0, 20.0]]  # [[Nome, Qtd, Preco]]
funcionarios = []  # [[Nome, Salario]]


while True:
    print("\n=== BEM VINDOS A FAZENDA FELIZARDO VIEIRA ===\n")
    print("1-Login()")
    print("2-Cadastrar()")
    print("0-Sair")
    op = input("Didite a opção: ")

    if op == "1":
        usuario = input("digite nome de usuario: ")
        logado = None

        for u in usuarios:
            if u[0] == usuario:
                if u[1] is None:
                    print("\n=== PRIMEIRO ACESSO AO SISTEMA ===")

                    novaSenha = input("Digite sua senha: ")
                    repetirNovaSenha = input("Confirme sua senha: ")

                    if novaSenha == repetirNovaSenha:
                        u[1] = novaSenha
                        print("Senha cadastrada com sucesso!")
                        logado = u

                    else:
                        print("Senhas não conferem!")
                else:
                    senha = input("digite sua senha: ")
                    if u[1] == senha:
                        logado = u
                    else:
                        print("Usuario ou senha inválidos!")
                break
        if logado is None:
            print("Usuário não encontrado")

        if logado:
            while True:
                if logado[2] == "ADM":
                    print(f"\nBEM VINDO AO MENU {logado[2]} Senhor(a) {logado[0]}")
                    print(f"O saldo da sua conta é R$ {logado[3]:.2f} reais")
                    print("\n1-Comprar animais")
                    print("2-Contratar funcionarios")
                    print("3-Ver estoque derivados")
                    print("4-Listar Funcionários")
                    print("5-Demitir Funcionários")
                    print("6-Imprimir Produtos Venda")
                    print("0-Sair")
                    op3 = input("Digite a opção: ")

                    if op3 == "1":
                        print("\nMERCADO DE ANIMAIS")
                        for i, j in enumerate(tipos_animais):
                            print(f"{i} - {j[0]} Preço unitario {j[3]:.2f} reais")

                        index = int(input("\nDigite o index que deseja: "))
                        quantidade = int(input(f"Digite a quantidade de {tipos_animais[index][0]}(s) deseja: "))

                        valorTotal = tipos_animais[index][3] * quantidade

                        if logado[3] >= valorTotal:
                            logado[3] -= valorTotal

                            for _ in range(quantidade):
                                meus_animais.append([tipos_animais[index][0], 100])

                            print(f"\nSucesso! Você comprou {quantidade} {tipos_animais[index][0]}(s).")
                            print(f"Custo total R$ {valorTotal:.2f} | Saldo atual {logado[3]:.2f}")
                        else:
                            print("\nSaldo insuficiente!")
                            print(f"Custo total R$ {valorTotal:.2f} | Saldo atual {logado[3]:.2f}")

                    elif op3 == "2":
                        nome = input("Digite o nome: ")
                        print("1-Cuidador | 2-Produtor")
                        escolha = input("Digite a opção: ")
                        usuario = input("Digite o nome do usuario: ")

                        if escolha == "1":

                            usuarios.append([usuario, None, "FUNC", 0])
                            funcionarios.append([nome, "CUIDADOR(a)", 1625])
                            print(f"\nFuncionario(a) {nome} contratado(a) com sucesso!")

                        elif escolha == "2":

                            usuarios.append([usuario, None, "FUNC", 0])
                            funcionarios.append([nome, "PRODUTOR(a)", 1625])
                            print(f"\nFuncionario(a) {nome} contratado(a) com sucesso!")

                        else:
                            print("Invalido")

                    elif op3 == "3":
                        for i in estoque_materia:
                            print(i)

                    elif op3 == "4":

                        print("\nLista de Funcionarios\n")
                        for i, j in enumerate(funcionarios):
                            print(f"ID: {i+1} | {j[0]} | {j[1]} | Salário: R$ {j[2]:.2f} reais")

                    elif op3 == "5":

                        if not funcionarios:
                            print("Não tem funcionarios cadsatrados!")
                        else:
                            print("\nLista de Funcionarios\n")
                            for i, j in enumerate(funcionarios):
                                print(f"ID: {i + 1} | {j[0]} | {j[2]}")
                            index = int(input("Digite a opção: "))
                            if index is not None:
                                print(f"{funcionarios[index-1][0]} demitido")
                                funcionarios.pop(index-1)

                    elif op3 == "6":
                        for i, j in enumerate(produtos_venda):
                            print(f"{i} - {j}")
                    elif op3 == "0":
                        break

                elif logado[2] == "FUNC":
                    print(f"\nBEM VINDO AO MENU {logado[2]}")
                    print("\n1-Registrar Produção")
                    print("2-Vacinar Animais")
                    print("3-Criar derivados para venda")
                    print("0-Sair")
                    op4 = input("Digite a opção: ")

                    if op4 == "1":
                        if not meus_animais:
                            print("A fazenda  não possui animais para produção")
                            continue
                        total_produzido = 0
                        animais_que_produziram = 0
                        for animal in meus_animais:
                            if animal[1] > 10:

                                for t in tipos_animais:
                                    if t[0] == animal[0]:
                                        materia = t[1]
                                        quant_gerada = t[2]

                                        for e in estoque_materia:
                                            if e[0].lower() == materia.lower():
                                                e[1] += quant_gerada
                                                total_produzido += quant_gerada
                                        animal[1] -= 5
                                        animais_que_produziram += 1
                            else:
                                print(f"Um {animal[0]} está muito fraco e não produziu!")
                        print(f"Produção concluida por {animais_que_produziram} animais.")
                        print(f"Total coletado no ciclo: {total_produzido} unidades")

                    elif op4 == "2":
                        custo_vacina = 30.0
                        if usuarios[0][3] >= custo_vacina:
                            for a in meus_animais: a[1] = 100
                            usuarios[0][3] -= custo_vacina
                            print("Todos os animais foram vacinados!")
                        else:
                            print("Sem dinheiro para vacinação!")

                    elif op4 == "3":
                        for i, d in enumerate(derivados_info):
                            print(f"{i} - {d[0]} (Usa {d[2]} de {d[1]})")
                        index = int(input("Digite o que quer fabricar? "))
                        quant_produto = 1

                        target = derivados_info[index]
                        encontrouMateira = False
                        for mat in estoque_materia:
                            if mat[0].lower() == target[1].lower():

                                encontrouMateira = True

                                if mat[1] >= target[2]:
                                    mat[1] -= target[2]

                                    for i in produtos_venda:
                                        if i[0].lower() == target[0].lower():
                                            i[1] += quant_produto
                                            print(f"{quant_produto} unidade(s) de {i[0]} fabricada(s)!")
                                else:
                                    faltando = target[2] - mat[1]
                                    print(f"\nEstoque insuficiente de {mat[0]}!")
                                    print(f"Necessário: {target[2]}")
                                    print(f"Disponível: {mat[1]}")
                                    print(f"Faltam {faltando} unidades.")
                        if not encontrouMateira:
                            print("Matéria-prima não encontrada!")
                    elif op4 == "0":
                        break

                elif logado[2] == "CLIENTE":
                    print(f"BEM VINDO AO MENU {usuarios[0][2]}")
                    print("\n1-Ver vitrine")
                    print("2-Comprar produtos")
                    print("3-Agendamento p/ retirar produto")
                    print("0-Sair")
                    op5 = input("Digite a opção: ")

                    while True:
                        if op5 == "3":
                            data = int(input("Digite a data: "))
                            datetime.date(data)

    elif op == "2":
        while True:
            print("\n=== MENU DE CADASTRO ===")
            print("\n1-Cadastrar ADM")
            print("2-Cadastrar Funcionario")
            print("3-Cadastrar Cliente")
            print("0-Volta ao menú anterior")
            op2 = input("Digite a opção: ")

            if op2 == "1":
                print("\n=== CADASTRO DE ADM ===")
                usuario = input("\nDigite o usuario: ")
                senha = input("Digite a senha: ")
                confirmaSenha = input("Confirme a senha: ")
                jaExiste = False

                if senha != confirmaSenha:
                    print("Senhas não conferem!")

                for existe in usuarios:
                    if existe[0] == usuario and existe[2] == "ADM":
                        jaExiste = True
                        break
                if jaExiste:
                    print("Já existe ADM")
                else:
                    usuarios.append([usuario, senha, "ADM", 1000])
            elif op2 == "2":
                print("\n=== CADASTRO DE FUNCIONARIOS ===")
                usuario = input("\nDigite o usuario: ")
                senha = input("Digite a senha: ")
                confirmaSenha = input("Confirme a senha: ")

                if senha != confirmaSenha:
                    print("Senhas não conferem!")
                else:
                    usuarios.append([usuario, senha, "FUNC", 0])
            elif op2 == "3":
                print("\n=== CADASTRO DE CLIENTES ===")
                usuario = input("\nDigite o usuario: ")
                senha = input("Digite a senha: ")
                confirmaSenha = input("Confirme a senha: ")

                if senha != confirmaSenha:
                    print("Senhas não conferem!")
                else:
                    usuarios.append([usuario, senha, "CLIENTE", 500])
                print()
            elif op2 == "4":
                for i, j in enumerate(usuarios):
                    print(f"{i+1}-", j)

            elif op2 != "0":
                print("Opção inválida!")
            else:
                break

    elif op == "0":
        break;
