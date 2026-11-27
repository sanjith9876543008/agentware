import streamlit as st

st.set_page_config(page_title="Procurement Agent")

st.title("🛒 Procurement Agent v0.1")

st.subheader("AI Product Comparison")

st.write("Welcome! Your Procurement Agent is running.")

product1 = st.text_input("Enter First Product")
product2 = st.text_input("Enter Second Product")

if st.button("Compare Products"):
    st.write("Your comparison is starting!")
    