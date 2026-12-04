numeros = []

quantidade = int(input("Quantos números inteiros deseja informar? "))

for i in range(quantidade):
    numero = int(input(f"Digite o {i + 1}º número: "))
    numeros.append(numero)

pares = 0
impares = 0

for numero in numeros:
    if numero % 2 == 0:
        pares += 1
    else:
        impares += 1

print(f"Lista: {numeros}")
print(f"Quantidade de pares: {pares}")
print(f"Quantidade de ímpares: {impares}")
""


