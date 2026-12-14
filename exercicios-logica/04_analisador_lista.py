numeros = []
while True:
    numero = float(input("Digite qualquer número (0, se deseja encerrar o programa): "))
    if numero != 0:
        numeros.append(numero)
    else:
        numeros.append(numero)
        break
print(f"A quantidade de numeros digitados é: {len(numeros)}")
print(f"O maior némero entre todos os digitados é: {max(numeros)}")
print(f"O menor número digitado foi: {min(numeros)}")
print(f"A soma total dos números digitados é de: {sum(numeros)}")
for i in numeros:
    if i % 2 == 0:
        print('par: ',i)