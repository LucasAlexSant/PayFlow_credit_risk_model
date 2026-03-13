# 🚀 API Flask - PayFlow Credit Risk

Aplicação simples em Flask para fazer inferência com o modelo treinado de risco de crédito.


## 🏃 Como Usar

### 1️⃣ Iniciar o Servidor

```bash
python .\src\app.py
```

Você verá:
```
🚀 Carregando modelo: Logistic Regression
📊 AUC-ROC: 0.xxxx
✨ Iniciando servidor Flask na porta 5000...
```

### 2️⃣ Testar a API (em outro terminal)

```bash
python .\src\test_api.py
```

## 📡 Endpoints

### GET `/`
Informações gerais da API
```
curl http://localhost:5000/
```

Resposta:
```json
{
  "modelo": "Logistic Regression",
  "auc_roc": 0.75,
  "n_features": 22
}
```

### POST `/predict`
Fazer previsão de inadimplência

```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{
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
    "inadimplencias_anteriores": 0,
    "dias_atraso_max_12m": 0,
    "reclamacoes_6m": 9,
    "possui_avalista": 1,
    "canal_aquisicao": "app",
    "regiao": "Sudeste",
    "tipo_produto": "emprestimo_pessoal"
  }'
```

Resposta:
```json
{
  "status": "sucesso",
  "probabilidade_inadimplencia": 0.1234,
  "percentual": "12.34%",
  "risco": "Baixo",
  "recomendacao": "Aprovar"
}
```

