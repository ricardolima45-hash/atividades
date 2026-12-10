def maior_numero(*args):
    return max(args)

numeros = []

quantidade = int(input("Quantos números deseja informar? "))

for i in range(quantidade):
    numero = int(input(f"Digite o {i + 1}º número: "))
    numeros.append(numero)

print("O maior número é:", maior_numero(*numeros))