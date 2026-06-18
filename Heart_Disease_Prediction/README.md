# Heart Disease Prediction

## Project Description
This project aims to develop a machine learning model to predict the presence of heart disease in patients. Early detection of heart disease is vital for timely medical intervention and improving patient outcomes. The project involves analyzing various clinical parameters, performing data preprocessing, feature selection, and applying classification algorithms to build an accurate predictive model.

## Dataset Information
The dataset `Heart_Dataset.csv` contains various medical attributes and a target variable indicating the presence or absence of heart disease. Common attributes include age, sex, chest pain type, resting blood pressure, cholesterol levels, fasting blood sugar, resting electrocardiographic results, maximum heart rate achieved, exercise-induced angina, oldpeak (ST depression induced by exercise relative to rest), slope of the peak exercise ST segment, number of major vessels colored by fluoroscopy, and thal (a blood disorder).

## Features
Key features used for prediction include:
- **Age:** Age of the patient.
- **Sex:** Gender of the patient.
- **Chest Pain Type (cp):** Type of chest pain experienced.
- **Resting Blood Pressure (trestbps):** Resting blood pressure.
- **Cholesterol (chol):** Serum cholesterol in mg/dl.
- **Fasting Blood Sugar (fbs):** Fasting blood sugar > 120 mg/dl.
- **Resting Electrocardiographic Results (restecg):** Electrocardiogram results.
- **Maximum Heart Rate Achieved (thalach):** Maximum heart rate achieved.
- **Exercise Induced Angina (exang):** Exercise induced angina.
- **Oldpeak (ST depression):** ST depression induced by exercise relative to rest.
- **Slope (slope):** The slope of the peak exercise ST segment.
- **Major Vessels (ca):** Number of major vessels (0-3) colored by fluoroscopy.
- **Thal (thal):** Thalassemia (a blood disorder).

## Installation Instructions
1. Clone the repository:
   ```bash
   git clone https://github.com/USSEFSHAHTA7/ML_Projects.git
   cd ML_Projects/Heart_Disease_Prediction
   ```
2. Install the required Python packages:
   ```bash
   pip install pandas numpy scikit-learn matplotlib seaborn
   ```

## Usage Instructions
1. Open the Jupyter Notebook:
   ```bash
   jupyter notebook Heart_Notebook.ipynb
   ```
2. Run all cells in the notebook to execute the data preprocessing, model training, and evaluation steps.

## Results
The developed model demonstrates promising results in predicting heart disease, providing a valuable tool for risk assessment and early diagnosis. The notebook includes detailed analysis of feature importance, model performance metrics, and visualizations to support the findings.
