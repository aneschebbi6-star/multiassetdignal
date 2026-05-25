import streamlit as st

from fetcher import fetch_asset, get_assets
from indicators import add_indicators, get_signal


st.title("Signal Engine")

asset = st.selectbox("Actif", get_assets())

if st.button("Rafraichir"):
    st.cache_data.clear()


@st.cache_data(ttl=120, show_spinner=False)
def load_asset(symbol):
    return fetch_asset(symbol)


with st.spinner(f"Chargement des donnees pour {asset}..."):
    df, error = load_asset(asset)

if df is None or df.empty:
    st.error(f"Aucune donnee recue pour {asset}.")
    if error:
        st.caption(error)
    st.stop()

df = add_indicators(df)
rsi_values = df["RSI"].dropna() if "RSI" in df else []

st.metric("Signal", get_signal(df))

if len(rsi_values) > 0:
    st.metric("RSI", round(rsi_values.iloc[-1], 2))
else:
    st.metric("RSI", "N/A")
    st.info("Pas assez de donnees pour calculer le RSI.")

st.line_chart(df["Close"])
