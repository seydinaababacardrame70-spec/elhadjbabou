import streamlit as st

st.set_page_config(
    page_title="Portfolio - El hadj",
    layout="wide"
)

st.sidebar.title("👤 E.B Niasse")
st.sidebar.write("- Etudiant 2ème année BTS Géomatique")
st.sidebar.write("- Département Géomatique - CEDT G15")
st.sidebar.markdown("---")
st.sidebar.info("""
📍 Dakar, Sénégal

📧 elzilyricalniass1999@icloud.com  
""")

st.sidebar.markdown("---")
page = st.sidebar.radio("Navigation", ["Accueil", "Formation", "Compétences", "Expérience"])


if page == "Accueil":
    
    st.title("EL HADJ BABOU NIASSE")
    st.subheader("À propos de moi")
    st.write("""
Je suis géomaticien basé à Dakar, passionné par l’analyse spatiale, la cartographie numérique 
et les technologies de modélisation du territoire. 

Je m’intéresse particulièrement :
- à la gestion des données géospatiales au Sénégal
- aux solutions numériques adaptées aux collectivités locales
- à l'implantation d'ouvrages avec les outils modernes
""")  # ← FERMETURE AJOUTÉE ICI


elif page == "Formation":
    st.title("🎓 Formation")
    st.write("""
- BTS Géomatique (2024-2026)
- BAC (2021)
""")


elif page == "Compétences":
    st.title("🛠 Compétences")

    st.subheader("SIG")
    st.progress(80)
    st.write("ArcMap, QGIS")

    st.subheader("Topographie")
    st.progress(75)
    st.write("GPS, Station totale, V8 MicroStation")

    st.subheader("Photogrammétrie")
    st.progress(70)
    st.write("Agisoft Metashape")

    st.subheader("Programmation")
    st.progress(65)
    st.write("Python, Streamlit")


elif page == "Expérience":
    st.title("🏢 Expérience")

    st.write("""
- Stage Diarno, entreprise BTP (Août-Septembre 2025)
- Opérateur topographe, CDE (2021-2023)
""")