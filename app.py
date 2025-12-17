import streamlit as st
import pandas as pd
import random
from datetime import datetime, timedelta

st.title("Kaspa Transaction Viewer")

wallets = [f"kaspa_wallet_{i}" for i in range(1,51)]

def gen_transaction(wallet, n=5):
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
    return typ
        

