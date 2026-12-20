import streamlit as st

st.title("Session State 연습")

if "count" not in st.session_state:

    st.session_state["count"] = 0

if st.button("숫자 증가"):

    st.session_state["count"] += 1

if st.button("초기화"):

    st.session_state["count"] = 0

st.write(
    "현재 숫자:",
    st.session_state["count"]
)