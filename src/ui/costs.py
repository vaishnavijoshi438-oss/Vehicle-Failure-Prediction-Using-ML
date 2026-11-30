import streamlit as st
def render(df):
    st.title("Maintenance Cost & ROI Optimizer")
    st.caption("Editable business assumptions — illustrative estimates, not verified savings.")
    a,b=st.columns(2)
    with a:
        preventive=st.number_input("Preventive maintenance cost per vehicle (₹)",min_value=0,value=5000,step=500)
        breakdown=st.number_input("Breakdown cost per vehicle (₹)",min_value=0,value=35000,step=1000)
        vehicles=st.number_input("Vehicles considered",min_value=1,value=20)
    with b:
        avoided=st.slider("Expected breakdowns avoided (%)",0,100,30)
        program=st.number_input("Program / monitoring cost (₹)",min_value=0,value=25000,step=1000)
    avoided_n=vehicles*avoided/100
    benefits=avoided_n*breakdown
    costs=vehicles*preventive+program
    net=benefits-costs
    roi=(net/costs*100) if costs else 0
    x,y,z=st.columns(3); x.metric("Estimated avoided breakdown cost",f"₹{benefits:,.0f}"); y.metric("Total planned cost",f"₹{costs:,.0f}"); z.metric("Estimated ROI",f"{roi:.1f}%")
    st.metric("Net estimated benefit",f"₹{net:,.0f}")
    st.write(f"Assumed avoided breakdowns: **{avoided_n:.1f}** of {vehicles} vehicles.")
