import os
os.system('cls')

valorA = int(input("Informe o valor de A: "))
valorB = int(input("Informe o valor de B: "))

if valorA == valorB:
    valorC = valorA + valorB
else:
    valorC = valorA * valorB

print(f"{valorC}")