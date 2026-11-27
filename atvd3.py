i = 1
soma = 0
menor_preco = 0
nome_mais_barato = ""

while i <= 5:
    nome = input("Digite o nome do medicamento: ")
    preco = float(input("Digite o preço: R$ "))

    soma = soma + preco

    if i == 1:
        menor_preco = preco
        nome_mais_barato = nome
    elif preco < menor_preco:
        menor_preco = preco
        nome_mais_barato = nome

    i = i + 1

media = soma / 5

print("Medicamento mais barato:", nome_mais_barato)
print("Preço mais barato: R$", menor_preco)
print("Média dos preços: R$", media)

