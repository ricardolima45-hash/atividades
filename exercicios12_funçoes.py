def retorne_pares(lista):
    nova_lista = []
    for numero in lista:
        if numero % 2 == 0:
             nova_lista.append(numero)
    return nova_lista

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 17,18, 22, 32]
print(retorne_pares(numeros))