# Student Performance Prediction
A beginner-friendly Python, Linear Regression and Streamlit project.

## Windows setup (VS Code terminal)
1. Extract the ZIP and open the student_performance folder in VS Code.
2. Install Python 3.11 or 3.12 if needed.
3. Run `python -m venv .venv`.
4. Run `.venv\Scripts\python.exe -m pip install -r requirements.txt`.
5. Run `.venv\Scripts\python.exe -m streamlit run app.py`.
6. Open http://localhost:8501 if the browser does not open automatically.
7. Enter study hours, attendance and previous marks, then click Predict marks.

## How it works
The CSV contains 300 synthetic records. The app splits data into 80% training and 20% testing, trains a Linear Regression model, and reports MAE and R² on the test set. Predictions are limited to 0–100. The model is retrained when the app runs. The dataset is simulated and results do not establish real-world accuracy.

## Files
- app.py: model and web interface
- students.csv: synthetic dataset
- generate_data.py: reproducible dataset generator
- requirements.txt: dependencies

## Interview explanation
I built a student marks prediction demo using Python and Linear Regression. I used study hours, attendance and previous marks as features, split the dataset into training and testing sets, evaluated the model using MAE and R², and created a Streamlit interface. The training data is synthetic, so this is a learning project rather than a validated real-world predictor.
