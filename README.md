# 🛡️ Sentry — Online Fraud Detection System

A Streamlit web app that predicts fraud risk on financial transactions in real time using a trained ML model.

## Run locally
```bash
pip install -r requirements.txt
streamlit run fraud_detection.py
```

## Model
Trained on transaction data with features: type, amount, oldbalanceOrg, newbalanceOrig, oldbalanceDest, newbalanceDest, plus engineered features balanceDiffOrig and balanceDiffDest.