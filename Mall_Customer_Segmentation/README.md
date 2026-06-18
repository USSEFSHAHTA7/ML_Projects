# Mall Customer Segmentation

## Project Description
This project applies unsupervised machine learning techniques, specifically clustering algorithms, to segment mall customers based on their purchasing behavior and demographic information. The goal is to identify distinct customer groups to enable targeted marketing strategies, personalized promotions, and improved customer relationship management. The project involves exploratory data analysis, feature scaling, and the application of algorithms like K-Means clustering.

## Dataset Information
The dataset `Mall_Customers_Dataset.csv` contains information about mall customers, including their Customer ID, Gender, Age, Annual Income (k$), and Spending Score (1-100).

## Features
Key features used for segmentation include:
- **Gender:** Male or Female.
- **Age:** Age of the customer.
- **Annual Income (k$):** Annual income of the customer in thousands of dollars.
- **Spending Score (1-100):** A score assigned by the mall based on customer behavior and spending habits.

## Installation Instructions
1. Clone the repository:
   ```bash
   git clone https://github.com/USSEFSHAHTA7/ML_Projects.git
   cd ML_Projects/Mall_Customer_Segmentation
   ```
2. Install the required Python packages:
   ```bash
   pip install pandas numpy scikit-learn matplotlib seaborn
   ```

## Usage Instructions
1. Open the Jupyter Notebook:
   ```bash
   jupyter notebook "Mall Customer_Notenook.ipynb"
   ```
2. Run all cells in the notebook to execute the data preprocessing, clustering, and visualization steps.

## Results
The project successfully identified distinct customer segments within the mall's customer base. These segments provide valuable insights into different customer profiles, allowing for the development of tailored marketing campaigns and business strategies. Visualizations of the clusters and their characteristics are presented in the Jupyter Notebook.
