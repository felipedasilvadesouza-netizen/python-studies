import json
resposta = '{"materia": "python","faltas": 4, "limite_estourado": false}'

dados = json.loads(resposta)

dados["faltas"] = 10
dados["limite_estourado"] = True
dados_string = json.dumps(dados, indent=4, ensure_ascii=False)
print(type(dados))
print(dados)
print(dados_string)

dados_produto = '{"nome": "Teclado Mecânico", "preco": 250.50, "estoque": 12}'

dados = json.loads(dados_produto)

preco_total = dados["preco"] * dados["estoque"]

dados["total_valor_estoque"] =preco_total

print(dados)

usuario = {
    "nome": "João Silva",
    "idade": 28,
    "ativo": True,
    "habilidades": ["Python", "SQL","Autonomia"]
}

usuario_str = json.dumps(usuario, indent=4, ensure_ascii=False)

print(usuario_str)

tarefas = [
    {"id": 1, "titulo": "Estudar Python", "concluida": True},
    {"id": 2, "titulo": "Praticar JSON", "concluida": False},
    {"id": 3, "titulo": "Estudar Python", "concluida": False}
]

with open("tarefas.json", "w", encoding="utf-8") as arquivo:
    json.dump(tarefas,arquivo, indent=4, ensure_ascii=False)

with open("tarefas.json", "r", encoding="utf-8") as arquivo:
    tarefas_ler = json.load(arquivo)

for tarefa in tarefas_ler:
    if tarefa["concluida"] is False:
        print(tarefa["titulo"])