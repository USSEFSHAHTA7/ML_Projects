# Titanic Survival Prediction

## Project Description
This classic machine learning project aims to predict the survival of passengers on the Titanic. Using a dataset containing various passenger attributes, the project explores data preprocessing, feature engineering, and the application of classification algorithms to determine the likelihood of survival. It serves as an excellent introduction to fundamental machine learning concepts and workflows.

## Dataset Information
The dataset contains information about passengers on the Titanic, including:
- **PassengerId:** Unique identifier for each passenger.
- **Survived:** Survival status (0 = No, 1 = Yes).
- **Pclass:** Passenger class (1 = 1st, 2 = 2nd, 3 = 3rd).
- **Name:** Passenger's name.
- **Sex:** Gender of the passenger.
- **Age:** Age of the passenger.
- **SibSp:** Number of siblings/spouses aboard the Titanic.
- **Parch:** Number of parents/children aboard the Titanic.
- **Ticket:** Ticket number.
- **Fare:** Passenger fare.
- **Cabin:** Cabin number.
- **Embarked:** Port of embarkation (C = Cherbourg, Q = Queenstown, S = Southampton).

## Features
Key features used for prediction include:
- **Pclass:** Passenger class (proxy for socio-economic status).
- **Sex:** Gender (a significant factor in survival rates).
- **Age:** Age of the passenger.
- **SibSp & Parch:** Family size (indicating whether traveling alone or with family).
- **Fare:** Ticket fare.
- **Embarked:** Port of embarkation.

## Installation Instructions
1. Clone the repository:
   ```bash
   git clone https://github.com/USSEFSHAHTA7/ML_Projects.git
   cd ML_Projects/Titanic_Survival_Prediction
   ```
2. Install the required Python packages:
   ```bash
   pip install pandas numpy scikit-learn matplotlib seaborn
   ```

## Usage Instructions
1. Open the Jupyter Notebook:
   ```bash
   jupyter notebook Titanic_Notebook.ipynb
   ```
2. Run all cells in the notebook to execute the data preprocessing, model training, and evaluation steps.

## Results
The project successfully builds a classification model that predicts Titanic survival with good accuracy. The analysis highlights the most influential factors affecting survival, such as gender and passenger class. Detailed performance metrics and visualizations are provided within the Jupyter Notebook, offering a clear understanding of the model's effectiveness.
