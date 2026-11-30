import streamlit as st
import plotly.express as px
def render(df):
    st.title("Fleet Executive Overview")
    a,b,c,d=st.columns(4)
    a.metric("Fleet vehicles",f"{len(df):,}")
    b.metric("Recorded failures",f"{int(df.Failure.sum()):,}")
    c.metric("Observed failure rate",f"{df.Failure.mean()*100:.2f}%")
    d.metric("High-risk vehicles",f"{int((df.Risk_Level=='HIGH').sum()):,}")
    x,y=st.columns(2)
    with x: st.plotly_chart(px.pie(df.Risk_Level.value_counts().reset_index(),names="Risk_Level",values="count",hole=.55,title="Risk mix"),use_container_width=True)
    with y: st.plotly_chart(px.histogram(df,x="Failure_Probability",nbins=35,title="Synthetic risk score distribution"),use_container_width=True)
    st.subheader("Priority maintenance queue")
    st.dataframe(df.nlargest(20,"Failure_Probability")[["Vehicle_ID","Mileage_KM","Engine_Temperature_C","Oil_Pressure_PSI","Failure_Probability","Risk_Level"]],use_container_width=True)
    st.caption("Synthetic demonstration data. Failure_Probability is a generated dataset field, not a calibrated model output.")
