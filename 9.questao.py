import os
os.system('cls')

salario = float(input("Informe a renda mensal do solicitante: "))
emprestimo = float(input("Informe o valor do empréstimo desejado: "))
prestacoes = int(input("Informe o número de prestações que deseja pagar: "))

total_emprestimo = salario * 10
valor_prestacoes = salario * 0.30

if prestacoes < valor_prestacoes or emprestimo < total_emprestimo:
    print("Empréstimo negado!")
else:
    print("Empréstimo aprovado!")

#Algo está dando errado.