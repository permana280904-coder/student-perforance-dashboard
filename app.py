import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.markdown("""
<style>
[data-testid="stMain"] h1,
[data-testid="stMain"] h2,
[data-testid="stMain"] h3,
[data-testid="stMain"] h4 {
    color: #172B4D !important;
}

[data-testid="stMain"] p,
[data-testid="stMain"] label,
[data-testid="stMain"] .stMarkdown {
    color: #334155 !important;
}

[data-testid="stMain"] {
    background-color: #F5F7FB;
}
</style>
""", unsafe_allow_html=True)

# Konfigurasi halaman
st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="🎓",
    layout="wide"
)

# Membaca dataset
df = pd.read_csv("student-mat.csv", sep=";")

# Judul aplikasi
st.title("🎓 Student Performance Dashboard")
st.write("Dashboard untuk mengeksplorasi data performa siswa.")

# Menu navigasi
menu = st.sidebar.selectbox(
    "Pilih Menu",
    ["Beranda", "Data Siswa", "Statistik", "Visualisasi"]
)

if menu == "Beranda":
    st.header("Beranda")
    st.write("Selamat datang di Dashboard Student Performance.")
    
    col1, col2 = st.columns(2)
    col1.metric("Jumlah Siswa", len(df))
    col2.metric("Jumlah Atribut", len(df.columns))

    st.subheader("Informasi Dataset")
    st.write("Dataset berisi informasi siswa dan nilai akademik.")

elif menu == "Data Siswa":
    st.header("Data Siswa")
    st.dataframe(df, use_container_width=True)

elif menu == "Statistik":
    st.header("Statistik Data")
    st.write(df.describe())
    
    st.subheader("Pemeriksaan Missing Values")
    st.write(df.isnull().sum())

elif menu == "Visualisasi":
    st.header("Visualisasi Nilai Akhir Siswa (G3)")
    
    fig, ax = plt.subplots()
    ax.hist(df["G3"], bins=10)
    ax.set_xlabel("Nilai Akhir")
    ax.set_ylabel("Jumlah Siswa")
    ax.set_title("Distribusi Nilai Akhir Siswa")
    
    st.pyplot(fig)
