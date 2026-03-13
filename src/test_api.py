import requests
import json

BASE_URL = "http://localhost:5000"

clientes = {
    "baixo_risco": {
        "idade": 35,
        "renda_mensal": 4500,
        "tempo_emprego_anos": 5,
        "autonomo": 0,
        "score_credito": 750,
        "valor_solicitado": 10000,
        "prazo_meses": 24,
        "juros_mensal_pct": 1.5,
        "qtde_cartoes": 2,
        "qtde_contratos_abertos": 1,
        "utilizacao_credito": 0.45,
        "inadimplencias_anteriyores": 0,
        "dias_atraso_max_12m": 0,
        "reclamacoes_6m": 1,
        "possui_avalista": 1,
        "canal_aquisicao": "loja",
        "regiao": "Sudeste",
        "tipo_produto": "emprestimo_pessoal"
    },
    "alto_risco": {
        "idade": 45,
        "renda_mensal": 2500,
        "tempo_emprego_anos": 1,
        "autonomo": 1,
        "score_credito": 500,
        "valor_solicitado": 20000,
        "prazo_meses": 60,
        "juros_mensal_pct": 3.5,
        "qtde_cartoes": 5,
        "qtde_contratos_abertos": 4,
        "utilizacao_credito": 0.95,
        "inadimplencias_anteriores": 3,
        "dias_atraso_max_12m": 90,
        "reclamacoes_6m": 2,
        "possui_avalista": 0,
        "canal_aquisicao": "site",
        "regiao": "Nordeste",
        "tipo_produto": "cartao"
    }
}

def testar_api():

    try:
        r = requests.get(f"{BASE_URL}/")
        print("API conectada:", r.json())
    except:
        print("Servidor não está rodando. Execute: python app.py")
        return

    print("\nTestando previsões:\n")

    for nome, cliente in clientes.items():

        resp = requests.post(f"{BASE_URL}/predict", json=cliente)
        resultado = resp.json()

        print(nome.upper())

        print("Probabilidade:", resultado["percentual"])
        print("Risco:", resultado["risco"])
        print("Recomendação:", resultado["recomendacao"])

        print()

if __name__ == "__main__":
    testar_api()