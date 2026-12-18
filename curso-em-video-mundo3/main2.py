tarefas = [
    {"titulo": "Estudar listas", "concluida": True},
    {"titulo": "Praticar dicionários", "concluida": False},
    {"titulo": "Revisar arquivos", "concluida": False}
]


with open ("pendentes.txt", "w", encoding="=utf-8") as arquivo:
    for item in tarefas:
        if item["concluida"] is False:
            arquivo.write(item["titulo"] + ""
            "\n") 