import streamlit as st
import os

st.title("Hi Andrew")
st.header("Nce to meet you")
st.subheader("Subheader")
st.markdown("This is _Markdown_")
st.caption("small text")
code_example = """
def greet(name):
    print('hello', name)
"""
st.code(code_example, language="python")
