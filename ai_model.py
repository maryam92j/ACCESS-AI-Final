import numpy as np
from sklearn.ensemble import IsolationForest

# Generate simulated normal login data
np.random.seed(42)

training_data = np.column_stack((
    np.random.randint(0, 3, 500),
    np.random.randint(7, 23, 500)
))

# Train AI model
model = IsolationForest(
    contamination=0.08,
    random_state=42
)

model.fit(training_data)


def detect_anomaly(failed_attempts, login_hour):
    data = np.array([[failed_attempts, login_hour]])

    prediction = model.predict(data)
    score = model.decision_function(data)

    if prediction[0] == -1:
        return "High", float(score[0])

    return "Low", float(score[0])