import streamlit as st
import random

st.set_page_config(page_title="Valentine 💖", layout="centered")

st.markdown("""
<h2 style='text-align:center;'>
Ananya, will you be my Valentine? ❤️🥺
</h2>
""", unsafe_allow_html=True)

if "no_size" not in st.session_state:
    st.session_state.no_size = 1.0

if "accepted" not in st.session_state:
    st.session_state.accepted = False

if st.session_state.accepted:
    st.markdown("""
    <h1 style='text-align:center;color:red;'>YAAAY ANANYA ❤️😍🎉</h1>
    <div style="text-align:center;">
        <img src="https://media.giphy.com/media/l0MYt5jPR6QX5pnqM/giphy.gif" width="300">
        <p>Best decision ever 😘</p>
    </div>
    """, unsafe_allow_html=True)
else:
    col1, col2 = st.columns(2)

    with col1:
        if st.button("YES 💖", use_container_width=True):
            st.session_state.accepted = True

    with col2:
        if st.button("No 🙄", use_container_width=True, key=random.random()):
            st.session_state.no_size *= 0.85
            st.experimental_rerun()

    st.markdown(
        f"<p style='text-align:center;font-size:{14 * st.session_state.no_size}px;color:gray;'>"
        "Come on Ananya… you know you want to 😏"
        "</p>",
        unsafe_allow_html=True
    )

