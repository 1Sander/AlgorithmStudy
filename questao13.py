#Foi feita uma pesquisa entre os habitantes de uma região. Foram coletados os
#dados de idade, sexo (M/F) e salário. Faça um algoritmo em python que
#informem: 

# a) a média de salário do grupo; 
# b) quantidade de homens com idade até 40 anos; 
# c) quantidade de mulheres com salário até R$1000,00. 

# Encerre a entrada de dados quando for digitada uma idade zero. Obs: coloque um .upper()
#no final do input para garantir que aceite letras maiúsculas e minúsculas 

media_salario = 0;
quantidade_homens = 0;
quantidade_mulheres = 0;

while True:
    idade = int(input("Digite a idade: "))
    sexo = input("Digite o sexo (M/F): ").upper()
    salario = float(input("Digite o salario: R$ "))

    media_salario = media_salario + salario
    if sexo == "M":
        if idade <= 40:
            quantidade_homens = quantidade_homens + 1
    elif sexo == "F":
        if salario <= 1000:
            quantidade_mulheres = quantidade_mulheres + 1

    if idade == 0:
        break

media_salario = media_salario / idade
print(f"Media de salario do grupo: R$ {media_salario:.2f}")
print(f"Quantidade de homens com idade até 40 anos: {quantidade_homens}")
print(f"Quantidade de mulheres com salario até R$ 1000,00: {quantidade_mulheres}")
