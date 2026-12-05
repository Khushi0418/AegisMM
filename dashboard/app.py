import streamlit as st
import plotly.express as px
from src.analytics.runner import run_benchmark

st.set_page_config(page_title="AegisMM", layout="wide")
st.title("AegisMM | Adversarial-Resilient Market Maker")
st.caption("Synthetic simulation only — no live exchange connectivity.")
steps = st.sidebar.slider("Simulation steps", 250, 10000, 2000, 250)
seed = st.sidebar.number_input("Random seed", min_value=0, value=42)

market_mode = st.sidebar.selectbox(
    "Market mode",
    ["Original", "Adversarial"]
)

adversarial = market_mode == "Adversarial"
if st.sidebar.button("Run benchmark", type="primary"):
    st.session_state["result"] = run_benchmark(
        steps=int(steps),
        seed=int(seed),
        adversarial=adversarial
    )
    st.session_state["market_mode"] = market_mode
if "result" not in st.session_state:
    st.info("Choose simulation settings and click **Run benchmark**.")
else:
    frames, summary = st.session_state["result"]
    st.subheader("Strategy comparison")
    st.dataframe(summary.round(4), use_container_width=True)
    selected = st.selectbox("Inspect strategy", list(frames.keys()), index=2)
    df = frames[selected]
    c1, c2, c3 = st.columns(3)
    c1.metric("Net P&L", f"{df.pnl.iloc[-1]:.2f}")
    c2.metric("Final inventory", int(df.inventory.iloc[-1]))
    c3.metric("Fills", int(df.fills.iloc[-1]))
    st.plotly_chart(px.line(df, x="steps", y="pnl", title="Marked-to-market P&L"), use_container_width=True)
    st.plotly_chart(px.line(df, x="steps", y=["bid", "mid", "ask"], title="Quotes and mid-price"), use_container_width=True)
    st.plotly_chart(px.line(df, x="steps", y="inventory", title="Inventory"), use_container_width=True)
    st.plotly_chart(px.line(df, x="steps", y="toxicity", title="Toxicity score"), use_container_width=True)
