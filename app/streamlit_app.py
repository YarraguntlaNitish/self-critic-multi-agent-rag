import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
from main import run

st.title("🧠 Self-Critic Multi-Agent RAG")

query = st.text_input("Ask something:")

if st.button("Run") and query:
    result = run(query)

    st.subheader("✅ Final Answer")
    st.write(result["final_answer"])

    st.subheader("🔁 Iterations")

    for step in result["history"]:
        st.markdown(f"### Iteration {step['iteration']}")
        st.write("Score:", step["score"])
        st.write("Answer:", step["answer"])
        st.write("Factual:", step["factual"])
        st.write("Reasoning:", step["reasoning"])
        st.write("Clarity:", step["clarity"])
        st.markdown("---")