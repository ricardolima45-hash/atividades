def soma_imposto(taxa, custo):
    imposto = custo * (taxa / 100)
    preco_final = custo + imposto
    return preco_final 

taxa = float(input("digite a porcentagem do imposto: "))
custo = float(input("digite o valor do produto: "))

print("preço final: ", soma_imposto(taxa, custo))