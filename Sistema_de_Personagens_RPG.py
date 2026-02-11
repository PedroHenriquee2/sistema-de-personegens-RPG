import json
import os

ARQUIVO = "personagens.json"


def carregar_personagens():
    if not os.path.exists(ARQUIVO):
        return []
    with open(ARQUIVO, "r") as f:
        return json.load(f)


def salvar_personagens(personagens):
    with open(ARQUIVO, "w") as f:
        json.dump(personagens, f, indent=4)


def cadastrar_personagem():
    personagens = carregar_personagens()

    print("\n--- CADASTRAR PERSONAGEM ---")
    nome = input("Nome do personagem: ")

    print("""
Escolha a classe:
1) Guerreiro
2) Mago
3) Arqueiro
4) Assassino
""")
    classe_op = input("Classe: ")

    classes = {
        "1": "Guerreiro",
        "2": "Mago",
        "3": "Arqueiro",
        "4": "Assassino"
    }

    if classe_op not in classes:
        print("❌ Classe inválida.")
        return

    ataque = int(input("Atributo de ataque (0-100): "))
    defesa = int(input("Atributo de defesa (0-100): "))
    nivel = int(input("Nível inicial: "))

    personagem = {
        "nome": nome,
        "classe": classes[classe_op],
        "ataque": ataque,
        "defesa": defesa,
        "nível": nivel
    }

    personagens.append(personagem)
    salvar_personagens(personagens)
    print("✔ Personagem criado com sucesso!")


def listar_personagens():
    personagens = carregar_personagens()

    print("\n--- LISTA DE PERSONAGENS ---")
    if not personagens:
        print("Nenhum personagem encontrado.")
        return

    for i, p in enumerate(personagens, 1):
        print(f"{i}) {p['nome']} ({p['classe']}) - ATK: {p['ataque']} | DEF: {p['defesa']} | LVL: {p['nível']}")


def up_nivel():
    personagens = carregar_personagens()
    listar_personagens()

    if not personagens:
        return

    indice = int(input("\nEscolha o número do personagem para upar: ")) - 1

    if indice < 0 or indice >= len(personagens):
        print("❌ Personagem inválido.")
        return

    ganho = int(input("Quantos níveis deseja adicionar? "))
    personagens[indice]["nível"] += ganho

    salvar_personagens(personagens)
    print(f"✔ {personagens[indice]['nome']} subiu {ganho} nível(is)!")


def remover_personagem():
    personagens = carregar_personagens()
    listar_personagens()

    if not personagens:
        return

    indice = int(input("\nEscolha o número do personagem para remover: ")) - 1

    if indice < 0 or indice >= len(personagens):
        print("❌ Personagem inválido.")
        return

    removido = personagens.pop(indice)
    salvar_personagens(personagens)

    print(f"✔ Personagem '{removido['nome']}' removido.")


def relatorio_forca():
    personagens = carregar_personagens()

    print("\n--- RELATÓRIO DE FORÇA DO MUNDO RPG ---")
    if not personagens:
        print("Nenhum personagem para analisar.")
        return

    mais_forte = max(personagens, key=lambda p: p["ataque"])
    mais_tanque = max(personagens, key=lambda p: p["defesa"])
    maior_nivel = max(personagens, key=lambda p: p["nível"])

    media_ataque = sum(p["ataque"] for p in personagens) / len(personagens)
    media_defesa = sum(p["defesa"] for p in personagens) / len(personagens)

    print(f"Personagem com maior ataque: {mais_forte['nome']} ({mais_forte['ataque']})")
    print(f"Maior defesa: {mais_tanque['nome']} ({mais_tanque['defesa']})")
    print(f"Maior nível: {maior_nivel['nome']} (LVL {maior_nivel['nível']})")
    print(f"Média de ataque do mundo: {media_ataque:.2f}")
    print(f"Média de defesa do mundo: {media_defesa:.2f}")


def menu():
    while True:
        print("""
===== SISTEMA RPG =====
1) Cadastrar personagem
2) Listar personagens
3) Upar nível
4) Remover personagem
5) Relatório de força
6) Sair
""")

        opcao = input("Escolha: ")

        if opcao == "1":
            cadastrar_personagem()
        elif opcao == "2":
            listar_personagens()
        elif opcao == "3":
            up_nivel()
        elif opcao == "4":
            remover_personagem()
        elif opcao == "5":
            relatorio_forca()
        elif opcao == "6":
            print("Encerrando o mundo RPG...")
            break
        else:
            print("Opção inválida.")


menu()
