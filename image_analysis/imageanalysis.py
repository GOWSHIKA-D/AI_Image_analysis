#Day 2 Python Imaging Library
from PIL import Image
import streamlit as st
import google.generativeai as g
a=st.file_uploader("")
g.configure(api_key="YOUR_API_KEY")
model=g.GenerativeModel("gemini-2.5-flash")
b=st.text_input("Enter ")
if st.button("submit"):
    a=Image.open(a)
    r=model.generate_content([a,b])
    st.write(r.text)