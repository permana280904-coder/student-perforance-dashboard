
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ==================================
# KONFIGURASI
# ==================================
st.set_page_config(
    page_title="Sistem Informasi Akademik",
    page_icon="🏫",
    layout="wide"
)

# ==================================
# CSS DESIGN
# ==================================
st.markdown("""
<style>
.stApp {
    background: #F3F6FC;
}

[data-testid="stSidebar"] {
    background: #142D4E;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

h1, h2, h3 {
    color: #183153 !important;
}

p, label {
    color: #52657D !important;
}

.header-box {
    background: #FFFFFF;
    padding: 22px 28px;
    border-radius: 14px;
    border-left: 6px solid #3478C8;
    margin-bottom: 20px;
}

.header-title {
    font-size: 27px;
    font-weight: 800;
    color: #183153;
}

.header-subtitle {
    color: #64748B;
    font-size: 14px;
    margin-top: 5px;
}

.stat-card {
    background: #FFFFFF;
    padding: 20px;
    border-radius: 13px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 3px 10px rgba(0,0,0,0.04);
    min-height: 115px;
}

.stat-title {
    font-size: 14px;
    color: #64748B;
}

.stat-value {
    font-size: 29px;
    font-weight: 800;
    color: #183153;
    margin-top: 9px;
}

.info-card {
    background: #FFFFFF;
    padding: 20px;
    border-radius: 13px;
    border: 1px solid #E2E8F0;
}

div[data-testid="stDataFrame"] {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# ==================================
# MEMBACA DATA
# ==================================
@st.cache_data
def load_data():
    return pd.read_csv("student-mat.csv", sep=";")

try:
    df = load_data()
except Exception as e:
    st.error(f"Dataset gagal dibaca: {e}")
    st.stop()


# ==================================
# SIDEBAR
# ==================================
st.sidebar.markdown("# 🏫 SMA DIGITAL")
st.sidebar.caption("Sistem Informasi Akademik")
st.sidebar.markdown("---")

menu = st.sidebar.radio(
    "NAVIGASI",
    [
        "Dashboard",
        "Data Siswa",
        "Statistik Akademik",
        "Visualisasi"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("Student Performance Dataset")
st.sidebar.caption("Academic Dashboard 2026")


# ==================================
# FILTER DATA SEKOLAH
# ==================================
if "school" in df.columns:
    daftar_sekolah = ["Semua Sekolah"] + sorted(
        df["school"].dropna().unique().tolist()
    )

    pilihan_sekolah = st.sidebar.selectbox(
        "Pilih Sekolah",
        daftar_sekolah
    )

    if pilihan_sekolah != "Semua Sekolah":
        data = df[df["school"] == pilihan_sekolah].copy()
    else:
        data = df.copy()
else:
    data = df.copy()


# ==================================
# IDENTITAS KELOMPOK
# ==================================
st.sidebar.markdown("---")

st.sidebar.markdown("""
<div style="
    background-color: #1E4268;
    padding: 15px;
    border-radius: 12px;
    border-left: 4px solid #60A5FA;
">
    <h4 style="color: white; margin-bottom: 8px;">
        👥 IDENTITAS KELOMPOK
    </h4>

    <p style="color: #93C5FD; font-weight: bold;">
        KELOMPOK 10
    </p>

    <p style="color: white; font-size: 13px; line-height: 1.8;">
        1. Azizi Arya Amri<br>
        2. Dimas Jati Permana<br>
        3. Muhamad Hadi Gunawan
    </p>

    <hr style="border-color: #64748B;">

    <p style="color: #93C5FD; font-size: 12px; font-weight: bold;">
        DOSEN PENGAMPU
    </p>

    <p style="color: white; font-size: 13px;">
        Farizi Ilham, S.Kom., M.Kom.
    </p>
</div>
""", unsafe_allow_html=True)


# ==================================
# HEADER
# ==================================
st.markdown("""
<div class="header-box">
    <div class="header-title">
        🏫 Sistem Informasi Akademik
    </div>
    <div class="header-subtitle">
        Dashboard monitoring dan analisis performa akademik siswa
    </div>
</div>
""", unsafe_allow_html=True)


# ==================================
# DASHBOARD
# ==================================
if menu == "Dashboard":

    st.subheader("Ringkasan Akademik")

    jumlah_siswa = len(data)
    rata_nilai = data["G3"].mean()
    nilai_tertinggi = data["G3"].max()

    # Batas nilai 10 digunakan sebagai asumsi
    # untuk menghitung siswa dengan nilai tuntas.
    siswa_tuntas = int((data["G3"] >= 10).sum())

    persentase_tuntas = (
        siswa_tuntas / jumlah_siswa * 100
        if jumlah_siswa > 0 else 0
    )

    c1, c2, c3, c4 = st.columns(4)

    statistik = [
        (c1, "👨‍🎓 Total Siswa", jumlah_siswa),
        (c2, "📊 Rata-rata Nilai", f"{rata_nilai:.2f}"),
        (c3, "🏆 Nilai Tertinggi", nilai_tertinggi),
        (c4, "✅ Siswa Tuntas", siswa_tuntas)
    ]

    for col, judul, angka in statistik:
        with col:
            st.markdown(f"""
            <div class="stat-card">
                <div class="stat-title">{judul}</div>
                <div class="stat-value">{angka}</div>
            </div>
            """, unsafe_allow_html=True)

    st.write("")

    kiri, kanan = st.columns([1.5, 1])

    with kiri:
        st.markdown("### Perkembangan Nilai Akademik")

        nilai = data[["G1", "G2", "G3"]].mean()

        fig, ax = plt.subplots(figsize=(8, 4))
        ax.plot(
            ["G1", "G2", "G3"],
            nilai.values,
            marker="o",
            linewidth=3
        )
        ax.set_ylim(0, 20)
        ax.set_ylabel("Rata-rata Nilai")
        ax.set_xlabel("Periode Penilaian")
        ax.grid(alpha=0.2)

        st.pyplot(fig)
        plt.close(fig)

    with kanan:
        st.markdown("### Status Ketuntasan")

        belum_tuntas = jumlah_siswa - siswa_tuntas

        fig, ax = plt.subplots(figsize=(5, 4))
        ax.pie(
            [siswa_tuntas, belum_tuntas],
            labels=["Tuntas", "Belum Tuntas"],
            autopct="%1.1f%%",
            startangle=90
        )
        ax.axis("equal")

        st.pyplot(fig)
        plt.close(fig)

        st.caption(
            f"Persentase siswa tuntas: {persentase_tuntas:.1f}%"
        )

    st.markdown("### Data Siswa Terbaru")
    st.dataframe(
        data.head(10),
        use_container_width=True
    )


# ==================================
# DATA SISWA
# ==================================
elif menu == "Data Siswa":

    st.subheader("Data Siswa")

    st.write(
        "Pencarian dan pengelolaan tampilan data siswa."
    )

    kolom = st.selectbox(
        "Cari berdasarkan atribut",
        ["Semua Kolom"] + list(data.columns)
    )

    keyword = st.text_input(
        "Masukkan kata kunci",
        placeholder="Cari data..."
    )

    hasil = data.copy()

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

    st.caption(f"Total data ditemukan: {len(hasil)} siswa")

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
        "⬇️ Download Data Siswa",
        data=csv,
        file_name="data_siswa.csv",
        mime="text/csv"
    )


# ==================================
# STATISTIK AKADEMIK
# ==================================
elif menu == "Statistik Akademik":

    st.subheader("Statistik Akademik")

    st.markdown("### Ringkasan Nilai")

    st.dataframe(
        data[["G1", "G2", "G3"]].describe(),
        use_container_width=True
    )

    st.markdown("### Informasi Dataset")

    kiri, kanan = st.columns(2)

    with kiri:
        st.markdown("""
        <div class="info-card">
            <h4>📚 Informasi Data</h4>
            <p>Dataset berisi informasi siswa,
            kondisi keluarga, aktivitas belajar,
            dan nilai akademik.</p>
        </div>
        """, unsafe_allow_html=True)

    with kanan:
        st.markdown(f"""
        <div class="info-card">
            <h4>📋 Jumlah Atribut</h4>
            <h2>{len(data.columns)}</h2>
            <p>Atribut yang tersedia dalam dataset.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### Pemeriksaan Missing Values")

    missing = data.isnull().sum().reset_index()
    missing.columns = ["Atribut", "Jumlah Missing Values"]

    st.dataframe(
        missing,
        use_container_width=True
    )


# ==================================
# VISUALISASI
# ==================================
elif menu == "Visualisasi":

    st.subheader("Visualisasi Performa Siswa")

    kiri, kanan = st.columns(2)

    with kiri:
        st.markdown("### Distribusi Nilai Akhir")

        fig, ax = plt.subplots(figsize=(7, 4))

        ax.hist(
            data["G3"],
            bins=10,
            edgecolor="white"
        )

        ax.set_xlabel("Nilai Akhir G3")
        ax.set_ylabel("Jumlah Siswa")
        ax.grid(axis="y", alpha=0.2)

        st.pyplot(fig)
        plt.close(fig)

    with kanan:
        st.markdown("### Perbandingan Nilai")

        nilai = data[["G1", "G2", "G3"]].mean()

        fig, ax = plt.subplots(figsize=(7, 4))

        ax.bar(
            ["G1", "G2", "G3"],
            nilai.values,
            edgecolor="white"
        )

        ax.set_ylim(0, 20)
        ax.set_ylabel("Rata-rata Nilai")
        ax.grid(axis="y", alpha=0.2)

        st.pyplot(fig)
        plt.close(fig)

    st.markdown("### Distribusi Nilai Siswa")

    kategori = pd.cut(
        data["G3"],
        bins=[-1, 9, 14, 20],
        labels=["Rendah (0-9)", "Sedang (10-14)", "Tinggi (15-20)"]
    )

    distribusi = kategori.value_counts().sort_index()

    st.bar_chart(distribusi)


# ==================================
# FOOTER
# ==================================
st.markdown("---")
st.caption(
    "© 2026 Sistem Informasi Akademik | "
    "Developed with Python, Pandas & Streamlit"
)
