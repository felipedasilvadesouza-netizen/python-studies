import httpx

url = "https://viacep.com.br/ws/69010240/json/"

# faz a requisição GET

resposta = httpx.get(url)

if resposta.status_code == 200:
    dados = resposta.json()
    print(f"Logradouro: {dados['logradouro']}")
    print(f"Bairro: {dados['bairro']} - {dados['localidade']} / {dados['uf']}")
else:
    print(f"Erro na requisição: {resposta.status_code}")