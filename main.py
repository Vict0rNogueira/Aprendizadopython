import Calculadora
def Erro(mensagem):
 while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Insira corretamente ")


def menu():
    print("\n=== CALCULADORA ===")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")
    print("0 - Sair")

while True:
    menu()
    opcao = input("Escolha a opção: ")

    if opcao == "0":
        print("Encerrando...")
        break

    if opcao not in ["1", "2", "3", "4"]:
        print("Opção inválida!")
        continue

    try:
        a = float(input("Digite o primeiro número: "))
        b = float(input("Digite o segundo número: "))
    except ValueError:
        print("Entrada inválida. Use apenas números.")
        continue

    if opcao == "1":
        resultado = Calculadora.soma(a, b)
    elif opcao == "2":
        resultado = Calculadora.subtracao(a, b)
    elif opcao == "3":
        resultado = Calculadora.multiplicacao(a,b)
    else:
        opcao == "4"
        resultado = Calculadora.divisao(a,b)
print(F"O resultado é {resultado}")
