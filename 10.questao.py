import os
os.system('cls')

print("""
CONBUSTÍVEL   QUANTIDADE VENDIDA   DESCONTO POR LITROS 
Àlcool        Até 25 litros        10%
Àlcool        Acima de 25 litros   20%
Gasolina      Até 25 litros        15%
Gasolina      Acima de 25 litros   30%
""")

tipo = input("A ou G: ")
litros = float(input("Litros: "))

