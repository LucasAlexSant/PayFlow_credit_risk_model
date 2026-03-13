# PayFlow Credit Risk 💳

Projeto desenvolvido para o desafio **CRISP-DM na prática (Pós-Tech)**.

O objetivo é prever a **probabilidade de inadimplência em até 90 dias (`default_90d`)** após concessão de crédito em uma fintech fictícia (PayFlow).

---

## Problema

A PayFlow observou aumento de inadimplência nos primeiros 90 dias, causando:

- perda financeira (default)  
- sobrecarga no time de cobrança  
- limitação no crescimento da carteira  

O modelo busca apoiar decisões de crédito mais **consistentes e escaláveis**.

---

## Target

`default_90d`

- **Unidade:** cliente / contrato  
- **Ação:** cliente entra em inadimplência  
- **Período:** até 90 dias após concessão  

---

## Instalação

```bash
pip install -r requirements.txt
```

---

## Treinamento

```bash
jupyter notebook notebooks/dataset_treino.ipynb
```

---

## Inferência

```python
from src.inference import PayFlowScorer

scorer = PayFlowScorer(
    model_path="models/final_model_ensemble.pkl",
    scaler_path="models/scaler_preprocessor.pkl"
)

score = scorer.predict(cliente)
print(score)
```

---

## Modelos avaliados

- Logistic Regression  
- Decision Tree  
- Random Forest  
- XGBoost  
- Ensemble (Voting)

---

## Resultados

| Modelo | AUC |
|------|------|
| Logistic Regression | 0.74 |
| Random Forest | 0.74 |
| Ensemble | 0.73 |
| XGBoost | 0.70 |
| Decision Tree | 0.69 |

---

## Stack

Python • Pandas • Scikit-Learn • XGBoost