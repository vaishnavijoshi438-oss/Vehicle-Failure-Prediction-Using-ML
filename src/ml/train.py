from pathlib import Path
import joblib, pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score
from xgboost import XGBClassifier
from .features import FEATURES

ROOT = Path(__file__).resolve().parents[2]
def train():
    df = pd.read_csv(ROOT / "data/vehicle_failure_prediction_100000.csv")
    X, y = df[FEATURES], df["Failure"]
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=.2, random_state=42, stratify=y)
    model = XGBClassifier(n_estimators=250, max_depth=5, learning_rate=.05,
        subsample=.85, colsample_bytree=.85, eval_metric="logloss",
        random_state=42, n_jobs=4)
    model.fit(Xtr, ytr)
    p = model.predict_proba(Xte)[:,1]
    pred = (p >= .5).astype(int)
    metrics = {"accuracy":accuracy_score(yte,pred), "precision":precision_score(yte,pred,zero_division=0),
        "recall":recall_score(yte,pred,zero_division=0), "f1":f1_score(yte,pred,zero_division=0),
        "roc_auc":roc_auc_score(yte,p)}
    out = ROOT / "models"; out.mkdir(exist_ok=True)
    joblib.dump(model, out / "xgb_failure_model.joblib")
    pd.DataFrame([metrics]).to_csv(ROOT/"outputs/model_metrics.csv", index=False)
    print(pd.Series(metrics).to_string())
    print("Saved models/xgb_failure_model.joblib")
if __name__ == "__main__": train()
