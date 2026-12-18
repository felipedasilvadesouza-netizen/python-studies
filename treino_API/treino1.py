import json



loja = {
    "nome": "Tech Manaus",
    "categoria": ["Hardware", "Periféricos",],
    "produtos": [
        {"id": 101,"nome": "Mouser Gamer","preco": 150.0,"estoque":12},
        {"id": 102,"nome": "Teclado Mecânico","preco": 320.0,"estoque":5},
        {"id": 103,"nome": "Monitor 24","preco": 890.0,"estoque": 0}
    ]
}

print(loja.get(  "produtos")[1].get("nome"))

loja["categoria"].append("Monitores")
print(loja.get("categoria"))

loja["produtos"][2]["estoque"] = 24

print(loja.get("produtos")[2].get("estoque"))

for item in loja["produtos"]:
    if item["preco"] > 200.0:
        print(item.get("nome"))


resposta_api = '''
{
    "cidade": "Manaus",
    "temperatura_atual":31,
    "previsao_proximos_dias": [
        {"dia":"Sexta", "max": 33, "min": 24, "chuva": true},
        {"dia":"Sábado", "max": 30, "min": 23, "chuva": true},
        {"dia":"Domingo", "max": 34, "min": 25, "chuva": false}
        ]
}
'''

dados = json.loads(resposta_api)

with open("temperatura.json", "w", encoding="utf-8") as arquivo:
    json.dump(dados, arquivo, indent=4, ensure_ascii=False)

with open("temperatura.json", "r", encoding="utf-8") as arquivo:
    dados_ler = json.load(arquivo)



print(dados_ler)

print(dados["previsao_proximos_dias"][2]["max"])

dados["sensacao_termica"] = 35


print(dados)

dados_str = json.dumps(dados, indent=4, ensure_ascii=False)


print(dados_str)

turma = [
    {"aluno": "Ana", "notas": [8.5,9.0,7.5]},
    {"aluno": "Bruno", "notas": [6.0,5.5,7.0]},
    {"aluno": "Carla", "notas": [9.5,9.5,10.0]},
]

with open("turma.json", "w", encoding="utf-8") as arquivo:
    json.dump(turma,arquivo, indent=4, ensure_ascii=False)

with open("turma.json", "r", encoding="utf-8") as arquivo:
    turma_ler = json.load(arquivo)


media_aluno = {}
for item in turma_ler:
    nome = item["aluno"]
    media =  round(sum(item["notas"]) / len(item["notas"]), 2)

    media_aluno[nome] = media

print(media_aluno)


pedidos  = [
    {
        "pedido_id": 1, 
        "cliente": "Lucas",
        "itens": [
            {"produto": "café", "qnd": 2, "preco_unit": 15.0},
            {"produto": "Pão de Queijo", "qnd": 5, "preco_unit": 4.0}
        ]
    },
    {
        "pedido_id": 2, 
        "cliente": "Mariana",
        "itens": [
            {"produto": "Suco", "qnd": 1, "preco_unit": 8.0},
            {"produto": "Café", "qnd": 1, "preco_unit": 15.0}
        ]
    }
]

for pedido in pedidos:
    valor_gasto = (pedido["itens"][0]["preco_unit"] * pedido["itens"][0]["qnd"]) + (pedido["itens"][1]["preco_unit"] * pedido["itens"][1]["qnd"])

    print(f"{pedido["cliente"]} gastou R$ {valor_gasto:.2f}")

resumo_pedidos = {}

for pedido in pedidos:
    qnd = pedido["itens"][0]["qnd"] + pedido["itens"][1]["qnd"]
    nome_item1 = pedido["itens"][0]["produto"]
    nome_item2 = pedido["itens"][1]["produto"]
    if nome_item1 not in resumo_pedidos:
        resumo_pedidos[nome_item1] = 0
    elif nome_item2 not in resumo_pedidos:
        resumo_pedidos[nome_item2] = 0
    resumo_pedidos[nome_item1] += qnd
print(resumo_pedidos)