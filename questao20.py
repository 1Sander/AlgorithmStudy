#Crie um programa em Python utilizando funções que leia um número inteiro
#usuário deseja verificar: se o número é primo, se é par, se é ímpar ou calcular o
#seu fatorial. Cada operação deve ser realizada através de uma função
#específica. Após a escolha do usuário, o programa deve exibir o resultado na
#tela. Garanta que o programa só aceite números positivos e organize o código
#de forma clara e modularizada.

# Função para verificar se o número é primo
# Função para verificar se o número é primo
def eh_primo(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# Função para verificar se o número é par
def eh_par(n):
    return n % 2 == 0

# Função para verificar se o número é ímpar
def eh_impar(n):
    return n % 2 != 0

# Função para calcular o fatorial
def fatorial(n):
    resultado = 1
    for i in range(2, n + 1):
        resultado *= i
    return resultado

# Função principal
def main():
    while True:
        try:
            numero = int(input("Digite um número inteiro positivo: "))
            if numero <= 0:
                print("Por favor, digite um número **positivo** maior que zero.")
                continue
            break
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")

    print("\nEscolha uma operação:")
    print("1 - Verificar se é primo")
    print("2 - Verificar se é par")
    print("3 - Verificar se é ímpar")
    print("4 - Calcular o fatorial")

    opcao = input("Digite o número da opção desejada: ")

    print("\nResultado:")
    if opcao == "1":
        if eh_primo(numero):
            print(f"{numero} é um número primo.")
        else:
            print(f"{numero} não é um número primo.")
    elif opcao == "2":
        if eh_par(numero):
            print(f"{numero} é um número par.")
        else:
            print(f"{numero} não é um número par.")
    elif opcao == "3":
        if eh_impar(numero):
            print(f"{numero} é um número ímpar.")
        else:
            print(f"{numero} não é um número ímpar.")
    elif opcao == "4":
        print(f"O fatorial de {numero} é {fatorial(numero)}.")
    else:
        print("Opção inválida.")

# Executa o programa
main()