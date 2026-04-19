import json
from datetime import datetime

ARQUIVO = "data.json"

def carregar_dados():
    try:
        with open(ARQUIVO, "r") as f:
            return json.load(f)
    except:
        return []

def salvar_dados(dados):
    with open(ARQUIVO, "w") as f:
        json.dump(dados, f, indent=4)

def registrar_humor():
    humor = input("Como você está se sentindo hoje? ")
    
    try:
        nota = int(input("Dê uma nota de 0 a 10: "))
        if nota < 0 or nota > 10:
            print("A nota deve ser entre 0 e 10.")
            return
    except:
        print("Digite um número válido.")
        return

    registro = {
        "data": datetime.now().strftime("%Y-%m-%d"),
        "humor": humor,
        "nota": nota
    }

    dados = carregar_dados()
    dados.append(registro)
    salvar_dados(dados)

    print("✅ Registro salvo!")

def mostrar_media():
    dados = carregar_dados()

    if not dados:
        print("Nenhum dado ainda.")
        return

    media = sum(d["nota"] for d in dados) / len(dados)
    print(f"📊 Média de humor: {media:.2f}")

def melhor_e_pior_dia():
    dados = carregar_dados()
    
    if not dados:
        print("Nenhum dado ainda.")
        return

    melhor = max(dados, key=lambda d: d["nota"])
    pior = min(dados, key=lambda d: d["nota"])

    print("\n🌟 Melhor dia:")
    print(f"{melhor['data']} | Nota: {melhor['nota']} | {melhor['humor']}")

    print("\n💔 Pior dia:")
    print(f"{pior['data']} | Nota: {pior['nota']} | {pior['humor']}")

def menu():
    while True:
        print("\n=== Mood Logger ===")
        print("1 - Registrar humor")
        print("2 - Ver média")
        print("3 - Melhor e pior dia")
        print("4 - Sair")

        escolha = input("Escolha: ")

        if escolha == "1":
            registrar_humor()
        elif escolha == "2":
            mostrar_media()
        elif escolha == "3":
            melhor_e_pior_dia()
        elif escolha == "4":
            print("Encerrando...")
            break
        else:
            print("Opção inválida.")

menu()