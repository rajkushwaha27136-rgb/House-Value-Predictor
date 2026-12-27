import numpy as np
import pandas as pd
import streamlit as st
from sklearn.datasets import fetch_california_housing

from logic import estimate, train

st.set_page_config(page_title="HomeWorth", page_icon="🏡")
st.title("🏡 HomeWorth")


@st.cache_resource(show_spinner="Downloading data and training...")
def get_model():
    d = fetch_california_housing(as_frame=True)
    models, rmse = train(d.data, d.target * 100_000)
    return d.data, models, rmse


try:
    x, models, rmse = get_model()
except Exception:
    st.error("Could not download the dataset. Reload the page to try again.")
    st.stop()
st.caption(f"1990 census data. Typical test error (RMSE): ${rmse:,.0f}")
row = x.median().to_frame().T
for col in x.columns:
    row[col] = st.sidebar.slider(col, float(x[col].quantile(0.01)), float(x[col].quantile(0.99)), float(x[col].median()))
low, mid, high = estimate(models, row)[:, 0]
st.metric("Estimated value", f"${mid:,.0f}")
st.write(f"Likely range: {low:,.0f} to {high:,.0f} US dollars")
incomes = np.linspace(x.MedInc.quantile(0.05), x.MedInc.quantile(0.95), 30)
what = pd.concat([row] * 30, ignore_index=True)
what["MedInc"] = incomes
st.subheader("What if median income changed?")
st.line_chart(pd.DataFrame(estimate(models, what).T, index=incomes, columns=["Low", "Estimate", "High"]))
