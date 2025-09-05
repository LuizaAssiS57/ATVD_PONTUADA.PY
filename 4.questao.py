import os
os.system('cls')

print("""
  Fruta       Até 5 Kg      Acima de 5 Kg
 Morango   R$ 2,50 por Kg   R$ 2,20 por Kg
 Maçã      R$ 1,80 por Kg   R$ 1,50 por Kg
""")

kg_morango = float(input("Morango Kg: "))
kg_maca = float(input("Maçã Kg: "))

total_kg = kg_morango + kg_maca

if kg_morango > 5:
    valor_mrg = kg_morango * 2.20
elif kg_maca > 5:
    valor_maca = kg_maca * 1.50
else:
    valor_mrg = kg_morango * 2.50
    valor_maca = kg_maca * 1.80
    #valor_total = valor_mrg + valor_maca

#if total_kg > 10:
    #valor_final = (valor_mrg + valor_maca) * 0.10

#valor_final = (valor_mrg + valor_maca) * 0.10


print(f"Quantidade de morangos: {kg_morango}Kg")
print(f"Quantidade de maçãs: {kg_maca}Kg")
#print(f"Total a pagar: R$ {valor_final}")

#😢😢😢😢😢 Não consegui terminar.