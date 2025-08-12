#Crie um programa que leia dois vetores de 5 posições cada.
#O programa deve gerar um terceiro vetor, onde cada elemento seja o produto
#dos elementos correspondentes dos dois vetores anteriores.
#Exiba o vetor resultante.

vetor1 = []
vetor2 = []

for i in range(5):
    num1 = int(input("Digite o elemento {} do primeiro vetor " .format(i+1)))
    vetor1.append(num1)

for i in range(5):
    num2 = int(input("Digite o elemento {} do segundo vetor " .format(i+1)))
    vetor2.append(num2)

vetor3 = []

for i in range(5):
    produto = vetor1[i] * vetor2[i]
    vetor3.append(produto)

print(vetor3)