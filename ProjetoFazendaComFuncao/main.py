import random

# ------------------ DADOS ------------------

# [user, senha, tipo, saldo]
usuarios = [
    ["admin", "123", "ADM", 1000.0],
    ["cliente", "123", "CLIENTE", 500.0]
]

# [animal, produto, qtd_producao, preco]
tipos_animais = [
    ["Bovino", "Leite", 50, 500.0],
    ["Galinha", "Ovo", 6, 50.0]
]

estoque_materia = [["Leite", 0], ["Ovo", 0]]

# [nome, materia, qtd_necessaria, preco]
derivados_info = [
    ["Queijo", "Leite", 20, 45.0],
    ["Caixa de Ovo", "Ovo", 12, 20.0]
]

meus_animais = []  # [tipo, saude]
produtos_venda = []  # [nome, qtd, preco]
funcionarios = []  # [nome, salario, funcao]

dia = 1


# ------------------ FUNÇÕES BASE ------------------

def login():
    user = input("Usuário: ")
    senha = input("Senha: ")

    for u in usuarios:
        if u[0] == user and u[1] == senha:
            return u
    return None


def escolher_indice(lista):
    try:
        idx = int(input("Escolha: "))
        if 0 <= idx < len(lista):
            return idx
    except:
        pass
    print("Opção inválida!")
    return None


def buscar_tipo(nome):
    for t in tipos_animais:
        if t[0] == nome:
            return t
    return None


# ------------------ FUNCIONÁRIOS ------------------

def contratar_funcionario():
    nome = input("Nome: ")
    print("1-Cuidador | 2-Produtor")
    tipo = input("Escolha: ")

    if tipo == "1":
        funcionarios.append([nome, 20, "CUIDADOR"])
    elif tipo == "2":
        funcionarios.append([nome, 25, "PRODUTOR"])
    else:
        print("Inválido")


def listar_funcionarios():
    print("\n--- FUNCIONÁRIOS ---")
    for i, f in enumerate(funcionarios):
        print(f"{i} - {f[0]} | {f[2]} | Salário: {f[1]}")


def demitir_funcionario():
    idx = escolher_indice(funcionarios)
    if idx is not None:
        print(f"{funcionarios[idx][0]} demitido")
        funcionarios.pop(idx)


# ------------------ PRODUÇÃO ------------------

def comprar_animal(logado):
    print("\n--- MERCADO ---")
    for i, t in enumerate(tipos_animais):
        print(f"{i} - {t[0]} R${t[3]}")

    idx = escolher_indice(tipos_animais)
    if idx is None:
        return

    qtd = int(input("Quantidade: "))
    custo = tipos_animais[idx][3] * qtd

    if logado[3] >= custo:
        logado[3] -= custo
        for _ in range(qtd):
            meus_animais.append([tipos_animais[idx][0], 100])
        print("Compra realizada!")
    else:
        print("Saldo insuficiente!")


def produzir():
    bonus = sum(5 for f in funcionarios if f[2] == "PRODUTOR")
    total = 0

    for animal in meus_animais:
        if animal[1] <= 10:
            print(f"{animal[0]} fraco!")
            continue

        tipo = buscar_tipo(animal[0])

        for e in estoque_materia:
            if e[0] == tipo[1]:
                e[1] += tipo[2] + bonus
                total += tipo[2] + bonus

        animal[1] -= 5

    print(f"Produção total: {total}")


def fabricar():
    print("\n--- FÁBRICA ---")
    for i, d in enumerate(derivados_info):
        print(f"{i} - {d[0]} (usa {d[2]} de {d[1]})")

    idx = escolher_indice(derivados_info)
    if idx is None:
        return

    prod = derivados_info[idx]

    for e in estoque_materia:
        if e[0] == prod[1] and e[1] >= prod[2]:
            e[1] -= prod[2]
            produtos_venda.append([prod[0], 1, prod[3]])
            print("Produto criado!")
            return

    print("Matéria insuficiente!")


def ver_estoque():
    print("\nMatéria:", estoque_materia)
    print("Loja:", produtos_venda)


# ------------------ ANIMAIS ------------------

def resumo_animais():
    cont = {}
    for a in meus_animais:
        cont[a[0]] = cont.get(a[0], 0) + 1

    print("\n--- REBANHO ---")
    for k, v in cont.items():
        print(f"{k}: {v}")







def relatorio_saude():
    print("\n--- SAÚDE ---")
    for i, a in enumerate(meus_animais):
        status = "OK" if a[1] > 50 else "FRACO"
        print(f"{i} - {a[0]} | {a[1]}% | {status}")


def vender_animal(logado):
    for i, a in enumerate(meus_animais):
        print(f"{i} - {a[0]} ({a[1]}%)")

    idx = escolher_indice(meus_animais)
    if idx is None:
        return

    animal = meus_animais.pop(idx)
    tipo = buscar_tipo(animal[0])
    preco = tipo[3]

    valor = preco * 0.5 if animal[1] > 50 else preco * 0.2
    logado[3] += valor

    print(f"Vendido por R${valor}")


# ------------------ CLIENTE ------------------

def vitrine():
    print("\n--- PRODUTOS ---")
    for i, p in enumerate(produtos_venda):
        print(f"{i} - {p[0]} R${p[2]}")

    print("\n--- ANIMAIS ---")
    for i, t in enumerate(tipos_animais):
        print(f"{i} - {t[0]} R${t[3]*1.2}")


def comprar_produto(cliente):
    idx = escolher_indice(produtos_venda)
    if idx is None:
        return

    produto = produtos_venda[idx]

    if cliente[3] >= produto[2]:
        cliente[3] -= produto[2]
        usuarios[0][3] += produto[2]
        print(f"Comprou {produto[0]}")
        produtos_venda.pop(idx)
    else:
        print("Sem dinheiro")


def comprar_animal_cliente(cliente):
    for i, t in enumerate(tipos_animais):
        print(f"{i} - {t[0]} R${t[3]*1.2}")

    idx = escolher_indice(tipos_animais)
    if idx is None:
        return

    preco = tipos_animais[idx][3] * 1.2

    if cliente[3] >= preco:
        cliente[3] -= preco
        usuarios[0][3] += preco
        print(f"Comprou {tipos_animais[idx][0]}")
    else:
        print("Sem dinheiro")


# ------------------ TEMPO ------------------

def passar_dia(logado):
    global dia
    dia += 1
    print(f"\nDia {dia}")

    # pagar funcionários
    total = sum(f[1] for f in funcionarios)

    if logado[3] >= total:
        logado[3] -= total
        print(f"Salários pagos: {total}")
    else:
        funcionarios.clear()
        print("Funcionários foram embora!")

    # bônus cuidador
    bonus = sum(1 for f in funcionarios if f[2] == "CUIDADOR")

    # desgaste
    for a in meus_animais:
        a[1] -= max(0, random.randint(1, 5) - bonus)

    # morte
    mortos = [a for a in meus_animais if a[1] <= 0]
    for m in mortos:
        print(f"{m[0]} morreu")
        meus_animais.remove(m)

    # reprodução
    if meus_animais and random.random() < 0.3:
        novo = random.choice(meus_animais)
        meus_animais.append([novo[0], 100])
        print(f"Novo {novo[0]} nasceu!")


# ------------------ LOOP ------------------
