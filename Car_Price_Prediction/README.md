# Car Price Prediction

## Project Description
This project aims to develop a machine learning model capable of accurately predicting the selling price of used cars. By leveraging various car attributes such as brand, model, year of manufacture, mileage, and fuel type, the project explores different regression algorithms to identify the most effective approach for price estimation. The insights gained can be beneficial for both buyers and sellers in the automotive market.

## Dataset Information
The dataset comprises information about various used cars, including their specifications and selling prices. Key attributes include:
- **Car Name:** Brand and model of the car.
- **Year:** Manufacturing year.
- **Selling Price:** The price at which the car was sold.
- **Present Price:** The current showroom price of the car.
- **Driven Kms:** Total kilometers driven.
- **Fuel Type:** Type of fuel used (Petrol, Diesel, CNG).
- **Selling Type:** Individual or Dealer.
- **Transmission:** Manual or Automatic.
- **Owner:** Number of previous owners.

## Features
Key features used for prediction include:
- **Year of manufacture**
- **Kilometers driven**
- **Fuel type**
- **Transmission type**
- **Number of owners**
- **Present price (as a proxy for car segment/luxury)**

## Installation Instructions
1. Clone the repository:
   ```bash
   git clone https://github.com/USSEFSHAHTA7/ML_Projects.git
   cd ML_Projects/Car_Price_Prediction
   ```
2. Install the required Python packages:
   ```bash
   pip install pandas numpy scikit-learn matplotlib seaborn
   ```

## Usage Instructions
1. Open the Jupyter Notebook:
   ```bash
   jupyter notebook "Car Price_Notebook.ipynb"
   ```
2. Run all cells in the notebook to execute the data preprocessing, model training, and evaluation steps.

## Results
The project successfully developed a regression model that predicts car prices with reasonable accuracy. The analysis also provides insights into the most influential factors affecting car valuation, such as the present price, year of manufacture, and kilometers driven. Detailed performance metrics and visualizations are available in the Jupyter Notebook.
