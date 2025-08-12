#Escreva o algoritmo em python que leia 3 números e verifique se todos são
#maiores do que zero. Caso o sejam, exiba a média aritmética destes números.
#Do contrário, caso algum deles não seja, exiba uma mensagem de erro e encerre 

num1 = float(input("Digite um número: "))
num2 = float(input("Digite outro número: "))
num3 = float(input("Digite outro número: "))

if num1 > 0 and num2 > 0 and num3 > 0:
    media = (num1 + num2 + num3) / 3
    print(f"A média aritmética dos números digitados é {media}")
else:
    print("Um ou mais números digitados foram menores do que zero")
