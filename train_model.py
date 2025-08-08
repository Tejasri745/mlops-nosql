from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
import joblib
import mlflow
import mlflow.sklearn
from data_loader import fetch_data

# Load and validate data
df = fetch_data()
if df.empty:
    raise Exception("No data found in MongoDB!")

# Prepare features and target
X = df.drop(columns=["monthly_charge", "customer_id"])
y = df["monthly_charge"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Evaluate
score = model.score(X_test, y_test)

# Save locally
joblib.dump(model, "model.pkl")

# Log with MLflow
with mlflow.start_run():
    mlflow.sklearn.log_model(model, name="linear_model")  # updated param
    mlflow.log_metric("r2_score", score)

print(f"✅ Linear Regression model saved. R² Score: {score:.2f}")