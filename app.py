from pathlib import Path
import pandas as pd
import streamlit as st
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

st.set_page_config(page_title='Student Performance Predictor', page_icon='🎓')
st.title('🎓 Student Performance Predictor')
st.caption('Educational demo trained on synthetic student data.')
data = pd.read_csv(Path(__file__).parent / 'students.csv')
features = ['study_hours', 'attendance', 'previous_marks']
X_train, X_test, y_train, y_test = train_test_split(data[features], data['final_marks'], test_size=0.2, random_state=42)
model = LinearRegression().fit(X_train, y_train)
hours = st.number_input('Daily study hours', 0.0, 12.0, 5.0, 0.5)
attendance = st.number_input('Attendance (%)', 0.0, 100.0, 85.0)
previous = st.number_input('Previous exam marks (out of 100)', 0.0, 100.0, 75.0)
inputs = pd.DataFrame([[hours, attendance, previous]], columns=features)
score = round(max(0, min(100, float(model.predict(inputs)[0]))), 2)
st.metric('Predicted marks / 100', f'{score:.2f}')
st.subheader('Compare with actual exam marks')
if st.checkbox('I have my actual exam marks'):
    actual = st.number_input('Actual exam marks (out of 100)', 0.0, 100.0, 80.0)
    difference = round(actual - score, 2)
    left, right = st.columns(2)
    left.metric('Actual marks', f'{actual:.2f}')
    right.metric('Absolute difference', f'{abs(difference):.2f}')
    if difference > 0:
        st.success(f'Actual marks are {difference:.2f} higher than predicted.')
    elif difference < 0:
        st.warning(f'Actual marks are {abs(difference):.2f} lower than predicted.')
    else:
        st.success('Actual and predicted marks match.')
    st.bar_chart(pd.DataFrame({'Marks': [score, actual]}, index=['Predicted', 'Actual']))
else:
    st.caption('Enable the checkbox to enter actual marks and compare.')
st.info('Predictions use synthetic data and are not guaranteed exam results. Actual marks are used only for comparison, not prediction.')
with st.expander('Model performance and dataset'):
    predictions = model.predict(X_test)
    st.write(f'Mean absolute error: {mean_absolute_error(y_test, predictions):.2f}')
    st.write(f'R² score: {r2_score(y_test, predictions):.3f}')
    st.scatter_chart(data, x='study_hours', y='final_marks')
    st.dataframe(data)
