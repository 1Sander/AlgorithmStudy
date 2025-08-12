def eh_quadrado_magico(matriz):
    n = len(matriz)
    
    for linha in matriz:
        if len(linha) != n:
            return False

    soma_referencia = sum(matriz[0])

    for linha in matriz:
        if sum(linha) != soma_referencia:
            return False

    for col in range(n):
        soma_coluna = sum(matriz[row][col] for row in range(n))
        if soma_coluna != soma_referencia:
            return False

    soma_diagonal_principal = sum(matriz[i][i] for i in range(n))
    if soma_diagonal_principal != soma_referencia:
        return False

    soma_diagonal_secundaria = sum(matriz[i][n - 1 - i] for i in range(n))
    if soma_diagonal_secundaria != soma_referencia:
        return False

    return True

matriz_exemplo = [
    [2, 7, 6],
    [9, 5, 1],
    [4, 3, 8]
]

if eh_quadrado_magico(matriz_exemplo):
    print("A matriz é um quadrado mágico!")
else:
    print("A matriz NÃO é um quadrado mágico.")