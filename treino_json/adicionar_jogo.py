import json

novo_jogo = {"nome": "Roblox", "ano": "2018", "zerado": False}
with open("jogos.json", "r",encoding="utf-8") as arquivo:
    meus_jogos = json.load(arquivo)

meus_jogos.append(novo_jogo)

with open("jogos.json", "w", encoding="utf-8") as arquivo:
    json.dump(meus_jogos,arquivo, indent=4, ensure_ascii=False)
