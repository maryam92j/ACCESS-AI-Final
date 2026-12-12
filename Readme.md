ACCESS AI

Intelligent Login Anomaly Detection System

Project Description

ACCESS AI is a cybersecurity educational project designed to analyze login activity, detect unusual login behavior, and classify login attempts according to their risk level.

The system combines rule-based risk classification with a machine learning anomaly detection model.

Main Features

* Login activity dashboard.
* Login risk classification (Low, Medium, High).
* Machine learning anomaly detection using Isolation Forest.
* SQLite database integration.
* Login activity recording.
* Security alerts for suspicious login behavior.
* Data visualization.

Technologies Used

* Python
* Streamlit
* SQLite
* Pandas
* Altair
* Scikit-learn

Database

The system uses SQLite to store:

* Users
* Login attempts
* Security alerts

How to Run the Project

1. Download or clone the project repository.
2. Open the project folder in Visual Studio Code.
3. Install the required packages:

py -m pip install -r requirements.txt

4. Run the application:

py -m streamlit run app.py

5. Open the local address displayed in the terminal.

Machine Learning

The project uses the Isolation Forest algorithm to identify potentially unusual login behavior based on login activity indicators.

The model is part of an educational prototype and uses simulated data.

Project Status

The project includes the main interface, database integration, risk classification, anomaly detection, and security alert functionality.

Final testing and documentation are part of the project completion process.

Note

This is an educational cybersecurity prototype and is not intended for production security monitoring.