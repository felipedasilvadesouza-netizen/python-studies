import json
# usuarios = [
#     {"nome": "Carlos", "cidade": "Manaus", "pontos": 50},
#     {"nome": "Ana", "pontos": 30},
#     {"cidade": "Manaus"},
#     {"nome": "Lucas", "cidade": "Curitiba", "pontos": 20},
# ]

# for usuario in usuarios:
#         print(usuario.get("nome", "anônimo"))
#         print(usuario.get("cidade", "não informado"))
#         print(usuario.get("pontos", 0))
# dados = []
# try:
#     with open("config.json", "r", encoding="utf-8") as arquivo:
#           config = json.load(arquivo)
    

# except FileNotFoundError :
#     print("Arquivo config.json não encontrado Carregando configuração padrão...")
#     dicionario = {"tema":"escuro","idioma":"pt-Br"}
#     config = dicionario
# print("Configuração atual:", config)


respostas_servidor =['{"status": "Ok", "codigo": 200}',
                    '{"status": "Erro", "codigo": 500}',
                    '{"mensagem": "sem status"}',
                    'texto ínvalido'
]

for item in respostas_servidor:
        try:
            dados = json.loads(item)
            print(dados.get("status", "Status não informado"))
        except json.JSONDecodeError as erro:
            print("O pacote foi corrompido", erro)