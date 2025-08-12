#Escreva o algoritmo em python que simule um caixa eletrônico. O caixa está
#abastecido com cédulas de 50, 20 e 10 reais. O valor do saque deve ser lido e
#impresso a quantidade de cada cédula a ser liberada. Considere que a
#quantidade de cédulas deve ser a menor possível. Ex.: R$ 230,00 => 4 de 50, 1
#de 20, 1 de 10

saque = int(input("Digite o valor do saque: "))

cedulas_50 = saque // 50
saque = saque % 50

cedulas_20 = saque // 20
saque = saque % 20

cedulas_10 = saque // 10
saque = saque % 10

print(f"Quantidade de cédulas de 50: {cedulas_50}")
print(f"Quantidade de cédulas de 20: {cedulas_20}")
print(f"Quantidade de cédulas de 10: {cedulas_10}")