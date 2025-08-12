#Crie um programa que leia os elementos de uma matriz 3x3 (3 linhas e 3 colunas).
#O programa deve calcular e exibir a soma dos elementos da diagonal principal da matriz

matriz = []
soma_diagonal = 0

for i in range(3):
    linha = []
    for j in range(3):
        valor = int(input("Digite o elemento [{},{}]: ".format(i, j)))
        linha.append(valor)
 
    if i == j:
        soma_diagonal += valor
        matriz.append(linha)

print("Soma da diagonal principal: {}".format(soma_diagonal))