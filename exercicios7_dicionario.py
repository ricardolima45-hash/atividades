principal = {}
backup = {}

while True:
    chave = input("Digite a chave: ")

    if chave == "0":
        break

    valor = input("Digite o valor: ")

    principal[chave] = valor
    backup[chave] = valor

    if len(principal) == 5:
        print("Dados armazenados:")
        print(principal)

        principal = {}

print("Dicionário de backup:")
print(backup)