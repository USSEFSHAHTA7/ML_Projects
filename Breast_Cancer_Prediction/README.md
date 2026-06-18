# Breast Cancer Prediction

## Project Description
This project focuses on developing a machine learning model to predict the presence of breast cancer. Utilizing diagnostic measurements, the model aims to assist in early detection, which is crucial for effective treatment and improved patient outcomes. The project involves comprehensive data preprocessing, feature selection, and the application of various classification algorithms to build a robust predictive system.

## Dataset Information
The dataset used in this project contains features computed from a digitized image of a fine needle aspirate (FNA) of a breast mass. These features describe characteristics of the cell nuclei present in the image. The target variable indicates whether the mass is benign or malignant.

## Features
Key features include:
- **Radius (mean, standard error, worst):** Distances from center to points on the perimeter.
- **Texture (mean, standard error, worst):** Standard deviation of gray-scale values.
- **Perimeter (mean, standard error, worst):** Perimeter of the tumor.
- **Area (mean, standard error, worst):** Area of the tumor.
- **Smoothness (mean, standard error, worst):** Local variation in radius lengths.
- **Compactness (mean, standard error, worst):** Perimeter^2 / area - 1.0.
- **Concavity (mean, standard error, worst):** Severity of concave portions of the contour.
- **Concave points (mean, standard error, worst):** Number of concave portions of the contour.
- **Symmetry (mean, standard error, worst):** Symmetry of the tumor.
- **Fractal dimension (mean, standard error, worst):** "Coastline approximation" - 1.

## Installation Instructions
1. Clone the repository:
   ```bash
   git clone https://github.com/USSEFSHAHTA7/ML_Projects.git
   cd ML_Projects/Breast_Cancer_Prediction
   ```
2. Install the required Python packages:
   ```bash
   pip install pandas numpy scikit-learn matplotlib seaborn
   ```

## Usage Instructions
1. Open the Jupyter Notebook:
   ```bash
   jupyter notebook BreastCancer_Notebook.ipynb
   ```
2. Run all cells in the notebook to execute the data preprocessing, model training, and evaluation steps.

## Results
The model achieved a high accuracy in classifying breast cancer, demonstrating its potential as a valuable tool for medical diagnosis. Detailed performance metrics, including precision, recall, and F1-score, are available within the Jupyter Notebook.
