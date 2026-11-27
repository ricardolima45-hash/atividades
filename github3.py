
palavras = []

for i in range(3):
    palavra = input("Digite uma palavra: ")
    palavras.append(palavra)

maior = palavras[0]

for palavra in palavras:
    if (palavra) > (maior):
        maior = palavra

print("A maior palavra é:", maior)
print("Quantidade de caracteres:", len(maior))
