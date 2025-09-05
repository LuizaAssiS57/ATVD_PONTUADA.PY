import os
os.system('cls')

operacao = input("Escolha uma operação: (+,-,*ou/) ")
num1 = int(input("\nEscolha um número inteiro: "))
num2 = int(input("Escolha outro número inteiro: "))


match operacao:
    case "+":
        resultado = num1 + num2
    case "-":
        resultado = num1 - num2
    case "*":
        resultado = num1 * num2
    case "/":
        resultado = num1 / num2
    case _:
        print("Operador inválido.")

print(f"O resultado foi: {resultado}")