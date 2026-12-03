# Customer Churn Prediction Using Machine Learning

## 1. Introduction

Customer churn refers to a situation where customers stop using a company's products or services.

In the telecom industry, customer churn can cause financial losses and reduce customer loyalty.

This project uses Machine Learning techniques to predict whether a telecom customer is likely to leave the service or continue using it.

The main goal is to identify potential churn customers and help the company take suitable retention actions.

## 2. Problem Statement

To develop a Machine Learning classification model that predicts customer churn based on customer information, service usage, and subscription details.
## 3. Dataset Description

The dataset contains telecom customer information used to predict customer churn.

### Dataset Details

- Total Records: 2,666
- Total Columns: 20
- Input Features: 19
- Target Variable: Churn
- Problem Type: Binary Classification

### Target Distribution

- Customers who did not churn (False): 2,278 (85.45%)
- Customers who churned (True): 388 (14.55%)

### Data Quality

- Missing Values: 0
- Duplicate Records: 0

The dataset contains numerical and categorical features such as customer service calls, daily usage, international plan, and voicemail plan.

## 4. Data Preprocessing

The following preprocessing steps were performed before training the Machine Learning models:

1. Separated the input features (X) and target variable (y).
2. Removed State and Area code columns from the input features.
3. Identified numerical and categorical columns.
4. Split the dataset into training and testing sets.
5. Used stratified sampling to maintain the same churn distribution in both sets.
6. Applied StandardScaler to numerical features.
7. Applied OneHotEncoder to categorical features.
8. Used a ColumnTransformer and Pipeline to organize preprocessing and model training.

The dataset was divided into:
- Training Data: 80%
- Testing Data: 20%

Random State: 42

## 5. Exploratory Data Analysis (EDA)

Exploratory Data Analysis was performed to understand customer behaviour and identify patterns related to churn.

The following analyses and visualizations were performed:

1. Overall customer churn distribution.
2. Churn based on International Plan.
3. Churn based on Voice Mail Plan.
4. Churn based on Customer Service Calls.
5. Comparison of day, evening, night, and international usage.
6. Churn analysis across different states.
7. Churn distribution based on Area Code.

### Key Observations

- The dataset is imbalanced, with approximately 14.55% churned customers.
- Customer service calls are an important feature for identifying churn patterns.
- International Plan and customer usage patterns show differences between churned and non-churned customers.

EDA helped us understand the dataset and select suitable Machine Learning techniques.

## 6. Model Building

Four Machine Learning approaches were used in this project.

### 1. Dummy Classifier
Used as a baseline model to compare the performance of other classifiers.

### 2. Logistic Regression
A classification algorithm used to predict the probability of customer churn.

### 3. Random Forest Classifier
An ensemble learning algorithm that combines multiple decision trees to improve prediction performance.

### 4. Tuned Random Forest
GridSearchCV with 5-fold cross-validation was used to find suitable hyperparameters for the Random Forest model.

### Best Parameters

- n_estimators: 100
- max_depth: None
- min_samples_split: 5

The models were trained using the training dataset and evaluated on the test dataset.

## 7. Model Evaluation

The models were evaluated using the following performance metrics:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix
- ROC-AUC
- PR-AUC

### Random Forest Results

| Metric | Score |
|---|---:|
| Accuracy | 94.57% |
| Churn Precision | 87% |
| Churn Recall | 74% |
| Churn F1-score | 80% |
| ROC-AUC | 88.88% |
| PR-AUC | 82.18% |

### Cross-Validation

The Random Forest model achieved an average F1-score of 82.53% using 5-fold cross-validation.

### Tuned Random Forest

After hyperparameter tuning, the best cross-validation F1-score was 82.92%.

The results show that Random Forest performed well in identifying customers likely to churn.

## 8. Classification Threshold Analysis

The Random Forest model was evaluated using different classification thresholds.

The following thresholds were tested:

| Threshold | Precision | Recall | F1-score |
|---|---:|---:|---:|
| 0.3 | 61.62% | 78.21% | 68.93% |
| 0.4 | 73.17% | 76.92% | 75.00% |
| 0.5 | 86.57% | 74.36% | 80.00% |
| 0.6 | 96.67% | 74.36% | 84.06% |

A lower threshold can identify more potential churn customers but may also generate more false alarms.

A higher threshold can reduce false alarms but may miss some customers who are likely to churn.

The appropriate threshold should be selected based on the business cost of missed churn customers versus unnecessary retention offers.

## 9. Feature Importance

Feature importance was extracted from the trained Random Forest model to identify the most influential features in its predictions.

The top important features were:

1. Customer Service Calls
2. Total Day Charge
3. Total Day Minutes
4. International Plan
5. Total Evening Minutes

### Observation

Customer Service Calls had the highest feature importance, followed by Total Day Charge and Total Day Minutes.

These features help the model identify patterns associated with customer churn.

Feature importance indicates the model's reliance on a feature and does not prove that the feature directly causes churn.

## 10. Business Recommendations

Based on the model results and data analysis, the following actions are recommended:

1. **Improve Customer Support:** Identify customers making repeated customer service calls and provide faster, better support.

2. **Personalized Retention Offers:** Provide suitable discounts or customized plans to customers identified as high churn risk.

3. **Review Pricing and Usage:** Analyze high daily charges and usage patterns to identify customers who may benefit from alternative plans.

These strategies can help improve customer satisfaction and reduce customer churn.

## 11. Conclusion

This project successfully developed a Machine Learning solution for predicting telecom customer churn.

Different classification approaches were implemented and evaluated. The Random Forest model achieved an accuracy of 94.57% and a churn F1-score of 80%.

The analysis identified important customer behaviour patterns and features associated with churn.

The model can help telecom companies identify customers who may leave their services and take suitable retention actions.

## 12. Future Scope

- Deploy the model as a web application.
- Integrate real-time customer data.
- Explore advanced models such as XGBoost.
- Monitor model performance and retrain periodically.
- Provide personalized retention recommendations.