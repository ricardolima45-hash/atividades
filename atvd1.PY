num1 = int(input("me informe um numero: "))
num2 = int(input("me diga seu segundo numero"))
soma=0
if num1 < num2:
    

    for numero in range(num1, num2):
        soma+= numero

    print(soma)
else:
    print("ERRO")

        