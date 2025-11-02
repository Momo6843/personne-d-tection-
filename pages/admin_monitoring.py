# pages/admin_monitoring.py
import streamlit as st
import pandas as pd
from auth_config import check_credentials
from model_utils import update_feedback

st.title("🔐 Admin - Person Tracker")

if "admin_logged_in" not in st.session_state:
    st.session_state.admin_logged_in = False

if not st.session_state.admin_logged_in:
    st.subheader("Connexion admin")
    username = st.text_input("Nom d'utilisateur")
    password = st.text_input("Mot de passe", type="password")
    if st.button("Se connecter"):
        if check_credentials(username, password):
            st.session_state.admin_logged_in = True
            st.experimental_rerun()
        else:
            st.error("Identifiants incorrects ❌")
else:
    st.sidebar.success("Connecté ✅")
    if st.sidebar.button("Se déconnecter"):
        st.session_state.admin_logged_in = False
        st.experimental_rerun()

    log_file = "data/logs.csv"
    if st.sidebar.checkbox("Afficher Monitoring"):
        if log_file and pd.read_csv(log_file).shape[0] > 0:
            df = pd.read_csv(log_file)
            st.metric("Nombre d'images traitées", len(df))
            st.metric("Précision validée", f"{(df['feedback']=='correct').mean()*100:.1f}%" if len(df)>0 else "0%")
            st.subheader("📊 Dernières détections")
            for _, row in df.tail(10).iterrows():
                st.image(row["image_path"], caption=f"Détecté: {row['num_people']} personne(s)")
                col1, col2 = st.columns(2)
                with col1:
                    if st.button("✅ Correct", key=f"ok_{row['id']}"):
                        update_feedback(row["id"], "correct")
                        st.success("Feedback enregistré ✅")
                with col2:
                    if st.button("❌ Incorrect", key=f"nok_{row['id']}"):
                        correct_num = st.number_input("Nombre correct :", min_value=0, step=1, key=f"num_{row['id']}")
                        if st.button("Enregistrer", key=f"save_{row['id']}"):
                            update_feedback(row["id"], "incorrect", correct_num_people=int(correct_num))
                            st.success("Feedback enregistré ❌")
        else:
            st.info("Aucune donnée disponible.")
