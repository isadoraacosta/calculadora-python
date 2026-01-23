from calculadora import *

ok = 1

while (ok == 1):

    menu()

    opcao = input("Digite a operação que deseja realizar: ")

    if opcao in ["1", "2", "3", "4"]:
        try:
            n1 = float(input("Digite o primeiro número: "))
            n2 = float(input("Digite o segundo número: "))
        except ValueError:
            print("Digite apenas valores numéricos.\n")
            continue


        if opcao == "1":
            result = soma(n1, n2)
            print("O resultado é:", result)
        elif opcao == "2":
            result = subtracao(n1, n2)
            print("O resultado é:", result)
        elif opcao == "3":
            result = multiplicao(n1, n2)
            print("O resultado é:", result)
        elif opcao == "4":
            if(n1 or n1 == 0):
                print('Divisão por zero não pode ser realizada. Tente novamente. ')
                break
            else:
                result = divisao(n1, n2)
                print("O resultado é:", result)
    else:
        print("Saindo da calculadora... :)")
        break

    int(input("Digite 1 se deseja realizar uma nova operação ou 0 para encerrar.\n"))



