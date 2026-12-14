from pathlib import Path

import matplotlib.pyplot as plt
import joblib
import numpy as np
import pandas as pd
import seaborn as sns
import streamlit as st
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data.csv"
MODEL_PATH = BASE_DIR / "model-1.joblib"

CATEGORICAL_FEATURES = [
    "Marital_status",
    "Application_mode",
    "Application_order",
    "Course",
    "Daytime_evening_attendance",
    "Previous_qualification",
    "Nacionality",
    "Mothers_qualification",
    "Fathers_qualification",
    "Mothers_occupation",
    "Fathers_occupation",
    "Displaced",
    "Educational_special_needs",
    "Debtor",
    "Tuition_fees_up_to_date",
    "Gender",
    "Scholarship_holder",
    "International",
    "Curricular_units_1st_sem_credited",
    "Curricular_units_1st_sem_enrolled",
    "Curricular_units_1st_sem_evaluations",
    "Curricular_units_1st_sem_approved",
    "Curricular_units_1st_sem_without_evaluations",
    "Curricular_units_2nd_sem_credited",
    "Curricular_units_2nd_sem_enrolled",
    "Curricular_units_2nd_sem_evaluations",
    "Curricular_units_2nd_sem_approved",
    "Curricular_units_2nd_sem_without_evaluations",
    "Unemployment_rate",
    "Inflation_rate",
    "GDP",
    "Age_at_enrollment",
]

USER_FEATURES = [
    "Curricular_units_2nd_sem_approved",
    "Curricular_units_2nd_sem_grade",
    "Curricular_units_1st_sem_approved",
    "Curricular_units_1st_sem_grade",
    "Tuition_fees_up_to_date",
    "Scholarship_holder",
    "Age_at_enrollment",
    "Admission_grade",
    "Displaced",
    "Debtor",
]

NUMERICAL_FEATURES = [
    "Previous_qualification_grade",
    "Admission_grade",
    "Curricular_units_1st_sem_grade",
    "Curricular_units_2nd_sem_grade",
]

ALL_FEATURES = NUMERICAL_FEATURES + CATEGORICAL_FEATURES

sns.set_theme(style="whitegrid")
plt.rcParams["font.sans-serif"] = "DejaVu Sans"


@st.cache_resource
def load_model_and_preprocessor():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Model-1 tidak ditemukan di: {MODEL_PATH}")
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset tidak ditemukan di: {DATA_PATH}")

    df = pd.read_csv(DATA_PATH, sep=";")
    df = df.drop(columns=["Status"])

    missing_columns = set(ALL_FEATURES) - set(df.columns)
    if missing_columns:
        raise ValueError(f"Kolom dataset tidak lengkap: {sorted(missing_columns)}")

    df = df[ALL_FEATURES]
    for column in CATEGORICAL_FEATURES:
        df[column] = df[column].astype("category")

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", StandardScaler(), NUMERICAL_FEATURES),
            ("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL_FEATURES),
        ]
    )
    preprocessor.fit(df)

    model = joblib.load(MODEL_PATH)
    feature_names = preprocessor.get_feature_names_out()
    if model.n_features_in_ != len(feature_names):
        raise ValueError(
            "Jumlah fitur model-1 tidak sesuai dengan preprocessing dataset "
            f"({model.n_features_in_} != {len(feature_names)})."
        )

    defaults = {}
    for column in NUMERICAL_FEATURES:
        defaults[column] = float(df[column].median())
    for column in CATEGORICAL_FEATURES:
        defaults[column] = df[column].mode().iloc[0]

    return model, preprocessor, feature_names, defaults


st.set_page_config(page_title="Sistem Deteksi Dini Dropout Mahasiswa", page_icon="🎓", layout="wide")

st.title("🎓 Prototype Sistem Deteksi Dini Dropout Mahasiswa")
st.subheader("Jaya Jaya Institut - Solusi Berbasis Data Science & Machine Learning")
st.markdown(
    """
Aplikasi prototype ini dirancang untuk membantu pihak akademik **Jaya Jaya Institut** mendeteksi risiko *dropout* mahasiswa secara dini.
Dengan mengidentifikasi mahasiswa berisiko tinggi lebih awal, pihak institut dapat memberikan intervensi bimbingan akademik dan bantuan finansial yang tepat sasaran.
"""
)

st.divider()

try:
    model, preprocessor, feature_names, defaults = load_model_and_preprocessor()
except Exception as e:
    st.error(f"Gagal memuat model-1 atau dataset. Detail: {e}")
    st.stop()

st.sidebar.header("📋 Input Parameter Mahasiswa")


