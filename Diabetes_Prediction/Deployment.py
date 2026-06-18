import pickle
import streamlit as st
import pandas as pd

# تحميل النموذج المحفوظ
filename = r"D:\MY-Githup\ML\Diabetes predicting\diabetes_model.sav"
loaded_model = pickle.load(open(filename, 'rb'))

# عنوان التطبيق
st.title("🩺 Diabetes Prediction Web App")
st.info("This web app predicts whether a person is diabetic or not based on certain health parameters.")

# واجهة المستخدم (في الشريط الجانبي)
st.sidebar.header("🧍‍♀️ User Input Parameters")

Pregnancies = st.text_input("Pregnancies", "0")
Glucose = st.text_input("Glucose", "0")
BloodPressure = st.text_input("Blood Pressure", "0")
SkinThickness = st.text_input("Skin Thickness", "0")
BMI = st.text_input("BMI", "0")
DiabetesPedigreeFunction = st.text_input("Diabetes Pedigree Function", "0")
Age = st.text_input("Age", "0")

# إنشاء DataFrame بالمدخلات
input_data = pd.DataFrame({
    "Pregnancies": [float(Pregnancies)],
    "Glucose": [float(Glucose)],
    "BloodPressure": [float(BloodPressure)],
    "SkinThickness": [float(SkinThickness)],
    "BMI": [float(BMI)],
    "DiabetesPedigreeFunction": [float(DiabetesPedigreeFunction)],
    "Age": [float(Age)]
})

# زر التنبؤ والنتيجة في الشريط الجانبي
st.sidebar.markdown("---")
st.sidebar.subheader("📊 Prediction Result")

if st.sidebar.button("Predict"):
    prediction = loaded_model.predict(input_data)
    if prediction[0] == 1:
        st.sidebar.error("❌ The person is **diabetic** 😟")
        
    else:
        st.sidebar.success("✅ The person is **not diabetic** 😄")

