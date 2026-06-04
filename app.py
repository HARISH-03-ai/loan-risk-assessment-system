from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

# Load Trained Model
model = joblib.load("models/loan_approval_model.pkl")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    person_income = float(request.form["person_income"])
    loan_amnt = float(request.form["loan_amnt"])

    try:

        data = {
            "person_age": int(request.form["person_age"]),
            "person_gender": request.form["person_gender"],
            "person_education": request.form["person_education"],
            "person_income": person_income,
            "person_emp_exp": int(request.form["person_emp_exp"]),
            "person_home_ownership": request.form["person_home_ownership"],

            "loan_amnt": loan_amnt,
            "loan_intent": request.form["loan_intent"],
            "loan_int_rate": 11.5,
            "loan_percent_income": loan_amnt / person_income,

            "credit_score": int(request.form["credit_score"]),
            "cb_person_cred_hist_length": int(
                request.form["cb_person_cred_hist_length"]
            ),

            "previous_loan_defaults_on_file":
                request.form["previous_loan_defaults_on_file"]
        }

        # Convert to DataFrame
        df = pd.DataFrame([data])

        # Prediction
        prediction = model.predict(df)[0]

        # Result
        if prediction == 1:
            result = "⚠️ High Loan Risk"
        else:
            result = "✅ Low Loan Risk"

        return render_template(
            "index.html",
            prediction_text=result
        )

    except Exception as e:

        return render_template(
            "index.html",
            prediction_text=f"Error: {str(e)}"
        )


if __name__ == "__main__":
    app.run(debug=True)