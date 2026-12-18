import json
import re
dados_texto = '''
{
    "usuario": "Ana Silva",
    "idade": 28,
    "cursos": [
        {"nome": "Python Básico", "ativo": false},
        {"nome": "APIs e JSON", "ativo": true}
        ]
}
'''


dados = json.loads(dados_texto)

print(dados)

for curso in dados["cursos"]:
    if curso["ativo"] == True:
        print(curso)

produto = {
    "id": 101,
    "titulo": "Livro de Programa",
    "preco": 89.90,
    "disponivel": True
}

produto_texto = json.dumps(produto, indent=4, ensure_ascii=False)

print(produto_texto)

tarefas = [
    {"titulo":"lava_louça", "concluida": False},
    {"titulo":"lava_louça", "concluida": True}
]

with open("tarefas.json", "w", encoding="utf-8") as arquivo:
    json.dump(tarefas, arquivo, indent=4, ensure_ascii=False)

with open("tarefas.json", "r", encoding="utf-8") as arquivo:
    tarefas_atualizado = json.load(arquivo)

print(tarefas_atualizado)

tarefa_nova = {"titulo": "Passar pano", "concluida": False}
tarefas_atualizado.append(tarefa_nova)

with open("tarefas.json", "w", encoding="utf-8") as arquivo:
    json.dump(tarefas_atualizado, arquivo, indent=4, ensure_ascii=False)

resposta_api = '''
{ 
    "loja": "Tech Norte",
    "pedidos": [
        {"id": 1, "status": "entregue", "valor": 150.00},
        {"id": 2, "status": "cancelado", "valor":300.00},
        {"id": 3, "status": "entregue"},
        {"id": 4, "status": "entregue", "valor": 85.00,}
        ]
}
'''


try:
    resposta_texto = json.loads(resposta_api)
    print(resposta_texto)
except json.JSONDecodeError:
    resposta_texto_limpo = re.sub(r',\s*([\]}])', r'\1', resposta_api)
    print("invalido")
    resposta_texto = json.loads(resposta_texto_limpo) 
    print(resposta_texto)
    soma_total = 0
for pedido in resposta_texto["pedidos"]:
    if pedido["status"] == "entregue":
        soma_total += pedido.get("valor", 0)

print(soma_total)

