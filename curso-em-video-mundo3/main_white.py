with open("anotacoes.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("estudando Python para dominar JSON!")

with open("anotacoes.txt", "r", encoding="utf-8") as arquivo:
    conteudo = arquivo.read()
    print (conteudo)