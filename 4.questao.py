import os
os.system('cls')

print("""
  Fruta       Até 5 Kg      Acima de 5 Kg
 Morango   R$ 2,50 por Kg   R$ 2,20 por Kg
 Maçã      R$ 1,80 por Kg   R$ 1,50 por Kg
""")

kg_morango = float(input("Morango Kg: "))
kg_maca = float(input("Maçã Kg: "))

if kg_morango > 5:
    valor_mrg = kg_morango * 2.20
else:
    valor_mrg = kg_morango * 2.50

if kg_maca > 5:
    valor_mc = kg_maca * 1.50
else:
    valor_mc = kg_maca * 1.80

valor_total = valor_mrg + valor_mc
total_kg = kg_morango + kg_maca

if total_kg >= 10 or valor_total > 15:
    desconto = valor_total * 0.10
    valor_final = valor_total - desconto
else:
    valor_final = valor_total


print(f"Quantidade de morangos: {kg_morango}Kg")
print(f"Quantidade de maçãs: {kg_maca}Kg")
print(f"Total a pagar: R$ {valor_final:.2f}")