"""
DISPLAYING DATA
=================
Turning a DataFrame into something someone else can actually read.
Run:  streamlit run 01_displaying_data.py
"""

import pandas as pd
import streamlit as st

df = pd.DataFrame({
    "name": ["Router-A", "Switch-B", "AP-Lobby"],
    "type": ["router", "switch", "access point"],
    "open_issues": [0, 3, 1],
})
# --- 1. st.dataframe - interactive, sortable, scrollable -----------

st.dataframe(df)


# --- 2. st.table - static, simpler, no sorting ---------------------

st.table(df.head(2))


# --- 3. st.metric - a big headline number, with an optional delta -----

flagged = len(df[df["open_issues"] > 0])
st.metric("Flagged devices", flagged)

if flagged == 0:
    st.success("All systems normal")
else:
    st.warning(f"{flagged} device(s) need attention")

threshold = st.slider("Show issues above", 0, 5, 0)
st.dataframe(df[df["open_issues"] > threshold])


search = st.text_input("Search by name")
st.dataframe(df[df["name"].str.contains(search, case=False, regex=False)])

# --- TRY IT ------------------------------------------------------------------
# 1. Build a small DataFrame of your own and display it with st.dataframe().
# 2. Show a metric for how many rows are flagged in your DataFrame.
# 3. Use st.success/st.warning/st.error to report your flagged count,
#    choosing the right one based on whether it is 0 or more than 0.
