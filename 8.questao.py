import os
os.system('cls')

print("""
COR       PREÇO
Verde     R$ 10,00
Azul      R$ 20,00
Amarelo   R$ 30,00
Vermelho  R$ 40,00
""")

cor = input("Código(cor) do CD: ").lower()

match cor:
    case "verde":
        preco = 10.0
    case "azul":
        preco = 20.0
    case "amarelo":
        preco = 30.0
    case "vermelho":
        preco = 40.0

print(f"Código do CD: {cor}")
print(f"Preço do CD: R$ {preco}")