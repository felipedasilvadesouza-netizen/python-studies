clima  = {
    "cidade": "Manaus", "atual": {"temperatura": 32, "condicoes": ["ensolarado", "Úmido"]}
}

print(clima["cidade"])
print(clima["atual"]["condicoes"][0])

print(clima["atual"].get("sensacao_termica", "Não informado"))

usuarios = [
    {"nome": "Carlos", "telefone": "9999-1111"},
    {"nome": "Marina", "telefone": None},
    {"nome": "Pedro", "telefone": "8888-2222"},
]

for item in usuarios:
    if item["telefone"]  is not None:
        print(item["nome"])
    else:
        print("não possui um número de telefone")


produtos = [
    {"nome": "Teclado", "preco": 100.0, "estoque": True},
    {"nome": "Mouse", "preco": 50.0, "estoque": False},
    {"nome": "Monitor", "preco": 800.0, "estoque": True}
]

for item in produtos:
    valor_adicional = item["preco"] * 0.10
    if item["estoque"] is True:
        item["preco"] += valor_adicional
    else:
        item["preco"] = None

for i in produtos:
    print(i["nome"], ":", i["preco"])

vendas = [
    {"vendedor": "Ana", "Valor": 150},
    {"vendedor": "Bruno", "Valor": 200},
    {"vendedor": "Ana", "Valor": 300},
    {"vendedor": "Carlos", "Valor": 100},
    {"vendedor": "Bruno", "Valor": 50},

]

resumo_vendas = {}
for item in vendas:
    vendedor = item["vendedor"]
    valor = item["Valor"]

    if vendedor not in resumo_vendas:
        resumo_vendas[vendedor] = 0
    resumo_vendas[vendedor] += valor

for vendedor, valor in resumo_vendas.items():
    print(f"O vendedor {vendedor} vendeu {valor}")