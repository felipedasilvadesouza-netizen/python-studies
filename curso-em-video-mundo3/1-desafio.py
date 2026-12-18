numeros = (
	'zero', 'um', 'dois', 'três', 'quatro', 'cinco', 'seis', 'sete', 'oito', 'nove',
	'dez', 'onze', 'doze', 'treze', 'quatorze', 'quinze', 'dezesseis', 'dezessete',
	'dezoito', 'dezenove', 'vinte',
)

while True:
    try:
        numero_digitado = int(input("Digite um numero entre 0 a 20: "))
        if numero_digitado >= 0 and numero_digitado <= 20:
            print(f"O numero digitado é {numeros[numero_digitado]}")
            break
        else:
            print("Digite um numero valido")
    except ValueError:
        print("digite um número valido")