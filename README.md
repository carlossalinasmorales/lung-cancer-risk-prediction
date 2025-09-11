# 🩺 Predicción de Riesgo de Cáncer de Pulmón

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.27.2-red.svg)](https://streamlit.io)
[![Scikit-learn](https://img.shields.io/badge/Scikit--learn-1.2.2-orange.svg)](https://scikit-learn.org)
[![Pandas](https://img.shields.io/badge/Pandas-1.5.3-green.svg)](https://pandas.pydata.org)
[![NumPy](https://img.shields.io/badge/NumPy-1.23.5-blue.svg)](https://numpy.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Este proyecto utiliza **aprendizaje automático (machine learning)** para predecir la probabilidad de que una persona desarrolle cáncer de pulmón, basándose en factores como edad, género, exposición a agentes de riesgo y antecedentes médicos. Incluye una aplicación interactiva construida con **Streamlit** y un modelo entrenado con **scikit-learn**.

## 📋 Tabla de Contenidos

- [🚀 Demo](#-demo)
- [✨ Características](#-características)
- [🧠 Modelo](#-modelo)
- [📁 Estructura del Proyecto](#-estructura-del-proyecto)
- [⚙️ Instalación](#️-instalación)
- [🔧 Uso](#-uso)
- [📊 Rendimiento del Modelo](#-rendimiento-del-modelo)
- [🤝 Contribuir](#-contribuir)
- [📜 Licencia](#-licencia)
- [⚠️ Disclaimer](#️-disclaimer)

## 🚀 Demo

Puedes ejecutar la aplicación localmente y acceder desde tu navegador:

```bash
streamlit run app.py
```

La aplicación estará disponible en `http://localhost:8501`

## ✨ Características

- **Interfaz intuitiva**: Aplicación web fácil de usar construida con Streamlit
- **Predicción en tiempo real**: Resultados instantáneos basados en los datos ingresados
- **Visualizaciones**: Gráficos informativos sobre la probabilidad de riesgo
- **Modelo robusto**: Random Forest optimizado con validación cruzada
- **Preprocesamiento automático**: Manejo inteligente de variables categóricas y numéricas

## 🧠 Modelo

El modelo fue entrenado con un dataset que contiene características relevantes para evaluar el riesgo de cáncer pulmonar.

### Especificaciones Técnicas

- **Algoritmo**: RandomForestClassifier
- **Preprocesamiento**: OneHotEncoder + ColumnTransformer
- **Balanceo**: SMOTE (durante validación)
- **Optimización**: GridSearchCV (maximizando AUC-ROC)
- **Métrica principal**: ROC-AUC = 0.77

### Variables de Entrada

- Edad
- Género  
- Historial de fumador
- Exposición a contaminación del aire
- Exposición a polvo y químicos
- Antecedentes genéticos
- Enfermedades pulmonares crónicas
- Dieta balanceada
- Obesidad
- Consumo de alcohol
- Tos crónica
- Dificultad para respirar
- Fatiga
- Pérdida de peso
- Dolor en el pecho

## 📁 Estructura del Proyecto

```
lung-cancer-risk-prediction/
│
├── app/
|     └──app.py                          # Interfaz Streamlit
| 
├── src/  
|     └──train_model.py                 # Entrenamiento y guardado del modelo        
│
├── data/
│   └── lung_cancer_dataset.csv     # Dataset original
│
├──|models/
│   └── lung_cancer_model.pkl       # Modelo final entrenado (serializado)
│
├── notebook/
│   └── analisis.ipynb  # Exploración y análisis de datos
│
├── requirements.txt                # Dependencias del proyecto
├── README.md                       # Documentación del proyecto
```

## ⚙️ Instalación

### Prerrequisitos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### Pasos de instalación

1. **Clonar el repositorio**
   ```bash
   git clone https://github.com/tu_usuario/lung-cancer-risk-prediction.git
   cd lung-cancer-risk-prediction
   ```

2. **Crear entorno virtual** (recomendado)
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # Linux/macOS
   source venv/bin/activate
   ```

3. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

## 🔧 Uso

### Ejecutar la aplicación web

```bash
streamlit run app.py
```

### Entrenar el modelo desde cero

```bash
python train_model.py
```

### Usar el modelo programáticamente

```python
import pickle
import pandas as pd

# Cargar el modelo
with open('lung_cancer_model.pkl', 'rb') as file:
    model = pickle.load(file)

# Hacer predicción
data = pd.DataFrame({
    'AGE': [65],
    'GENDER': ['M'],
    'SMOKING': [2],
    # ... más características
})

prediction = model.predict_proba(data)[0][1]
print(f"Probabilidad de riesgo: {prediction:.2%}")
```

## 📊 Rendimiento del Modelo

### Métricas de Evaluación

| Métrica | Valor |
|---------|-------|
| **Accuracy** | 0.74 |
| **ROC-AUC** | 0.77 |
| **Precision (Sí)** | 0.78 |
| **Recall (Sí)** | 0.87 |
| **F1-Score (Sí)** | 0.82 |

### Reporte de Clasificación

```
                precision    recall  f1-score   support

        No         0.62      0.45      0.52      3127
       Sí          0.78      0.87      0.82      6873

    accuracy                           0.74     10000
   macro avg       0.70      0.66      0.67     10000
weighted avg       0.73      0.74      0.73     10000
```

## 🤝 Contribuir

Las contribuciones son bienvenidas. Para contribuir:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

### Reportar problemas

Si encuentras algún bug o tienes sugerencias, por favor abre un [issue](https://github.com/tu_usuario/lung-cancer-risk-prediction/issues).

## 📜 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo [LICENSE](LICENSE) para más detalles.

## ⚠️ Disclaimer

**IMPORTANTE**: Esta aplicación tiene fines exclusivamente educativos y de demostración. **NO debe usarse como herramienta médica real** ni para tomar decisiones de salud. 

- La predicción es estadística y puede no reflejar con precisión diagnósticos clínicos
- Siempre consulta con profesionales médicos calificados para evaluaciones de salud
- Los resultados del modelo no sustituyen el juicio médico profesional
- El dataset utilizado puede no ser representativo de poblaciones específicas

---

**Desarrollado con ❤️ para fines educativos**

Para más información sobre machine learning en salud, visita: [Scikit-learn Documentation](https://scikit-learn.org/stable/)