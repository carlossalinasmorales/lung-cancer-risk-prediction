import streamlit as st
import pandas as pd
import joblib

# =========================
# 1. Cargar modelo entrenado
# =========================
model = joblib.load("./models/lung_cancer_model.pkl")

# =========================
# 2. Título y descripción
# =========================
st.set_page_config(page_title="Predicción de Cáncer Pulmonar", page_icon="🩺")

st.title("🩺 Predicción de Riesgo de Cáncer de Pulmón")
st.markdown("""
Este modelo utiliza información clínica y de exposición a riesgos 
para **estimar la probabilidad de cáncer de pulmón** en un paciente.  

⚠️ **Importante:** Esta herramienta es un modelo de *machine learning* 
entrenado con datos históricos.  
**No reemplaza un diagnóstico médico profesional.**  
La predicción no es 100% certera.
""")

# =========================
# 5. Métricas del modelo
# =========================
st.subheader("📈 Rendimiento del modelo")
st.markdown("""
Estas métricas provienen de un **conjunto de prueba independiente** 
(10.000 pacientes) y reflejan el desempeño promedio del modelo:

- **Accuracy:** 74%  
- **ROC-AUC:** 0.77  
- **Recall (Cáncer):** 87%  
- **Recall (No Cáncer):** 45%  
""")

# =========================
# 3. Inputs del usuario
# =========================
st.subheader("📋 Datos del paciente")

age = st.slider("Edad", 18, 100, 40)
pack_years = st.slider("Pack Years (años fumando * paquetes/día)", 0, 100, 10)
gender = st.selectbox("Género", ["Male", "Female"])
asbestos = st.selectbox("Exposición a asbesto", ["Yes", "No"])
radon = st.selectbox("Exposición a radón", ["Low", "Medium", "High"])
secondhand = st.selectbox("Humo de segunda mano", ["Yes", "No"])
copd = st.selectbox("EPOC (diagnóstico)", ["Yes", "No"])
alcohol = st.selectbox("Consumo de alcohol", ["Low", "Medium", "High"])
family = st.selectbox("Antecedentes familiares", ["Yes", "No"])

# =========================
# 4. Predicción
# =========================
if st.button("🔎 Predecir"):
    input_data = pd.DataFrame(
        [[age, pack_years, gender, asbestos, radon, secondhand, copd, alcohol, family]],
        columns=[
            "age", "pack_years", "gender", "asbestos_exposure", "radon_exposure",
            "secondhand_smoke_exposure", "copd_diagnosis", "alcohol_consumption", "family_history"
        ]
    )

    # pred = model.predict(input_data)[0]
    prob = model.predict_proba(input_data)[0][1]

    st.subheader("📊 Resultado de la predicción")
    # st.write(f"**Diagnóstico estimado:** {'🟥 Cáncer' if pred == 'Yes' else '🟩 No Cáncer'}")
    st.write(f"**Probabilidad estimada:** {prob:.2%}")


