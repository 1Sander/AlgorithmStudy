#Crie um programa que leia 5 números inteiros e armazene-os em um vetor.
#Em seguida, exiba a soma de todos os valores digitados

numeros = []

for i in range (0, 5):
    num = int(input("Digite um número: "))
    numeros.append(num)

soma = sum(numeros)
print("A soma dos números digitados é: ", soma)