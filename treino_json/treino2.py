import json

jogos = [
    {"nome": "Fortnite", "ano": 2010, "zerado": False},
    {"nome": "minecraft", "ano": 2015, "zerado": True}
]

with open("jogos.json", "w", encoding="utf-8") as arquivo:
    json.dump(jogos,arquivo, indent= 4, ensure_ascii=False)

with open("jogos.json", "r", encoding="utf-8") as arquivo:
    meus_jogos = json.load(arquivo)

for item in meus_jogos:
    print(f"O jogo {item["nome"]} ({item["ano"]}) - Zerado: {item["zerado"]}")