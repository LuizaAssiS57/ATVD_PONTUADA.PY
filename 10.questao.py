import os
os.system('cls')

print("""
CONBUSTÍVEL   QUANTIDADE VENDIDA   DESCONTO POR LITROS 
Àlcool        Até 25 litros        10%
Àlcool        Acima de 25 litros   20%
Gasolina      Até 25 litros        15%
Gasolina      Acima de 25 litros   30%
""")

litros = float(input("Litros: "))
tipo = input("A-álcool ou G-gasolina: ").upper()

match tipo:
    case "A":
        alcool = litros * 3.79

        if litros <= 25:
            desconto_litro = alcool * 0.10
        else:
            desconto_litro = alcool * 0.20
    case "G":
        gasolina = litros * 6.59

        if litros <= 25:
            desconto_litro = gasolina * 0.15
        else:
            desconto_litro = gasolina * 0.30
    case _:
        print("Tipo iválido! Tente novamente.")

valor_final = (alcool if tipo == "A" else gasolina) - desconto_litro

print(f"Tipo: {tipo}")            
print(f"Valor a pagar: {valor_final:.2f}")