import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(
    page_title="Streamlit Demo",
    page_icon="📊",
    layout="wide",
)

st.title("📊 Streamlit Demo App")
st.markdown("A quick tour of Streamlit's core features.")

# ── Sidebar controls ──────────────────────────────────────────────
st.sidebar.header("Controls")
name = st.sidebar.text_input("Your name", placeholder="Enter your name")
num_points = st.sidebar.slider("Number of data points", 10, 500, 100)
chart_type = st.sidebar.selectbox("Chart type", ["Line", "Area", "Bar"])

if name:
    st.sidebar.success(f"Hello, {name}!")

# ── Generate sample data ──────────────────────────────────────────
np.random.seed(42)
dates = pd.date_range("2025-01-01", periods=num_points, freq="D")
df = pd.DataFrame(
    {
        "Date": dates,
        "Series A": np.random.randn(num_points).cumsum(),
        "Series B": np.random.randn(num_points).cumsum(),
        "Series C": np.random.randn(num_points).cumsum(),
    }
).set_index("Date")

# ── Metrics row ───────────────────────────────────────────────────
col1, col2, col3 = st.columns(3)
col1.metric("Series A (latest)", f"{df['Series A'].iloc[-1]:.2f}", f"{df['Series A'].diff().iloc[-1]:.2f}")
col2.metric("Series B (latest)", f"{df['Series B'].iloc[-1]:.2f}", f"{df['Series B'].diff().iloc[-1]:.2f}")
col3.metric("Series C (latest)", f"{df['Series C'].iloc[-1]:.2f}", f"{df['Series C'].diff().iloc[-1]:.2f}")

# ── Chart ─────────────────────────────────────────────────────────
st.subheader(f"{chart_type} Chart")
chart_fn = {"Line": st.line_chart, "Area": st.area_chart, "Bar": st.bar_chart}
chart_fn[chart_type](df)

# ── Data table ────────────────────────────────────────────────────
with st.expander("View raw data"):
    st.dataframe(df, use_container_width=True)

# ── Interactive form ──────────────────────────────────────────────
st.subheader("Feedback Form")
with st.form("feedback"):
    rating = st.slider("Rate this demo", 1, 5, 3)
    comment = st.text_area("Comments")
    submitted = st.form_submit_button("Submit")
    if submitted:
        st.success(f"Thanks for the {rating}-star rating!")
        if comment:
            st.info(f"You said: {comment}")
