#Desenvolva um algoritmo em python que calcule a soma dos números divisíveis
#por sete existentes no intervalo fechado de 60 a 120. Exiba cada um dos
#números que você descubra ser divisível e ao final exiba a quantidade de
#números encontrados na condição proposta.

soma = 0;
quantidade = 0;

for i in range(59, 121):
    if i % 7 == 0:
        print(i, "é divisível por 7")
        soma = soma + i
        quantidade = quantidade + 1

print(f"Quantidade de números divisiveis por 7: {quantidade}")
print(f"Soma dos números divisiveis por 7: {soma}")