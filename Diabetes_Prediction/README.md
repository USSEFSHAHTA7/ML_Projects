# Diabetes Prediction

## Project Description
This project focuses on building a machine learning model to predict the onset of diabetes in patients based on various diagnostic measurements. Early and accurate prediction of diabetes can significantly contribute to timely medical intervention and better health management. The project involves data exploration, feature engineering, and the application of classification algorithms to develop a reliable predictive tool.

## Dataset Information
The dataset used in this project is the Pima Indians Diabetes Database, which contains medical diagnostic information for Pima Indian women. The objective is to predict whether a patient has diabetes based on several independent variables.

## Features
Key features include:
- **Pregnancies:** Number of times pregnant.
- **Glucose:** Plasma glucose concentration a 2 hours in an oral glucose tolerance test.
- **BloodPressure:** Diastolic blood pressure (mm Hg).
- **SkinThickness:** Triceps skin fold thickness (mm).
- **Insulin:** 2-Hour serum insulin (mu U/ml).
- **BMI:** Body mass index (weight in kg/(height in m)^2).
- **DiabetesPedigreeFunction:** Diabetes pedigree function.
- **Age:** Age in years.
- **Outcome:** Class variable (0 or 1) indicating non-diabetic or diabetic.

## Installation Instructions
1. Clone the repository:
   ```bash
   git clone https://github.com/USSEFSHAHTA7/ML_Projects.git
   cd ML_Projects/Diabetes_Prediction
   ```
2. Install the required Python packages:
   ```bash
   pip install pandas numpy scikit-learn matplotlib seaborn
   ```

## Usage Instructions
1. Open the Jupyter Notebook:
   ```bash
   jupyter notebook Diabetes_Notebook.ipynb
   ```
2. Run all cells in the notebook to execute the data preprocessing, model training, and evaluation steps.

## Results
The developed model demonstrates good performance in predicting diabetes, offering a valuable tool for risk assessment. The notebook provides detailed insights into feature importance and model evaluation metrics, highlighting the factors most indicative of diabetes onset.
