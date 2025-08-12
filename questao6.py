#Escreva o algoritmo em python que leia um número inteiro, certifique-se de ele
#é maior do que zero e, se for, informe se este número é múltiplo de 3 ou não. No
#caso do número não ser maior do que zero informe este fato sem fazer o teste
#de ser múltiplo

num = int(input("Digite um número inteiro: "))

if num > 0:
    if num % 3 == 0:
        print(f"{num} é múltiplo de 3")
    else:
        print(f"{num} não é múltiplo de 3")
else:
    print(f"{num} não é maior do que zero")