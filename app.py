from pathlib import Path

import joblib
import streamlit as st


MODEL_PATH = Path(__file__).resolve().parent / "model_kelulusan.pkl"


st.set_page_config(
    page_title="Prediksi Kelulusan",
    page_icon="🎓",
    layout="centered",
)
st.title("🎓 Sistem Prediksi Kelulusan Mahasiswa")
st.write(
    "Aplikasi ini menggunakan model Machine Learning Decision Tree "
    "untuk memprediksi kelulusan berdasarkan IPK dan total SKS."
)


@st.cache_resource
def load_model():
    """Memuat model Machine Learning yang telah dilatih."""
    return joblib.load(MODEL_PATH)


try:
    model = load_model()
except FileNotFoundError:
    st.error(
        "File model tidak ditemukan. Jalankan "
        "`python 1_latih_model.py` terlebih dahulu."
    )
    st.stop()
except Exception as error:
    st.error(f"Model gagal dimuat: {error}")
    st.stop()


with st.form("form_prediksi"):
    st.subheader("Masukkan Data Mahasiswa")
    ipk = st.number_input(
        "IPK (0.0 - 4.0)",
        min_value=0.0,
        max_value=4.0,
        value=3.0,
        step=0.01,
        format="%.2f",
    )
    sks = st.number_input(
        "Total SKS",
        min_value=0,
        max_value=200,
        value=144,
        step=1,
    )
    tombol = st.form_submit_button(
        "Prediksi Kelulusan",
        type="primary",
        use_container_width=True,
    )


if tombol:
    hasil = model.predict([[ipk, sks]])

    st.divider()
    st.subheader("Hasil Prediksi")
    if hasil[0] == 1:
        st.success(
            f"Mahasiswa dengan IPK **{ipk:.2f}** dan SKS **{sks}** "
            "diprediksi **LULUS TEPAT WAKTU**."
        )
    else:
        st.error(
            f"Mahasiswa dengan IPK **{ipk:.2f}** dan SKS **{sks}** "
            "diprediksi **TIDAK LULUS**."
        )

    st.caption(
        "Hasil merupakan prediksi model dari dataset praktikum yang sangat kecil, "
        "bukan keputusan kelulusan resmi."
    )
