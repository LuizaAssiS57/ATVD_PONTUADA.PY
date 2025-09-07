import os
os.system('cls')

salario = float(input("Informe a renda mensal do solicitante: "))
emprestimo = float(input("Informe o valor do empréstimo desejado: "))
prestacoes = int(input("Informe o número de prestações que deseja pagar: "))

valor_prestacoes = emprestimo / prestacoes

mxm_emprestimo = salario * 10
mxm_prestacoes = salario * 0.30

if emprestimo > mxm_emprestimo:
    print("Empréstimo negado! Valor acima do limite.")
elif valor_prestacoes > mxm_prestacoes:
    print("Empréstimo negado! Valor acima de 30% da renda mensal")
else:
    print("Empréstimo aprovado!")