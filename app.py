import streamlit as st
import pandas as pd
from pypmml import Model

st.set_page_config(page_title="Heart Arrhythmia", page_icon="❤️")

st.title("سامانه پژوهشی بررسی آریتمی قلبی")
st.warning("این سامانه صرفاً پژوهشی است و ابزار تشخیص پزشکی نیست.")

@st.cache_resource
def load_model():
    return Model.load("arrhythmia_C50.xml")

try:
    model = load_model()
    st.success("مدل C5.0 با موفقیت بارگذاری شد.")
except Exception as e:
    st.error(f"خطای بارگذاری مدل: {e}")
    st.stop()

fields = [
    "lf_hf_ratio", "qt_interval", "t_wave_inversion",
    "p_wave_amplitude", "qrs_duration", "fasting_glucose",
    "bmi", "pr_interval", "sdnn", "st_elevation",
    "smoking_years", "creatinine", "hemoglobin",
    "alt_enzyme", "blood_pressure_sys", "rr_variability",
    "blood_pressure_dia", "heart_rate"
]

st.header("ورود اطلاعات")
values = {}

with st.form("prediction_form"):
    for field in fields:
        values[field] = st.number_input(
            field,
            value=0.0,
            format="%.4f"
        )

    submitted = st.form_submit_button("اجرای مدل C5.0")

if submitted:
    try:
        data = pd.DataFrame([values])
        result = model.predict(data)

        st.subheader("خروجی واقعی مدل")
        st.dataframe(result, use_container_width=True)

    except Exception as e:
        st.error(f"خطا در اجرای پیش‌بینی: {e}")