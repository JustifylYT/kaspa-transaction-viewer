import streamlit as st
import pandas as pd
import random
from datetime import datetime, timedelta

st.set_page_config(page_title="Kaspa Transaction Tracker")
st.title("Kaspa Transaction Viewer")

wallets = [f"kaspa_wallet_{i}" for i in range(1,51)]



def gen_transaction(wallet, n=10):
    typ = []
    for i in range(n):
        type_typ = random.choice(["RECIEVED","SENT"])
        amount = round(random.uniform(99,2980),2)
        otherwallet = random.choice([w for w in wallets if w != wallet])
        timestamp = datetime.now() - timedelta(minutes=random.randint(0,1000))

        if type_typ == "SENT":
            amount = -amount
        typ.append({
            "Timestamp": timestamp.strftime("%Y-%m-%d %H:%M:%S"),
            "Type": type_typ,
            "Amount": f"{amount:+.2f} KAS",
            "Sender/Reciver": otherwallet,
        })
    return pd.DataFrame(typ)


        
wallet_input = st.text_input("Enter Kaspa Wallet Address")

if wallet_input:

    if wallet_input in wallets:
        st.subheader(f"Recent transactions for {wallet_input}")
        data_show = gen_transaction(wallet_input)
        # st.dataframe(data_show)

        filter = st.selectbox("Filter by Type", options=["All","RECIEVED", "SENT"])
        if filter != "All":
            data_show  = data_show[data_show["Type"] == filter]

        def col_highlight(row):
            color="green" if row['Type'] == "RECIEVED" else "red"
            return ['color: {}'.format(color) for i in row]
        st.dataframe(data_show.style.apply(col_highlight, axis=1), use_container_width=True)



    else:
        st.warning("Invalid Wallet, Format: kaspa_wallet_n | where 50 <= n <= 1")

