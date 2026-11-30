import time, random
import pandas as pd, streamlit as st, plotly.graph_objects as go
from src.database.store import save_alert, read_alerts
def render(df):
    st.title("Live Fleet Monitoring")
    st.caption("Simulated telemetry stream — not connected to physical IoT devices.")
    ids=df.Vehicle_ID.sample(20,random_state=None).tolist()
    selected=st.selectbox("Select simulated vehicle",ids)
    row=df.loc[df.Vehicle_ID==selected].iloc[0]
    temp=round(float(row.Engine_Temperature_C)+random.uniform(-8,15),1)
    vib=round(float(row.Vibration_Level)*random.uniform(.7,2.0),2)
    oil=round(float(row.Oil_Pressure_PSI)+random.uniform(-8,5),1)
    a,b,c=st.columns(3); a.metric("Engine temperature",f"{temp} °C"); b.metric("Vibration",str(vib)); c.metric("Oil pressure",f"{oil} PSI")
    alerts=[]
    if temp>105: alerts.append(("HIGH",f"Engine temperature exceeded threshold: {temp} °C",temp))
    if vib>3.0: alerts.append(("HIGH",f"Abnormal vibration detected: {vib}",vib))
    if oil<22: alerts.append(("MEDIUM",f"Low oil pressure detected: {oil} PSI",oil))
    if alerts:
        for sev,msg,val in alerts:
            st.error(msg) if sev=="HIGH" else st.warning(msg)
            if st.button(f"Log alert: {msg}",key=msg):
                save_alert(selected,sev,msg,val); st.success("Alert stored in database.")
    else: st.success("No threshold breach in this simulated sample.")
    st.subheader("Alert history")
    hist=pd.DataFrame(read_alerts())
    if not hist.empty: st.dataframe(hist,use_container_width=True)
    else: st.info("No saved alerts yet. Use the Log alert button when a threshold is crossed.")
