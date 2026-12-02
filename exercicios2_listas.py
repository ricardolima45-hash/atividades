doces = ["Brigadeiro","goiabada","Pudim", "Bolo de chocolate", "açucar", "Mousse"]

salgados = [ "Coxinha", "Pastel", "Empada", "Esfirra", "Pão de queijo", "Quiche"]

# Unindo as duas listas
lista_unificada = doces + salgados

# Colocando em ordem alfabética
lista_unificada.sort()

print("Lista unificada em ordem alfabética:")
for item in lista_unificada:
    print(item)