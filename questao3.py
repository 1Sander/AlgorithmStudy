#Escrever um algoritmo em python que leia o valor total de vendas efetuadas por
#um vendedor no mês. Sabendo que este vendedor ganha 8% de comissão sobre
#as vendas por ele efetuadas, informe o valor total de comissões a receber no
#final do mês.


vendas = float(input("Digite o valor total de vendas do mês: R$ "))

comissao = vendas * 0.08

print(f"O valor da comissão a receber é: R$ {comissao:.2f}")