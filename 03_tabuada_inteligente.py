while True:
    numero = float(input("Digite um numero que deseja ver a tabuada: "))
    ultimo_resultado = int(input("digite até que numero deseja ver a tabuada: "))

    for i in range(1,ultimo_resultado + 1):
        resultado = numero * i
        print(f"{numero} x {i} = {resultado}")
    resposta = input("digite se deseja analisar outra tabuada(s/n): ")
    if resposta != 's':
        break