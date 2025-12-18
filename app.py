import streamlit as st
import pandas as pd
import random
from datetime import datetime, timedelta
import requests

API_KEY = "kdp_765bc45c895183e9ca7278d4b35d96d207081db4ed98323edcc7fe9bbfa13d5a"

st.set_page_config(page_title="Kaspa Transaction Tracker")
st.title("Kaspa Transaction Viewer")

# wallets = [f"kaspa_wallet_{i}" for i in range(1,51)]

def fetch_transaction(address):
    url = f"https://api.kas.fyi/v1/addresses/{address}/transactions"
    headers = {"x-api-key":API_KEY}
    resp= requests.get(url, headers=headers)
    resp.raise_for_status()

    data = resp.json().get("transactions",[])
    rows = []

    for condition in data:

        amount_received = float(condition.get("amountReceived",0)) 
        amount_sent = float(condition.get("amountSent",0))   

        if amount_received > 0:
            condition_type = "RECIEVED"
            amount = amount_received
        else:
            condition_type = "SENT"
            amount = amount_sent
        timegot = condition.get("blockTime")

        if timegot is not None:
            timegot = float(timegot)
            timeconvert = datetime.fromtimestamp(timegot / 1000).strftime("%Y-%m-%d %H:%M:%S")
        else: 
            timeconvert = "Unknown"
        

        rows.append({

            "Timestamp": timeconvert,
            "Type": condition_type,
            "Amount": f"{amount:+.2f} KAS",
            "Sender/Reciver": condition.get("counterpartyAddress","Unknown")
        })



    return pd.DataFrame(rows)




# def gen_transaction(wallet, n=10):
#     typ = []
#     for i in range(n):
#         type_typ = random.choice(["RECIEVED","SENT"])
#         amount = round(random.uniform(99,2980),2)
#         otherwallet = random.choice([w for w in wallets if w != wallet])
#         timestamp = datetime.now() - timedelta(minutes=random.randint(0,1000))

#         if type_typ == "SENT":
#             amount = -amount
#         typ.append({
#             "Timestamp": timestamp.strftime("%Y-%m-%d %H:%M:%S"),
#             "Type": type_typ,
#             "Amount": f"{amount:+.2f} KAS",
#             "Sender/Reciver": otherwallet,
#         })
#     return pd.DataFrame(typ)


        
wallet_input = st.text_input("Enter Kaspa Wallet Address")

if wallet_input:

        st.subheader(f"Recent transactions for {wallet_input}")
        data_show = fetch_transaction(wallet_input)
        # st.dataframe(data_show)

        if data_show.empty:
             st.warning("No transactions found for this wallet.")
        else:   

            filter = st.selectbox("Filter by Type", options=["All","RECIEVED", "SENT"])
            if filter != "All":
                data_show  = data_show[data_show["Type"] == filter]

            def col_highlight(row):

                color="green" if row['Type'] == "RECIEVED" else "red"
                return ['color: {}'.format(color) for i in row]
            
            st.dataframe(data_show.style.apply(col_highlight, axis=1), use_container_width=True)


