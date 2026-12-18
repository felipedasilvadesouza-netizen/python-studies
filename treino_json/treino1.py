import json

usuarios = [
    {"nome": "Carlos", "telefone": "9999-1111", "ativo": True},
    {"nome": "Marina", "telefone": None, "ativo": False}
]
# 1 Salvando em arquivos JSON (Python -> JSON)
with open("usuarios.json", "w", encoding="utf-8") as arquivo:
    json.dump(usuarios, arquivo, indent=4, ensure_ascii=False)

# 2 Lendo de um arquivo JSON (JSON -> Python)

with open("usuarios.json", "r", encoding="utf-8") as arquivo:
    dados_carregados = json.load(arquivo)

print(dados_carregados[0]["nome"])

# with open("usuarios.json", "r", encondig="utf-8") as arquivo:
#     lista_usuarios = json.load(arquivo)

# print(lista_usuarios)

novo_usuario = {"nome": "João", "telefone": 7777-3333, "ativo": "ativo"}

dados_carregados.append(novo_usuario)

with open("usuarios.json", "w", encoding="utf-8") as arquivo:
    json.dump(dados_carregados, arquivo, indent=4, ensure_ascii=False)