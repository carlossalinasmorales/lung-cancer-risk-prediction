PulmoRisk: A Machine Learning Approach to Lung Cancer Prediction

Numéricas:

patient_id → identificador único (se elimina en el análisis).

age → edad (18–100).

pack_years → exposición tabáquica (años fumando × cajetillas por día).

Categóricas:

gender → sexo del paciente.

radon_exposure → exposición a gas radón (Low/Medium/High).

asbestos_exposure → exposición al asbesto (Yes/No).

secondhand_smoke_exposure → humo de segunda mano (Yes/No).

copd_diagnosis → diagnóstico de Enfermedad pulmonar obstructiva crónica (EPOC) (Yes/No).

alcohol_consumption → consumo de alcohol (Low/Medium/High).

family_history → antecedentes familiares de cáncer (Yes/No).

Variable objetivo:

lung_cancer → presencia de cáncer de pulmón (Yes/No, desbalanceado ~25% Yes).