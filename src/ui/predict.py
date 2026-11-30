from pathlib import Path
import joblib, pandas as pd, streamlit as st, plotly.express as px
from src.ml.features import FEATURES
ROOT=Path(__file__).resolve().parents[2]
def render(df):
    st.title("Predict & Explain")
    model_path=ROOT/"models/xgb_failure_model.joblib"
    if not model_path.exists():
        st.warning("Model not trained. In terminal run: python -m src.ml.train")
        return
    model=joblib.load(model_path)
    defaults=df[FEATURES].median(numeric_only=True)
    with st.form("vehicle_prediction"):
        vals={}
        cols=st.columns(2)
        for i,f in enumerate(FEATURES):
            vals[f]=cols[i%2].number_input(f.replace("_"," "),value=float(defaults[f]))
        go=st.form_submit_button("Predict risk")
    if go:
        X=pd.DataFrame([vals],columns=FEATURES)
        prob=float(model.predict_proba(X)[0,1])
        st.metric("Model-estimated failure risk",f"{prob*100:.1f}%")
        st.caption("Model score on synthetic training data; not a real-world calibrated probability.")
        try:
            import shap
            explainer=shap.TreeExplainer(model)
            sv=explainer(X)
            values=sv.values
            if len(values.shape)==3: contrib=values[0,:,1]
            else: contrib=values[0]
            exp=pd.DataFrame({"Feature":FEATURES,"SHAP contribution":contrib})
            exp=exp.reindex(exp["SHAP contribution"].abs().sort_values(ascending=False).index)
            st.subheader("Why did the model produce this score?")
            st.plotly_chart(px.bar(exp.head(12),x="SHAP contribution",y="Feature",orientation="h",
                color="SHAP contribution",color_continuous_midpoint=0,title="SHAP feature contributions"),use_container_width=True)
        except Exception as e:
            st.info(f"SHAP explanation unavailable: {e}")
