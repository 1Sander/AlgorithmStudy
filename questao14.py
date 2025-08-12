#Crie um programa em Python que leia um número inteiro digitado pelo usuário e
#verifique se esse número é primo ou não primo.
#Um número é considerado primo quando possui exatamente dois divisores
#distintos: 1 e ele mesmo. O programa deve exibir uma mensagem indicando se
#o número é primo ou não

num = int(input("Digite um número inteiro: "))

divisores = 0

for i in range(1, num + 1):
    if num % i == 0:
        divisores += 1


if divisores == 2:
    print(num, "é um número primo.")
else:
    print(num, "não é um número primo.")