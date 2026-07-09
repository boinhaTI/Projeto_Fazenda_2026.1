import os

# Dados Iniciais
usuarios = [["admin", "123", "ADM", 1000.0], ["cliente", "123", "CLIENTE", 500.0]]  # [user, senha, tipo, carteira]
tipos_animais = [["Bovino", "Leite", 50, 500.0], ["Galinha", "Ovo", 6, 50.0]]
estoque_materia = [["Leite", 0], ["Ovo", 0]]
derivados_info = [["Queijo", "Leite", 20, 45.0],["Caixa de Ovo", "Ovo", 12, 20.0]]  # [Nome, Materia, QtdNecessaria, PrecoVenda]

meus_animais = []  # [[Tipo, Saude]]
produtos_venda = []  # [[Nome, Qtd, Preco]]
funcionarios = []  # [[Nome, Salario]]

while True:
    print(f"\n--- FAZENDA DISTRITO-FELIZARDO ---")
    print("1 - Login | 0 - Sair")
    op = input("Escolha: ")

    if op == "1":
        user = input("Usuário: ")
        senha = input("Senha: ")
        logado = None
        for u in usuarios:
            if u[0] == user and u[1] == senha:
                logado = u

        if logado:
            while True:
                if logado[2] == "ADM":
                    print(f"\nSALDO PRODUTOR: R$ {logado[3]:.2f}")
                    print("1 - Comprar Animal | 2 - Registrar Produção (Gera Desgaste)")
                    print("3 - Curar Animais | 4 - Contratar Funcionario")
                    print("5 - Criar Derivados para Venda | 6 - Ver Estoque | 7 - Resumo de Quantidade")
                    print("8 - Relatorio de Saúde | 9 - Venda de Animais  | 0 - Sair")
                    op2 = input("Ação: ")

                    if op2 == "1":
                        print("\n--- MERCADO DE ANIMAIS ---")
                        for i, t in enumerate(tipos_animais):
                            print(f"{i} - {t[0]} (Preço Unitário: R${t[3]:.2f})")

                        idx = int(input("Escolha o indice do animal: "))
                        quant_desejada = int(input(f"Quantos(as) {tipos_animais[idx][0]} deseja comprar? "))

                        custo_total = tipos_animais[idx][3] * quant_desejada

                        if logado[3] >= custo_total:
                            logado[3] -= custo_total

                            for _ in range(quant_desejada):

                                meus_animais.append([tipos_animais[idx][0], 100])
                                print(f"Sucesso! Você comprou {quant_desejada} {tipos_animais[idx][0]}(s).")
                                print(f"Custo Total: R$ {custo_total:.2f} | Saldo Atual: R$ {logado[3]:.2f}")
                        else:
                            print("Saldo Insuficiente!")
                            print(f"Custo: R$ {custo_total:.2f} | Seu Saldo: R$ {logado[3]:.2f}")

                    elif op2 == "2":
                        if not meus_animais:
                            print("Você não tem animais para produzir!")
                            continue
                        total_produzido = 0
                        animais_que_produziram = 0
                        for animal in meus_animais:

                            if animal[1] > 10:

                                for t in tipos_animais:
                                    if t[0] == animal[0]:
                                        materia = t[1]
                                        qtd_gerada = t[2]

                                        for e in estoque_materia:
                                            if e[0].lower() == materia.lower():
                                                e[1] += qtd_gerada
                                                total_produzido += qtd_gerada

                                        animal[1] -= 5
                                        animais_que_produziram += 1
                            else:
                                print(f"Um {animal[0]} está muito fraco e não produziu!")
                        print(f"Produção concluída por {animais_que_produziram} animais.")
                        print(f"Total coletado no ciclo: {total_produzido} unidades.")

                    elif op2 == "3":
                        custo_cura = 30.0
                        if logado[3] >= custo_cura:
                            for a in meus_animais: a[1] = 100
                            logado[3] -= custo_cura
                            print("Todos os animais foram medicados!")
                        else:
                            print("Sem dinheiro para remédios!")

                    elif op2 == "5":
                        for i, d in enumerate(derivados_info):
                            print(f"{i} - {d[0]} (Usa {d[2]} de {d[1]})")
                        idx = int(input("O que fabricar? "))

                        target = derivados_info[idx]
                        for mat in estoque_materia:
                            if mat[0] == target[1] and mat[1] >= target[2]:
                                mat[1] -= target[2]
                                produtos_venda.append([target[0], 1, target[3]])
                                print(f"{target[0]} enviado para a loja!")

                    elif op2 == "6":
                        print(f"Estoque Matéria: {estoque_materia}")
                        print(f"Prateleira Loja: {produtos_venda}")

                    elif op2 == "7":
                        print("\n--- MEU REBANHO (TOTAL) ---")

                        contagem = {}
                        for animal in meus_animais:
                            tipo = animal[0]
                            contagem[tipo] = contagem.get(tipo, 0) + 1

                        if not contagem:
                            print("Fazenda vazia.")
                        for tipo, qtd in contagem.items():
                            print(f"🔹 {tipo}: {qtd} unidades")

                    elif op2 == "8":
                        print("\n--- ESTADO DE SAÚDE DOS ANIMAIS ---")
                        if not meus_animais:
                            print("Nenhum animal cadastrado.")

                        for i, animal in enumerate(meus_animais):
                            status = "SAUDÁVEL" if animal[1] > 50 else "DOENTE/FRACO"
                            print(f"ID: {i} | Espécie: {animal[0]} | Saúde: {animal[1]}% [{status}]")

                    elif op2 == "9":
                        if not meus_animais:
                            print("Você não tem animais para vender.")
                            continue

                        print("\n--- MERCADO DE VENDA (ABATE/REVENDA) ---")
                        for i, animal in enumerate(meus_animais):

                            print(f"[{i}] {animal[0]} - Saúde: {animal[1]}%")

                        escolha = int(input("\nDigite o índice do animal que deseja vender (ou -1 para cancelar): "))

                        if escolha != -1 and 0 <= escolha < len(meus_animais):
                            animal_vendido = meus_animais.pop(escolha)  # Remove da lista e guarda os dados


                            valor_base = 0
                            for t in tipos_animais:
                                if t[0] == animal_vendido[0]:
                                    valor_base = t[3]

                            if animal_vendido[1] > 50:
                                valor_final = valor_base * 0.5
                            else:
                                valor_final = valor_base * 0.2

                            logado[3] += valor_final
                            print(f" {animal_vendido[0]} vendido por R$ {valor_final:.2f}!")
                            print(f" Novo saldo: R$ {logado[3]:.2f}")
                        else:
                            print("Ação cancelada ou índice inválido.")

                    elif op2 == "0":
                        break

                elif logado[2] == "CLIENTE":
                    print(f"\n CARTEIRA CLIENTE: R$ {logado[3]:.2f}")
                    print("1 - Ver Vitrine | 2 - Comprar | 0 - Sair")
                    op3 = input("Ação: ")

                    if op3 == "1":
                        for i, p in enumerate(produtos_venda):
                            print(f"{i} - {p[0]} | Preço: R${p[2]}")

                    elif op3 == "2":
                        idx = int(input("Comprar qual (índice)? "))
                        if logado[3] >= produtos_venda[idx][2]:
                            preco = produtos_venda[idx][2]
                            logado[3] -= preco

                            usuarios[0][3] += preco
                            print(f"Você comprou {produtos_venda[idx][0]}!")
                            produtos_venda.pop(idx)
                        else:
                            print("Você não tem dinheiro!")

                    elif op3 == "0":
                        break
        else:
            print("Login Incorreto!")
    elif op == "0":
        break
