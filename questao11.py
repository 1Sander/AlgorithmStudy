#)Elabore um algoritmo em python que leia um conjunto de 5 números quaisquer,
#um a um, através do teclado, exibindo cada um deles na ordem de leitura

for i in range(5):
 num = int(input("Digite o número: "))
 print("Número digitado: {}".format(num))
