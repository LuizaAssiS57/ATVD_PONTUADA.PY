import os
os.system('cls')

nota_1 = float(input("Informe a primeira nota do aluno: "))
nota_2 = float(input("Informe a segunda nota do aluno: "))

media = (nota_1 + nota_2) / 2

if media >= 6:
    print("Parabéns! O aluno esta APROVADO! :)")
elif media >= 4.1:
    print("O aluno está na recuperação! :|")
else:
    print("O aluno está reprovado! :(")