# Customer Churn Prediction

## Project Description
This project uses Machine Learning to predict whether a telecom customer is likely to leave the service (Churn) or continue using it (No Churn).

The main objective is to identify customers who may leave the company so that suitable customer retention strategies can be implemented.

## Problem Type
Binary Classification

## Dataset
- Total Records: 2,666
- Total Features: 19 initially
- Target Column: Churn
- Churn Classes: True and False

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook
- VS Code
- Joblib

## Machine Learning Models

The following models were implemented:

1. Dummy Classifier – Baseline Model
2. Logistic Regression
3. Random Forest Classifier
4. Tuned Random Forest Classifier using GridSearchCV

## Model Evaluation Metrics

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix
- ROC-AUC
- PR-AUC
- Cross-Validation

## Model Performance

### Random Forest Classifier

- Accuracy: 94.57%
- Churn Precision: 87%
- Churn Recall: 74%
- Churn F1-score: 80%
- ROC-AUC: 88.88%
- PR-AUC: 82.18%

### Hyperparameter Tuning

GridSearchCV was used with 5-fold cross-validation.

Best Parameters:
- n_estimators: 100
- max_depth: None
- min_samples_split: 5

Best Cross-Validation F1-score: 82.92%

## Important Features

The Random Forest model identified the following features as important for predicting customer churn:

1. Customer Service Calls
2. Total Day Charge
3. Total Day Minutes
4. International Plan
5. Total Evening Minutes

These features had the highest influence on the model's predictions. Feature importance indicates model contribution, not necessarily a cause of customer churn.

## How to Run the Project

1. Clone or download this repository.
2. Install the required Python libraries:

```bash
pip install -r requirements.txt
```

3. Open the project in VS Code.
4. Open the Jupyter Notebook:

```text
notebooks/Customer_Churn_Analysis.ipynb
```

5. Run all notebook cells to perform data analysis, train the model, and evaluate predictions.

## Model File

The trained Random Forest model is saved at:

```text
models/customer_churn_model.pkl
```