#Faça um programa que leia os elementos de uma matriz 3x3.
#Em seguida, determine e exiba o maior e o menor valor da matriz, indicando também suas posições (linha e coluna).


matriz = []

print("Digite os elementos da matriz 3x3:")

for i in range(3):
    linha = []
    for j in range(3):
        valor = int(input(f"Elemento [{i}][{j}]: "))
        linha.append(valor)
    matriz.append(linha)


maior = matriz[0][0]
menor = matriz[0][0]
pos_maior = (0, 0)
pos_menor = (0, 0)


for i in range(3):
    for j in range(3):
        if matriz[i][j] > maior:
            maior = matriz[i][j]
            pos_maior = (i, j)
        if matriz[i][j] < menor:
            menor = matriz[i][j]
            pos_menor = (i, j)


print("\nMatriz digitada:")
for linha in matriz:
    print(linha)

print(f"\nMaior valor: {maior} (posição: linha {pos_maior[0]}, coluna {pos_maior[1]})")
print(f"Menor valor: {menor} (posição: linha {pos_menor[0]}, coluna {pos_menor[1]})")