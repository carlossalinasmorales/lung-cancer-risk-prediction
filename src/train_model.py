import pandas as pd
import joblib
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier

# =========================
# 1. Cargar dataset completo
# =========================
df = pd.read_csv("../data/lung_cancer_dataset.csv")
df = df.drop(columns=["patient_id"])
X = df.drop("lung_cancer", axis=1)
y = df["lung_cancer"]

# =========================
# 2. Definir preprocesador
# =========================
categorical_cols = X.select_dtypes(include="object").columns
numeric_cols = X.select_dtypes(exclude="object").columns

preprocessor = ColumnTransformer(
    transformers=[
        ("num", "passthrough", numeric_cols),
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_cols)
    ]
)

# =========================
# 3. Definir modelo final con hiperparámetros ya validados
# =========================
final_pipeline = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(
        n_estimators=500,        
        max_depth=10,             
        min_samples_split=10,
        min_samples_leaf=1,
        max_features="sqrt",
        random_state=42
    ))
])

# =========================
# 4. Entrenar con TODO el dataset
# =========================
final_pipeline.fit(X, y)

# =========================
# 5. Guardar modelo en .pkl
# =========================
joblib.dump(final_pipeline, "../model/lung_cancer_model.pkl", compress=3)
print("💾 Modelo final guardado en './model/lung_cancer_model.pkl'")
