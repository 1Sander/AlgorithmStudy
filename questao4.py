#O custo ao consumidor de um carro novo é a soma do custo de fábrica com a
#percentagem do distribuidor e dos impostos (aplicados, primeiro os impostos
#sobre o custo de fábrica, e depois a porcentagem do distribuidor sobre o
#resultado). Supondo que a porcentagem do distribuidor seja de 28% e dos
#impostos 45%, escreva um algoritmo em python que leia o custo de fábrica de
#um carro e informe o preço final ao consumidor do mesmo.


custo_fabrica = float(input("Digite o custo de fábrica do carro: "))
impostos = custo_fabrica * 0.45
custo_com_impostos = custo_fabrica + impostos
percentual_distribuidor = custo_com_impostos * 0.28
preco_final = custo_com_impostos + percentual_distribuidor
print("Preço final ao consumidor: R${:.2f}".format(preco_final))