import streamlit as st
from src.data.loader import load_fleet
from src.database.store import init_db
from src.ui import overview, predict, live, costs, copilot, admin

st.set_page_config(page_title="FleetGuard Enterprise", page_icon="🚘", layout="wide")
st.markdown("""
<style>
.stApp{background:#081321;color:#eaf2fb}
section[data-testid="stSidebar"]{background:#101f32}
div[data-testid="stMetric"]{background:#14283d;border:1px solid #24435f;padding:14px;border-radius:12px}
h1,h2,h3{color:#f4f8ff}
</style>
""", unsafe_allow_html=True)

init_db()
st.sidebar.title("🚘 FLEETGUARD")
st.sidebar.caption("Predictive Maintenance Intelligence")
role = st.sidebar.selectbox("Demo access role", ["Admin", "Fleet Manager", "Technician"])
page = st.sidebar.radio("WORKSPACE", [
    "Executive Overview", "Predict & Explain", "Live Monitoring",
    "Cost & ROI Optimizer", "AI Maintenance Copilot", "Reports & Admin"
])
st.sidebar.caption("Enterprise portfolio prototype · Synthetic data")
df = load_fleet()

if page == "Executive Overview":
    overview.render(df)
elif page == "Predict & Explain":
    predict.render(df)
elif page == "Live Monitoring":
    live.render(df)
elif page == "Cost & ROI Optimizer":
    costs.render(df)
elif page == "AI Maintenance Copilot":
    copilot.render(df)
else:
    admin.render(df, role)
