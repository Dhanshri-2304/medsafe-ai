import streamlit as st
from PIL import Image
import pytesseract
import cv2
import numpy as np

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

st.title("MedSafe AI")
st.subheader("AI Prescription Safety Checker")

uploaded_file = st.file_uploader("Upload Prescription Image", type=["jpg","png","jpeg"])

medicine_info = {
    "paracetamol": "Used for fever and pain relief.",
    "aspirin": "Used for pain and blood thinning.",
    "ibuprofen": "Used for inflammation and pain.",
    "amoxicillin": "Antibiotic used to treat infections."
}

drug_interactions = [
    ("aspirin", "ibuprofen"),
    ("paracetamol", "ibuprofen")
]

if uploaded_file is not None:

    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Prescription", use_column_width=True)

    img = np.array(image)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.medianBlur(gray, 3)
    thresh = cv2.threshold(gray,0,255,cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]

    text = pytesseract.image_to_string(thresh)

    st.write("### Extracted Prescription Text")
    st.write(text)

    detected_meds = []

    st.write("### Detected Medicines")

    for med in medicine_info.keys():
        if med in text.lower():
            detected_meds.append(med)
            st.write("💊", med)
            st.write("Info:", medicine_info[med])

    st.write("### Drug Interaction Check")

    for pair in drug_interactions:
        if pair[0] in detected_meds and pair[1] in detected_meds:
            st.warning(f"⚠️ Interaction Warning between {pair[0]} and {pair[1]}")

    st.success("✔ Scan Completed")