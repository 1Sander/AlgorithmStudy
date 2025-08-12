#Leia 3 notas de prova e calcule a média aritmética dessas notas. A partir dessa
#média, informe se o aluno foi aprovado (média >= 7,0), se foi reprovado (média
#< 3,0) ou se deverá fazer prova final (média < 7,0 e média >= 3,0), exibindo ao
#mesmo tempo o resultado obtido

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

media = (nota1 + nota2 + nota3) / 3

if (nota1 < 0 or nota1 > 10) or (nota2 < 0 or nota2 > 10) or (nota3 < 0 or nota3 > 10):
    print("Alguma das notas digitadas é inválida")
else:
    if media >= 7:
        print("Aprovado")
    elif media < 3:
        print("Reprovado")
    else:
        print("Prova final")


    print("Media: {}".format(media))