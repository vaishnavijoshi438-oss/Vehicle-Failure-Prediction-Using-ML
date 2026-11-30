import os
import streamlit as st
def render(df):
    st.title("AI Maintenance Copilot")
    st.caption("Fleet Q&A demo. For external LLM use, configure OPENAI_API_KEY in .env.")
    q=st.chat_input("Ask about fleet risk, maintenance priorities or failure counts")
    if q:
        lower=q.lower()
        if "high risk" in lower or "highest risk" in lower:
            top=df.nlargest(10,"Failure_Probability")[["Vehicle_ID","Failure_Probability","Risk_Level"]]
            st.dataframe(top,use_container_width=True)
            st.info("These are the top rows by the dataset's synthetic risk score.")
        elif "failure" in lower or "failures" in lower:
            st.write(f"Dataset contains {int(df.Failure.sum()):,} records labelled as failures out of {len(df):,}.")
        elif "maintenance" in lower or "service" in lower:
            st.dataframe(df.nlargest(10,"Failure_Probability")[["Vehicle_ID","Days_Since_Last_Maintenance","Risk_Level"]])
        else:
            st.write("Try asking: 'Show highest risk vehicles', 'How many failures are recorded?', or 'Which vehicles need maintenance?'")
        st.caption("This built-in mode uses deterministic queries, not an LLM-generated diagnosis.")
