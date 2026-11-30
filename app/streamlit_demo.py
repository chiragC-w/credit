import json
from urllib.request import Request, urlopen

import streamlit as st

st.title("Fraud score demo")
st.caption("A local demonstration; synthetic results do not measure real fraud accuracy.")
endpoint = st.text_input("Local API", "http://127.0.0.1:8000/score")
time = st.number_input("Elapsed seconds", min_value=0.0)
amount = st.number_input("Amount", min_value=0.0)
vectors = st.text_area("V1..V28 (comma separated)", ",".join(["0"] * 28))
if st.button("Score"):
    try:
        values = [float(v.strip()) for v in vectors.split(",")]
        payload = json.dumps({"Time": time, "Amount": amount, "V": values}).encode()
        with urlopen(Request(endpoint, payload, {"Content-Type": "application/json"}), timeout=20) as response:
            st.json(json.load(response))
    except Exception as exc:
        st.error(str(exc))
