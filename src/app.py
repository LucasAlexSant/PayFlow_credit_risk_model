from flask import Flask, request, jsonify
import joblib
import json
import pandas as pd
from pathlib import Path

app = Flask(__name__)

# Caminhos
MODEL_PATH = Path(__file__).parent.parent / "models"

model = joblib.load(MODEL_PATH / "model_lr.pkl")
scaler = joblib.load(MODEL_PATH / "scaler.pkl")

with open(MODEL_PATH / "model_metadata.json") as f:
    metadata = json.load(f)

SCALED_FEATURES = [
    "idade","renda_mensal","tempo_emprego_anos","score_credito",
    "valor_solicitado","prazo_meses","juros_mensal_pct","qtde_cartoes",
    "qtde_contratos_abertos","inadimplencias_anteriores",
    "dias_atraso_max_12m","reclamacoes_6m"
]

CATEGORICAL_FEATURES = ["regiao","canal_aquisicao","tipo_produto"]

MODEL_COLUMNS = [
    'idade','renda_mensal','tempo_emprego_anos','autonomo','score_credito',
    'valor_solicitado','prazo_meses','juros_mensal_pct','qtde_cartoes',
    'qtde_contratos_abertos','utilizacao_credito','inadimplencias_anteriores',
    'dias_atraso_max_12m','reclamacoes_6m','possui_avalista',
    'regiao_Nordeste','regiao_Norte','regiao_Sudeste','regiao_Sul',
    'canal_aquisicao_loja','canal_aquisicao_parceiro','canal_aquisicao_site',
    'tipo_produto_cartao','tipo_produto_emprestimo_pessoal'
]


def prever_cliente(dados):

    df = pd.DataFrame([dados])

    df = pd.get_dummies(df, columns=CATEGORICAL_FEATURES, drop_first=True)

    df = df.reindex(columns=MODEL_COLUMNS, fill_value=0)

    df[SCALED_FEATURES] = scaler.transform(df[SCALED_FEATURES])

    prob = model.predict_proba(df)[0,1]

    if prob > 0.6:
        risco, recomendacao = "Alto", "Negar"
    elif prob > 0.4:
        risco, recomendacao = "Médio", "Aprovar com restrição"
    else:
        risco, recomendacao = "Baixo", "Aprovar"

    return {
        "probabilidade": round(prob,4),
        "percentual": f"{prob*100:.2f}%",
        "risco": risco,
        "recomendacao": recomendacao
    }


@app.route("/")
def home():
    return jsonify({
        "api": "PayFlow Credit Risk",
        "modelo": metadata["modelo"]
    })


@app.route("/predict", methods=["POST"])
def predict():

    dados = request.get_json()

    if not dados:
        return jsonify({"erro":"nenhum dado enviado"}), 400

    resultado = prever_cliente(dados)

    return jsonify(resultado)


if __name__ == "__main__":
    print("API rodando em http://localhost:5000")
    app.run(debug=True)