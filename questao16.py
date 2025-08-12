#Faça um programa que leia 10 números inteiros e exiba somente os números
#ímpares digitados, com suas respectivas posições no vetor

numeros = []

for i in range(10):
    n = int(input("Digite o número {}: ".format(i+1)))
    numeros.append(n)


for i in range(10):
    if numeros[i] % 2 != 0:
        print("Número ímpar {} na posição {}".format(numeros[i], i))