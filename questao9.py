#A escola “APRENDER” faz o pagamento de seus professores por hora/aula.
#Faça um algoritmo em python que calcule e exiba o salário de um professor.
#Sabe-se que o valor da hora/aula segue a tabela abaixo:

#Professor Nível 1 R$22,00 por hora/aula
#Professor Nível 2 R$27,00 por hora/aula
#Professor Nível 3 R$35,00 por hora/aula

nivel = int(input("Digite o nivel do professor: "))
horas = int(input("Digite o numero de horas trabalhadas: "))

if nivel == 1:
    valor_horas = 22
elif nivel == 2:
    valor_horas = 27
elif nivel == 3:
    valor_horas = 35
else:
    valor_horas = 0

salario = horas * valor_horas

print('O salario do professor é: {} R$ ' .format(salario))