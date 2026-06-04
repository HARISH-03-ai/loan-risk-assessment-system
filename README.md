# 🏦 Loan Risk Assessment System using XGBoost

## 📌 Project Overview

This project predicts the risk associated with a loan applicant using Machine Learning techniques. The goal is to classify applicants into Low Risk and High Risk categories based on demographic, financial, and credit-related information.

The project follows a complete end-to-end Machine Learning workflow including:

* Data Cleaning
* Exploratory Data Analysis (EDA)
* Feature Engineering
* Model Training
* Hyperparameter Tuning
* Model Evaluation
* Flask Deployment

---

## 🚀 Features

* Data Cleaning and Preprocessing
* Exploratory Data Analysis (EDA)
* One-Hot Encoding for Categorical Features
* Feature Scaling using StandardScaler
* Logistic Regression
* Random Forest Classifier
* XGBoost Classifier
* Hyperparameter Tuning using RandomizedSearchCV
* Feature Impact Analysis
* Model Evaluation using:

  * Accuracy
  * Precision
  * Recall
  * F1 Score
  * Confusion Matrix
* Flask Web Application
* Pipeline Serialization using Joblib

---

## 📊 Dataset Information

Dataset Size:

* 45,000 Records
* 13 Input Features

Features:

* person_age
* person_gender
* person_education
* person_income
* person_emp_exp
* person_home_ownership
* loan_amnt
* loan_intent
* loan_int_rate
* loan_percent_income
* credit_score
* cb_person_cred_hist_length
* previous_loan_defaults_on_file

Target Variable:

* loan_status

---

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-Learn
* XGBoost
* Flask
* Joblib

---

## 🔄 Machine Learning Workflow

Dataset Collection

⬇️

Data Cleaning

⬇️

Exploratory Data Analysis (EDA)

⬇️

Feature Engineering

⬇️

Encoding and Scaling

⬇️

Train-Test Split

⬇️

Model Training

⬇️

Model Evaluation

⬇️

Hyperparameter Tuning

⬇️

Feature Impact Analysis

⬇️

Model Saving

⬇️

Flask Deployment

---

## 🤖 Models Compared

### Logistic Regression

* Accuracy: 85.97%
* Precision: 62.74%
* Recall: 91.49%
* F1 Score: 74.44%

### Random Forest Classifier

* Accuracy: 92.91%
* Precision: 89.38%
* Recall: 77.46%
* F1 Score: 82.99%

### XGBoost Classifier

* Accuracy: 93.37%
* Precision: 88.59%
* Recall: 80.75%
* F1 Score: 84.49%

### Tuned XGBoost Classifier

* Accuracy: 93.54%
* Precision: 89.50%
* Recall: 80.55%
* F1 Score: 84.79%

---

## 🏆 Final Model Selection

### Tuned XGBoost Classifier

Final Performance:

* Accuracy: 93.54%
* Precision: 89.50%
* Recall: 80.55%
* F1 Score: 84.79%

Reason for Selection:

* Highest Accuracy
* Highest Precision
* Best Overall F1 Score
* Strong Generalization Performance
* Robust Performance on Imbalanced Data

---

## 📈 Feature Impact Analysis

To better understand model behavior, feature importance experiments were performed.

### Experiment 1

Removed:

* previous_loan_defaults_on_file

Result:

* Accuracy dropped significantly
* F1 Score decreased from 0.848 to 0.790

### Experiment 2

Removed:

* loan_int_rate

Result:

* Accuracy dropped from 93.54% to 90.56%
* F1 Score dropped from 0.848 to 0.775

Conclusion:

Financial history and interest-rate-related features were among the most influential predictors in the dataset.

---

## 📁 Project Structure

```text
Loan_Risk_Assessment/
│
├── app.py
├── README.md
├── requirements.txt
│
├── models/
│   └── loan_approval_model.pkl
│
├── static/
│   ├── css/
│   │   └── style.css
│   │
│   └── assets/
│       └── screenshots
│
├── templates/
│   └── index.html
│
└── notebook/
    └── Loan_Risk_Assessment.ipynb
```

## ▶️ Run Locally

Install Dependencies

```bash
pip install -r requirements.txt
```

Run Flask Application

```bash
python app.py
```

Open Browser

```text
http://127.0.0.1:5000
```

---

## 📷 Application Screenshots

### Home Page

![Home Page](static/assets/home_page.png)

---

## 📌 Future Improvements

* SHAP Explainability
* Model Monitoring
* Cloud Deployment
* Docker Containerization
* CI/CD Pipeline
* Real-Time Credit Scoring APIs

---

## 👨‍💻 Author

**Harish Vishwakarma**

Aspiring Machine Learning Engineer

Passionate about Machine Learning, Data Science, and Building Real-World AI Applications.