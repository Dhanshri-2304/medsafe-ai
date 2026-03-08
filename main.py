import streamlit as st
from med_db import MED_DB
from PIL import Image
import pytesseract

st.title("MedSafe AI")
st.subheader("AI Driven Medical Safety Assistant")

# Medicine Checker
medicine = st.text_input("Enter Medicine Name")

if st.button("Check Medicine"):

    if medicine.lower() in MED_DB:
        st.success(MED_DB[medicine.lower()])
    else:
        st.warning("Medicine not found in database")

# Image Detection
st.subheader("Upload Medicine Image")

image = st.file_uploader("Upload Image")

if image is not None:

    img = Image.open(image)
    text = pytesseract.image_to_string(img)

    st.write("Detected Text:", text)