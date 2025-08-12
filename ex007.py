def area(h, w):
    a = h * w / 2
    print("a área do triangulo é de {h} e {w}, sendo {a} m²".format(h=h, w=w, a=a))
   
    
print('area do Triangulo')
print('-' * 20)
l = float(input('Largura (m): '))
c = float(input('Comprimento (m): '))
area(l, c)