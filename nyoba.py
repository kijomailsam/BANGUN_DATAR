import pandas as pd
import streamlit as st

df = pd.DataFrame({"Nama": ["Andi", "Budi", "Citra"], "Umur": [23, 25, 22]})
st.dataframe(df)

st.table(df)

st.json({"Nama": "Andi", "Umur": 25})

# st.metric("Temperature", 25 10)

st.image("upin.jpg", caption="BOTAK", use_container_width=True)

if st.button("Klik Saya"):
    st.success("Tombol telah diklik!")
else:
    st.warning("Tombol belum diklik.")