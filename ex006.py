numero = int(input("Digite um número inteiro: "))

if numero > 10:
    primo = True
    for i in range(2, numero):
        if numero % i == 0:
            primo = False
            break
    if primo:
        print(numero, "é primo")
    else:
        print(numero, "não é primo")
else:
    print("O número não é maior do que 10. Nenhum teste de primalidade será feito.")
    
    