def user_input_features():
    st.sidebar.subheader("Prestasi Akademik Semester 2")
    c_2nd_approved = st.sidebar.slider("Mata Kuliah Disetujui (Sem 2)", 0, 20, 5)
    c_2nd_grade = st.sidebar.number_input("Rata-rata Nilai (Sem 2) [0-20]", min_value=0.0, max_value=20.0, value=12.0, step=0.1)

    st.sidebar.subheader("Prestasi Akademik Semester 1")
    c_1st_approved = st.sidebar.slider("Mata Kuliah Disetujui (Sem 1)", 0, 20, 5)
    c_1st_grade = st.sidebar.number_input("Rata-rata Nilai (Sem 1) [0-20]", min_value=0.0, max_value=20.0, value=12.0, step=0.1)

    st.sidebar.subheader("Status Keuangan & Beasiswa")
    tuition_fees = st.sidebar.selectbox(
        "Pembayaran Uang Kuliah Lancar?",
        (1, 0),
        format_func=lambda x: "Ya" if x == 1 else "Tidak",
    )
    debtor = st.sidebar.selectbox(
        "Memiliki Menunggak Pembayaran (Debtor)?",
        (0, 1),
        format_func=lambda x: "Ya" if x == 1 else "Tidak",
    )
    scholarship = st.sidebar.selectbox(
        "Penerima Beasiswa?",
        (0, 1),
        format_func=lambda x: "Ya" if x == 1 else "Tidak",
    )

    st.sidebar.subheader("Demografi & Masuk")
    age = st.sidebar.slider("Usia saat Mendaftar", 17, 70, 20)
    admission_grade = st.sidebar.number_input("Nilai Masuk (Admission Grade) [0-200]", min_value=0.0, max_value=200.0, value=125.0, step=1.0)
    displaced = st.sidebar.selectbox(
        "Mahasiswa Pendatang (Displaced)?",
        (1, 0),
        format_func=lambda x: "Ya" if x == 1 else "Tidak",
    )

    data = {
        "Curricular_units_2nd_sem_approved": c_2nd_approved,
        "Curricular_units_2nd_sem_grade": c_2nd_grade,
        "Curricular_units_1st_sem_approved": c_1st_approved,
        "Curricular_units_1st_sem_grade": c_1st_grade,
        "Tuition_fees_up_to_date": tuition_fees,
        "Scholarship_holder": scholarship,
        "Age_at_enrollment": age,
        "Admission_grade": admission_grade,
        "Displaced": displaced,
        "Debtor": debtor,
    }
    return data


input_values = user_input_features()
full_input = defaults.copy()
full_input.update(input_values)
input_df = pd.DataFrame([full_input], columns=ALL_FEATURES)

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📊 Data Input Mahasiswa")
    st.dataframe(
        pd.DataFrame(input_values, index=["Nilai Input"]).T,
        width="stretch",
    )

with col2:
    st.subheader("🔮 Hasil Prediksi & Analisis Risiko")

    if st.button("Jalankan Prediksi Risiko Dropout", type="primary"):
        transformed_input = preprocessor.transform(input_df)
        prediction = model.predict(transformed_input)[0]
        prob = model.predict_proba(transformed_input)[0]
        dropout_index = list(model.classes_).index(1)
        dropout_prob = prob[dropout_index] * 100

        st.write("---")
        if prediction == 1:
            st.error("⚠️ **PERINGATAN RISIKO TINGGI (DROPOUT)**")
            st.metric("Probabilitas Risiko Dropout", f"{dropout_prob:.1f}%")
            st.warning(
                """
**Rekomendasi Tindakan Akademik:**
- Penjadwalan konseling akademik khusus bersama Dosen Pembimbing Akademik.
- Evaluasi tingkat kehadiran dan bantuan remedial untuk mata kuliah yang bermasalah.
- Pemeriksaan status keuangan dan penawaran skema pendaftaran ulang / beasiswa jika terdapat kendala operasional.
"""
            )
        else:
            st.success("✅ **MAHASISWA BERADA DALAM KATEGORI AMAN (NON-DROPOUT)**")
            st.metric("Probabilitas Risiko Dropout", f"{dropout_prob:.1f}%")
            st.info("Mahasiswa menunjukkan performa akademik yang memadai dan pembayaran lancar. Tetap lakukan pemantauan berkala.")

st.divider()

st.subheader("💡 Ringkasan Indikator Utama Evaluasi Model")
if hasattr(model, "feature_importances_"):
    importance_scores = model.feature_importances_
elif hasattr(model, "coef_"):
    importance_scores = np.abs(model.coef_[0])
else:
    st.error("Model-1 tidak menyediakan informasi kepentingan fitur.")
    st.stop()

feature_imp_df = pd.DataFrame(
    {
        "Indikator": [name.split("__", 1)[-1] for name in feature_names],
        "Tingkat Kepentingan": importance_scores,
    }
).sort_values("Tingkat Kepentingan", ascending=False)

fig, ax = plt.subplots(figsize=(8, 4))
sns.barplot(
    x="Tingkat Kepentingan",
    y="Indikator",
    data=feature_imp_df.head(10),
    hue="Indikator",
    palette="viridis",
    legend=False,
    ax=ax,
)
ax.set_title("Bobot Pengaruh Variabel terhadap Prediksi Dropout")
st.pyplot(fig)
