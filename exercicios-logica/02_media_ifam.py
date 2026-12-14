print("simulador de media do aluno")

notas = []
contador = 1

while contador <= 4:
        nota = float(input(f"Digite a {contador}° nota: "))
    
        if nota > 10 or nota < 0:
            print ("Digite uma nota valida")
            continue
        else:
            print("Nota adicionada")
            notas.append(nota)
            contador += 1
    
soma = sum(notas)
media = soma /len(notas)

print(f"A mẽdia do estudante é de: {media:.2f}")
if media >= 6:
     print("aprovado")
elif media >= 4:
     print("recuperação")
else:
     print("reprovado")
