from io import BytesIO
import streamlit as st
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from src.database.store import read_alerts
def render(df, role):
    st.title("Reports & Admin")
    st.write(f"Demo role: **{role}**")
    vehicle=st.selectbox("Choose vehicle for health report",df.Vehicle_ID.head(1000).tolist())
    row=df.loc[df.Vehicle_ID==vehicle].iloc[0]
    if st.button("Generate PDF vehicle health report"):
        buf=BytesIO(); c=canvas.Canvas(buf,pagesize=A4)
        c.setFont("Helvetica-Bold",18); c.drawString(50,800,"FleetGuard Vehicle Health Report")
        c.setFont("Helvetica",11); y=760
        for k in ["Vehicle_ID","Vehicle_Age_Years","Mileage_KM","Engine_Temperature_C","Oil_Pressure_PSI","Vibration_Level","Risk_Level","Failure_Probability","Failure_Type"]:
            c.drawString(50,y,f"{k}: {row[k]}"); y-=25
        c.drawString(50,y,"Note: Generated from synthetic demonstration data.")
        c.save(); buf.seek(0)
        st.download_button("Download PDF report",buf.getvalue(),f"{vehicle}_health_report.pdf","application/pdf")
    st.subheader("Stored alert events")
    events=read_alerts()
    st.dataframe([dict(x) for x in events],use_container_width=True) if events else st.info("No alert events recorded.")
    st.warning("Role selector is a UI demonstration only, not secure authentication or production RBAC.")
