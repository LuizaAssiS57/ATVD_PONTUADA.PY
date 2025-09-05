import os
os.system('cls')

produto = input("Descrição do produto(nome): ")
quantidade = float(input("Quantidade adquirida: "))
preco = float(input("Preço do produto: "))

if quantidade <= 5:
    desconto = preco * 0.02
elif quantidade > 5 and quantidade <= 10:
    desconto = preco * 0.03
else:
    desconto = preco * 0.05

total = quantidade * preco

total_pagar = total - desconto

print(f"Valor a pagar: R$ {total_pagar}")