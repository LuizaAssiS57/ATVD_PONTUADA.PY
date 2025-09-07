import os
os.system('cls')

produto = input("Descrição do produto(nome): ").upper()
quantidade = float(input("Quantidade adquirida: "))
preco = float(input("Preço do produto: "))

total = quantidade * preco

if quantidade <= 5:
    desconto = total * 0.02
elif quantidade > 5 and quantidade <= 10:
    desconto = total * 0.03
else:
    desconto = total * 0.05

total_pagar = total - desconto

print(f"Nome do produto: {produto}")
print(f"Quantidade: {quantidade}")
print(f"Valor a pagar: R$ {total_pagar}")