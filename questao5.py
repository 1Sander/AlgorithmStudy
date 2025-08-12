#A Loja Mamão com Açúcar está vendendo seus produtos em até 5 (cinco)
#prestações sem juros. Faça um algoritmo em python que receba um valor de
#uma compra e mostre o valor das prestações


custo_fabrica = float(input("Digite o custo de fábrica do carro: "))
impostos = custo_fabrica * 0.45
custo_com_impostos = custo_fabrica + impostos
percentual_distribuidor = custo_com_impostos * 0.28
preco_final = custo_com_impostos + percentual_distribuidor
print("Preço final ao consumidor: R${:.2f}".format(preco_final))