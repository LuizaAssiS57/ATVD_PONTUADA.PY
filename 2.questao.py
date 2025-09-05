import os
os.system('cls')

nome = input("Nome: ")
sexo = input("Sexo: ").upper()
etd_civil = input("Estado civil: ").upper()


if sexo == "F" and etd_civil == "CASADA":
    tempo = input("Tempo de casamento em anos: ")

    print(f"\nNome: {nome}")
    print(f"Sexo: {sexo}")
    print(f"Estado Civil: {etd_civil}")
    print(f"Tempo de casada: {tempo}")
else:
    print(f"\nNome: {nome}")
    print(f"Sexo: {sexo}")
    print(f"Estado Civil: {etd_civil}")