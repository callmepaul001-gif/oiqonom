import streamlit as st

st.set_page_config(page_title="Oiqonom", layout="wide")

st.markdown("""
<style>
    .stApp { background-color: #0a0a12; }
    h1 { color: #C9A227 !important; }
    .tag { color: #C9A227; letter-spacing: 3px; }
</style>
""", unsafe_allow_html=True)

st.title("OIQONOM")
st.markdown('<p class="tag">ENTRUSTED TO PERFORM</p>', unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Parity EVEN", "58%")
col2.metric("Parity ODD", "42%")
col3.metric("History", "1,000")
col4.metric("Score", "80%")

st.subheader("Digit Frequency Heatmap")
cols = st.columns(10)
freqs = [9,13,15,8,14,11,13,7,5,10]
for i, f in enumerate(freqs):
    cols[i].metric(str(i), f"{f}%")

st.info("Hot Digits: 2, 4, 6")
st.error("Cold Digits: 3, 7, 9")

st.success("ENTRY CANDIDATE — Digit 2 (EVEN)")

st.subheader("Bot Controls")
c1, c2, c3 = st.columns(3)
c1.selectbox("Symbol", ["R_100", "R_75", "R_50"])
c2.number_input("Stake", value=0.35)
c3.number_input("Cooldown", value=30)

if st.button("START DEMO"):
    st.balloons()
    st.write("Demo started")
