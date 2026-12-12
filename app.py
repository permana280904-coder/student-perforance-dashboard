
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# =====================================
# KONFIGURASI HALAMAN
# =====================================
st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="🎓",
    layout="wide"
)

# =====================================
# DESAIN CSS
# =====================================
st.markdown("""
<style>
.stApp {
    background-color: #F4F7FB;
}

[data-testid="stSidebar"] {
    background-color: #14213D;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

h1, h2, h3, h4 {
    color: #172B4D !important;
    opacity: 1 !important;
}

p, label, li {
    color: #334155 !important;
    opacity: 1 !important;
}

.stMarkdown {
    color: #334155 !important;
}

.metric-card {
    background-color: white;
    padding: 22px;
    border-radius: 12px;
    border-left: 5px solid #2563EB;
    box-shadow: 0 3px 12px rgba(0,0,0,0.06);
    min-height: 110px;
}

.metric-label {
    color: #64748B !important;
    font-size: 14px;
}

.metric-value {
    color: #172B4D !important;
    font-size: 28px;
    font-weight: bold;
}

.section-title {
    color: #172B4D !important;
    font-size: 21px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# MEMBACA DATASET
# =====================================
@st.cache_data
def load_data():
    return pd.read_csv("student-mat.csv", sep=";")

try:
    df = load_data()
except Exception as e:
    st.error(f"Gagal membaca dataset: {e}")
    st.stop()

# =====================================
# SIDEBAR
# =====================================
st.sidebar.title("🎓 STUDENT DATA")
st.sidebar.caption("Performance Dashboard")
st.sidebar.markdown("---")

menu = st.sidebar.radio(
    "MENU NAVIGASI",
    [
        "Beranda",
        "Data Siswa",
        "Statistik",
        "Visualisasi"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("Student Performance Dashboard")
st.sidebar.caption("Developed with Python")


# =====================================
# HEADER
# =====================================
st.markdown(
    "<h1>🎓 Student Performance Dashboard</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "Dashboard untuk mengeksplorasi dan menganalisis "
    "data performa akademik siswa."
)

st.markdown("---")


# =====================================
# BERANDA
# =====================================
if menu == "Beranda":

    st.header("Ringkasan Data Siswa")

    st.write(
        "Berikut merupakan gambaran umum dataset "
        "performa akademik siswa."
    )

    total_siswa = len(df)
    total_atribut = len(df.columns)
    rata_rata = df["G3"].mean()
    nilai_tertinggi = df["G3"].max()

    col1, col2, col3, col4 = st.columns(4)

    metrics = [
        (col1, "👨‍🎓 Jumlah Siswa", total_siswa),
        (col2, "📋 Jumlah Atribut", total_atribut),
        (col3, "📊 Rata-rata Nilai", f"{rata_rata:.2f}"),
        (col4, "🏆 Nilai Tertinggi", nilai_tertinggi)
    ]

    for col, label, value in metrics:
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("")

    st.subheader("Informasi Dataset")

    info1, info2 = st.columns(2)

    with info1:
        st.info("""
        **Student Performance Dataset**

        Dataset berisi informasi siswa, kondisi keluarga,
        aktivitas belajar, serta nilai akademik.
        """)

    with info2:
        st.success("""
        **Sumber Dataset**

        UCI Machine Learning Repository

        File: student-mat.csv
        """)

    st.subheader("Preview Data")
    st.dataframe(df.head(5), use_container_width=True)


# =====================================
# DATA SISWA
# =====================================
elif menu == "Data Siswa":

    st.header("Data Siswa")

    st.write(
        "Halaman ini menampilkan data siswa "
        "yang terdapat dalam dataset."
    )

    kolom = st.selectbox(
        "Pilih atribut pencarian",
        ["Semua Kolom"] + list(df.columns)
    )

    keyword = st.text_input(
        "Cari data siswa",
        placeholder="Masukkan kata kunci..."
    )

    hasil = df.copy()

    if keyword:
        if kolom == "Semua Kolom":
            mask = hasil.astype(str).apply(
                lambda x: x.str.contains(
                    keyword,
                    case=False,
                    na=False
                )
            ).any(axis=1)

            hasil = hasil[mask]

        else:
            hasil = hasil[
                hasil[kolom].astype(str).str.contains(
                    keyword,
                    case=False,
                    na=False
                )
            ]

    st.caption(f"Jumlah data ditemukan: {len(hasil)} siswa")

    st.dataframe(
        hasil,
        use_container_width=True,
        height=450
    )

    csv = hasil.to_csv(
        index=False,
        sep=";"
    ).encode("utf-8")

    st.download_button(
        label="⬇️ Download Data CSV",
        data=csv,
        file_name="data_siswa.csv",
        mime="text/csv"
    )


# =====================================
# STATISTIK
# =====================================
elif menu == "Statistik":

    st.header("Statistik Data")

    st.write(
        "Ringkasan statistik dari data performa siswa."
    )

    st.subheader("Deskripsi Statistik")

    st.dataframe(
        df.describe(),
        use_container_width=True
    )

    st.subheader("Pemeriksaan Missing Values")

    missing = df.isnull().sum().reset_index()

    missing.columns = [
        "Atribut",
        "Jumlah Missing Values"
    ]

    st.dataframe(
        missing,
        use_container_width=True
    )

    total_missing = int(df.isnull().sum().sum())

    if total_missing == 0:
        st.success("Dataset tidak memiliki missing values.")
    else:
        st.warning(
            f"Ditemukan {total_missing} missing values."
        )


# =====================================
# VISUALISASI
# =====================================
elif menu == "Visualisasi":

    st.header("Visualisasi Performa Siswa")

    st.write(
        "Visualisasi distribusi dan perbandingan "
        "nilai akademik siswa."
    )

    col1, col2 = st.columns(2)

    # Grafik distribusi G3
    with col1:

        st.subheader("Distribusi Nilai Akhir (G3)")

        fig, ax = plt.subplots(figsize=(7, 4))

        ax.hist(
            df["G3"].dropna(),
            bins=10,
            edgecolor="white"
        )

        ax.set_xlabel("Nilai Akhir")
        ax.set_ylabel("Jumlah Siswa")
        ax.set_title("Distribusi Nilai G3")
        ax.grid(axis="y", alpha=0.2)

        st.pyplot(fig)
        plt.close(fig)

    # Grafik perbandingan G1, G2, G3
    with col2:

        st.subheader("Rata-rata Nilai Akademik")

        nilai = df[["G1", "G2", "G3"]].mean()

        fig, ax = plt.subplots(figsize=(7, 4))

        ax.bar(
            ["G1", "G2", "G3"],
            nilai.values,
            edgecolor="white"
        )

        ax.set_xlabel("Periode Nilai")
        ax.set_ylabel("Rata-rata Nilai")
        ax.set_title("Perbandingan Nilai Akademik")
        ax.set_ylim(0, 20)
        ax.grid(axis="y", alpha=0.2)

        st.pyplot(fig)
        plt.close(fig)

    st.subheader("Rincian Rata-rata Nilai")

    st.dataframe(
        df[["G1", "G2", "G3"]].mean().to_frame(
            "Rata-rata Nilai"
        ),
        use_container_width=True
    )


# =====================================
# FOOTER
# =====================================
st.markdown("---")

st.caption(
    "© 2026 Student Performance Dashboard "
    "| Developed with Python & Streamlit"
)
