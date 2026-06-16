# Customer Churn Prediction System Architecture

User

↓

Streamlit UI

(Dashboard | Prediction | Analytics | History)

↓

Validation Layer

↓

Prediction Engine

(Model Utils)

↓

Machine Learning Model

(Random Forest Classifier)

↓

Database Layer

(SQLite)

↓

Analytics Layer

↓

Reports

(CSV + PDF)

↓

Logs

(app.log)

---

Data Flow

1. User enters customer details.
2. Validation checks inputs.
3. Model predicts churn probability.
4. Prediction stored in SQLite database.
5. Dashboard and Analytics read database.
6. User can export CSV and PDF reports.
7. All events are logged into app.log.
