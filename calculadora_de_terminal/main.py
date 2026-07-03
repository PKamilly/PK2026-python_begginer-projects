def menu():
    print("="*30)
    print("CALCULADORA DE TERMINAL")
    print("-"*30)
    print("1. Soma")
    print("2. Subtração")
    print("3. Multiplicação")
    print("4. Divisão")
    print("5. Sair")
    print("="*30)

def calculoSoma(a, b):
    return a + b
def calculoSub(a, b):
    return a - b
def calculoMulti(a, b):
    return a * b
def calculoDiv(a, b):
    return a / b


programaRodando = True

while (programaRodando):
    menu()
    selecaoMenu = int(input("Selecione uma opção do menu: "))
    print(selecaoMenu)

    if(selecaoMenu == 1):
        print("!!! SOMA SELECIONADA !!!")
        valor1 = float(input("Digite o primeiro valor: "))
        valor2 = float(input("Digite o segundo valor: "))
        print(calculoSoma(valor1,valor2))
    elif(selecaoMenu == 2):
        print("!!! SUBTRAÇÃO SELECIONADA !!!")
        valor1 = float(input("Digite o primeiro valor: "))
        valor2 = float(input("Digite o segundo valor: "))
        print(calculoSub(valor1,valor2))
    elif(selecaoMenu == 3):
        print("!!! MULTIPLICAÇÃO SELECIONADA !!!")
        valor1 = float(input("Digite o primeiro valor: "))
        valor2 = float(input("Digite o segundo valor: "))
        print(calculoMulti(valor1,valor2))
    elif(selecaoMenu == 4):
        print("!!! DIVISÃO SELECIONADA !!!")
        valor1 = float(input("Digite o primeiro valor: "))
        valor2 = float(input("Digite o segundo valor: "))
        print(calculoDiv(valor1,valor2))
    elif(selecaoMenu == 5):
        print("!!! FECHANDO PROGRAMA !!!")
        programaRodando = False
    else:
        print("!!! OPÇÃO INVÁLIDA !!!")
        print("Escolha uma das opções do menu (1-5)")
    