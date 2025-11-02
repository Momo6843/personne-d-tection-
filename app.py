# app.py
import streamlit as st
import tempfile
from PIL import Image
from model_utils import detect_people

st.set_page_config(page_title="Person Tracker", page_icon="🧍")

st.title("🧍 Détection & suivi de personnes")

mode = st.radio("Méthode :", ["📁 Upload", "📷 Webcam"])
img_path = None

if mode == "📁 Upload":
    file = st.file_uploader("Upload une image", type=["jpg", "jpeg", "png"])
    if file:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp:
            tmp.write(file.read())
            img_path = tmp.name

elif mode == "📷 Webcam":
    img_file = st.camera_input("Prends une photo")
    if img_file:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp:
            tmp.write(img_file.read())
            img_path = tmp.name

if img_path:
    st.write("⏳ Détection en cours...")
    processed_path, num_people, log_id = detect_people(img_path)
    st.success(f"✅ Détection terminée — {num_people} personne(s) trouvée(s)")

    st.image(processed_path, caption=f"{num_people} personne(s) détectée(s)", use_column_width=True)
