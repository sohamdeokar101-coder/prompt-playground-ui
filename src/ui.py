import os

import requests
import streamlit as st

from src.export_utils import generate_json_template, generate_python_snippet

st.set_page_config(
    page_title="Prompt Engineering & Model Playground UI",
    page_icon="🧪",
    layout="wide",
)

st.title("🧪 Prompt Engineering & Model Playground UI")
st.caption("Benchmark system prompts and model parameters across side-by-side execution panes.")

# --- SIDEBAR: GLOBAL PARAMETERS & CONFIGS ---
with st.sidebar:
    st.header("⚙️ Global Controls")

    default_model = os.getenv("OLLAMA_MODEL", "qwen3-vl:4b")
    selected_model = st.text_input("Target Model", value=default_model)

    st.subheader("Config A Parameters")
    temp_a = st.slider("Temperature (Pane A)", 0.0, 1.0, 0.2, 0.05)
    top_p_a = st.slider("Top-P (Pane A)", 0.0, 1.0, 0.9, 0.05)
    max_tokens_a = st.number_input("Max Tokens (Pane A)", 16, 2048, 256, 16)

    st.divider()

    st.subheader("Config B Parameters")
    temp_b = st.slider("Temperature (Pane B)", 0.0, 1.0, 0.8, 0.05)
    top_p_b = st.slider("Top-P (Pane B)", 0.0, 1.0, 0.95, 0.05)
    max_tokens_b = st.number_input("Max Tokens (Pane B)", 16, 2048, 256, 16)

# --- SYSTEM PROMPT & USER INPUT AREA ---
col_sys_a, col_sys_b = st.columns(2)

with col_sys_a:
    st.subheader("Pane A: System Prompt")
    sys_prompt_a = st.text_area(
        "System Prompt A",
        value="You are a strict technical auditor. Provide direct, bulleted factual summaries.",
        height=120,
        key="sys_a",
    )

with col_sys_b:
    st.subheader("Pane B: System Prompt")
    sys_prompt_b = st.text_area(
        "System Prompt B",
        value="You are an empathetic creative mentor. Provide engaging explanations with analogies.",
        height=120,
        key="sys_b",
    )

user_input = st.text_area(
    "User Prompt / Test Query",
    value="Explain why database indexes improve query execution performance.",
    height=80,
)

# --- EXECUTION BUTTON ---
if st.button("🚀 Run Comparative Benchmark", use_container_width=True):
    payload = {
        "user_input": user_input,
        "configs": [
            {
                "model_name": selected_model,
                "system_prompt": sys_prompt_a,
                "temperature": temp_a,
                "top_p": top_p_a,
                "max_tokens": max_tokens_a,
            },
            {
                "model_name": selected_model,
                "system_prompt": sys_prompt_b,
                "temperature": temp_b,
                "top_p": top_p_b,
                "max_tokens": max_tokens_b,
            },
        ],
    }

    try:
        with st.spinner("Executing comparative inference..."):
            res = requests.post("http://127.0.0.1:8000/api/benchmark", json=payload)
            if res.status_code == 200:
                st.session_state["benchmark_results"] = res.json()
            else:
                st.error(f"API Error: {res.text}")
    except Exception as e:
        st.error(f"Failed to connect to backend service: {str(e)}")

# --- SIDE-BY-SIDE RESPONSE RENDER ---
if "benchmark_results" in st.session_state:
    results = st.session_state["benchmark_results"]

    st.divider()
    res_col_a, res_col_b = st.columns(2)

    # Pane A Output
    with res_col_a:
        res_a = results[0]
        st.markdown("### 🅰️ Pane A Output")
        st.info(
            f"**Latency:** {res_a['latency_seconds']}s | **Tokens:** {res_a['tokens_used']} | "
            f"**Temp:** {res_a['temperature']} | **Top-P:** {res_a['top_p']}"
        )
        st.markdown(res_a["output_text"])

        with st.expander("📥 Export Config A"):
            json_exp_a = generate_json_template(res_a, user_input)
            py_exp_a = generate_python_snippet(res_a, user_input)
            st.download_button(
                "Download JSON Template", json_exp_a, "config_a.json", "application/json"
            )
            st.code(py_exp_a, language="python")

    # Pane B Output
    with res_col_b:
        res_b = results[1]
        st.markdown("### 🅱️ Pane B Output")
        st.info(
            f"**Latency:** {res_b['latency_seconds']}s | **Tokens:** {res_b['tokens_used']} | "
            f"**Temp:** {res_b['temperature']} | **Top-P:** {res_b['top_p']}"
        )
        st.markdown(res_b["output_text"])

        with st.expander("📥 Export Config B"):
            json_exp_b = generate_json_template(res_b, user_input)
            py_exp_b = generate_python_snippet(res_b, user_input)
            st.download_button(
                "Download JSON Template", json_exp_b, "config_b.json", "application/json"
            )
            st.code(py_exp_b, language="python")
