import streamlit as st

# --- Page Directory / Navigation ---
haowei_page = st.Page("haowei/home.py", title="Ticket Purchase", default=True)
nam_page = st.Page("nam/home.py", title="Admin Page", url_path="nam")
zen_page = st.Page("zen/home.py", title="Attractions", url_path="zen")

pg = st.navigation([haowei_page, nam_page, zen_page])

# Shared navigation links displayed at the top of every page
st.subheader("ZNH Amusement Park Website")
col1, col2, col3 = st.columns(3)
with col1:
    st.page_link(haowei_page, label="Ticket Purchase", icon="👤")
with col2:
    st.page_link(nam_page, label="Admin Page", icon="👤")
with col3:
    st.page_link(zen_page, label="Attractions", icon="👤")
st.divider()

pg.run()