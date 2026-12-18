import json
import httpx


def buscar_feriados(ano):
    
    url = f"https://brasilapi.com.br/api/feriados/v1/{ano}"
    try:
        resposta = httpx.get(url, timeout=10.0)
        resposta.raise_for_status()
        return resposta.json()

    except httpx.HTTPStatusError as e:
        print(f"Erro na API (Status {e.response.status_code}): Ano não encontrado")
        return []
    
    except httpx.RequestError as e:
        print(f"Erro de conexão: Verifique sua internet. Detalhe: {e}")
        return []

feriados_2026 = buscar_feriados(2026)
with open("feriados_2026.json", "w", encoding="utf-8") as arquivo:
    json.dump(feriados_2026, arquivo, indent=4, ensure_ascii=False)