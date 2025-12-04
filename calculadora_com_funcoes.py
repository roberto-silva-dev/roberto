def soma(num1, num2):
    resultado = num1 + num2
    return resultado


def menu():
    print("Calculadora (usa funções)")
    print("0 - Sair")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")



def pedir_numero(num):
    tentativa = 1
    numero = None
    while numero is None:
        try:
            mensagem = f"Número {num}: "
            if tentativa > 1:
                mensagem = f"Não é um número. Número {num}: "
            numero = float(input(mensagem))
        except:
            pass
        tentativa = tentativa + 1
    return numero


def pedir_operacao():
    tentativa = 1
    operacao = None
    while operacao is None:
        try:
            mensagem = "Qual operação? "
            if tentativa > 1:
                mensagem = "Não é um número. Escolha uma opção: "
            operacao = int(input(mensagem))
        except:
            pass
        tentativa = tentativa + 1
    return operacao
    

while True:
    menu()
    operacao = pedir_operacao()
    if operacao == 0:
        print("Saindo ...")
        break
    if operacao not in [1, 2, 3, 4]:
        print("Opção inválida!")
        continue

    numero1 = pedir_numero(1)
    numero2 = pedir_numero(2)
    
    if operacao == 1:
        print("A soma de", numero1, "e", numero2, "é", soma(numero1, numero2))
    elif operacao == 2:
        print("A subtração de", numero1, "e", numero2, "é", numero1-numero2)
    elif operacao == 3:
        print("A multiplicação de", numero1, "e", numero2, "é", numero1*numero2)
    elif operacao == 4:
        if numero2 == 0:
            print("Divisão por zero não permitida!")
            continue
        print("A divisão de", numero1, "por", numero2, "é", numero1/numero2)