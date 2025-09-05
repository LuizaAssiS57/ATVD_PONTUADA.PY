import os
os.system('cls')

valor_a = float(input("Informe o valor de A: "))
valor_b = float(input("Informe o valor de B: "))
valor_c = float(input("Informe o valor de C: "))

soma = valor_a + valor_b

if soma < valor_c:
    print("A + B é menor C.")
else:
    print("A + B é maior que C.")