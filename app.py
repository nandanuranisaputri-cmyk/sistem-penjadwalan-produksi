
import streamlit as st
import pandas as pd
import os

# ==========================================
# 1. PENGATURAN HALAMAN
# ==========================================

st.set_page_config(
    page_title="Sistem Informasi Produksi",
    page_icon="🏭",
    layout="wide"
)

# ==========================================
# 2. DESAIN WEBSITE
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #F3F6FA;
}

[data-testid="stSidebar"] {
    background-color: #102A43;
}

[data-testid="stSidebar"] * {
    color: white;
}

h1 {
    color: #102A43;
    font-weight: 800;
}

h2, h3 {
    color: #214663;
}

div[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    border-left: 5px solid #20B8A6;
    box-shadow: 0 2px 8px rgba(0,0,0,0.06);
}

.stButton button {
    background-color: #176B87;
    color: white;
    border-radius: 8px;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. LOKASI FILE EXCEL
# ==========================================

FILE_EXCEL = "Produksi_Penjadwalan_Cup_Plastik_Rev5.xlsx"

FILE_JADWAL_BARU = "Jadwal_Produksi_Baru.xlsx"

# ==========================================
# 4. IDENTITAS PERUSAHAAN
# ==========================================

st.markdown("""
<div style="
    background: linear-gradient(120deg, #102A43, #176B87);
    padding: 30px;
    border-radius: 15px;
    margin-bottom: 20px;
">
    <div style="display: flex; align-items: center; gap: 18px;">
        <div style="
            background: white;
            padding: 15px;
            border-radius: 12px;
            font-size: 35px;
        ">
            🏭
        </div>

        <div>
            <h1 style="color: white; margin: 0;">
                PT CUP PLASTIK NUSANTARA
            </h1>

            <p style="color: #D9EAF2; margin: 5px 0;">
                SISTEM INFORMASI PRODUKSI
            </p>

            <p style="color: #65D6C4; margin: 0; font-size: 13px;">
                Manufacturing Management System
            </p>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div style="
    background-color: white;
    padding: 15px 20px;
    border-radius: 10px;
    border-left: 5px solid #20B8A6;
">
    <b style="color: #102A43;">Alamat Perusahaan</b>
    <p style="color: #526477; margin-bottom: 0;">
        Jl. Ki Mangunsarkoro No. 20, Nusukan,
        Banjarsari, Solo.
    </p>
</div>
""", unsafe_allow_html=True)

st.divider()

# ==========================================
# 5. MEMBACA FILE EXCEL
# ==========================================

if os.path.exists(FILE_EXCEL):

    df = pd.read_excel(
        FILE_EXCEL,
        sheet_name="Laporan_Produksi",
        header=3
    )

    
df["Tanggal"] = pd.to_datetime(df["Tanggal"])


# Membaca jadwal produksi baru
if os.path.exists(FILE_JADWAL_BARU):
    df_jadwal_baru = pd.read_excel(FILE_JADWAL_BARU)

    df_jadwal_baru["Tanggal"] = pd.to_datetime(
        df_jadwal_baru["Tanggal"]
    )

    # Menggabungkan data Excel asli dan jadwal baru
    df = pd.concat(
        [df, df_jadwal_baru],
        ignore_index=True
    )


    # ======================================
    # 6. MENU UTAMA
    # ======================================

    st.sidebar.title("🏭 MENU UTAMA")

    menu = st.sidebar.selectbox(
        "Pilih Halaman",
        [
            "Dashboard",
            "Definisi Produksi",
            "Data Produksi",
            "Penjadwalan Produksi",
            "Tambah Jadwal Produksi",
            "Update Hasil Produksi",
            "Laporan Produksi",
            "Laporan Per Shift"
        ]
    )

    # ======================================
    # 7. DASHBOARD PRODUKSI
    # ======================================

    if menu == "Dashboard":

        st.header("Dashboard Produksi")

        st.write(
            "Ringkasan informasi produksi PT Cup Plastik Nusantara."
        )

        total_target = df["Target Shift (pcs)"].sum()
        total_realisasi = df["Realisasi (pcs)"].sum()
        total_reject = df["Reject (pcs)"].sum()
        total_output_baik = df["Output Baik (pcs)"].sum()

        if total_target > 0:
            persentase = (total_realisasi / total_target) * 100
        else:
            persentase = 0

        st.subheader("Ringkasan Produksi")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Target",
            f"{total_target:,.0f} pcs"
        )

        col2.metric(
            "Total Realisasi",
            f"{total_realisasi:,.0f} pcs"
        )

        col3.metric(
            "Total Reject",
            f"{total_reject:,.0f} pcs"
        )

        col4, col5 = st.columns(2)

        col4.metric(
            "Output Baik",
            f"{total_output_baik:,.0f} pcs"
        )

        col5.metric(
            "Pencapaian Target",
            f"{persentase:.2f}%"
        )

        st.divider()

        st.subheader("Grafik Target dan Realisasi")

        grafik = df.groupby("Tanggal")[
            ["Target Shift (pcs)", "Realisasi (pcs)"]
        ].sum()

        st.line_chart(grafik)

        st.divider()

        st.subheader("Informasi Produksi")

        st.write(
            f"Jumlah catatan produksi: {len(df):,} data"
        )

        st.write(
            f"Jumlah produk: {df['Produk'].nunique()} jenis"
        )

        st.write(
            f"Jumlah mesin: {df['Kode Mesin'].nunique()} mesin"
        )

        st.info(
            "Dashboard menampilkan ringkasan berdasarkan "
            "data pada sheet Laporan_Produksi."
        )

    # ======================================
    # 8. HALAMAN LAINNYA
    # ======================================

    
    elif menu == "Definisi Produksi":

        st.header("Definisi Produksi")

        st.write(
            "Mengenal proses produksi dan penerapannya "
            "pada industri pembuatan cup plastik."
        )

        st.divider()

        st.subheader("1. Pengertian Produksi")

        st.markdown("""
        Produksi merupakan kegiatan mengolah bahan baku menjadi
        barang jadi atau produk yang memiliki nilai tambah dan
        dapat digunakan untuk memenuhi kebutuhan konsumen.

        Pada PT Cup Plastik Nusantara, produksi merupakan proses
        pengolahan bahan baku plastik menjadi produk cup plastik
        melalui beberapa tahapan kerja.
        """)

        st.subheader("2. Tujuan Produksi")

        col1, col2 = st.columns(2)

        with col1:
            st.info("**Memenuhi Kebutuhan**\n\nMenghasilkan cup plastik sesuai kebutuhan konsumen.")

            st.info("**Meningkatkan Nilai Tambah**\n\nMengolah bahan baku menjadi produk yang memiliki nilai jual.")

        with col2:
            st.info("**Menjaga Kualitas**\n\nMenghasilkan produk sesuai standar kualitas perusahaan.")

            st.info("**Efisiensi Produksi**\n\nMengoptimalkan penggunaan bahan baku, mesin, dan tenaga kerja.")

        st.divider()

        st.subheader("3. Fungsi Produksi")

        st.markdown("""
        - **Perencanaan:** menentukan jumlah produk yang akan dibuat.
        - **Pengolahan:** mengubah bahan baku menjadi produk.
        - **Pengendalian:** memastikan proses berjalan sesuai standar.
        - **Evaluasi:** menilai hasil produksi dan menemukan kekurangan.
        """)

        st.divider()

        st.subheader("4. Jenis Proses Produksi")

        st.markdown("""
        **Produksi Massal**

        Proses pembuatan produk dalam jumlah besar secara
        berulang dengan menggunakan mesin dan standar kerja
        yang telah ditentukan.

        **Produksi Berdasarkan Pesanan**

        Proses produksi yang dilakukan berdasarkan jumlah
        dan spesifikasi pesanan dari konsumen.
        """)

        st.divider()

        st.subheader("5. Alur Produksi Cup Plastik")

        tahap = [
            "Persiapan bahan baku plastik",
            "Pemanasan bahan baku",
            "Pembentukan lembaran plastik",
            "Proses pencetakan cup",
            "Pemotongan dan finishing",
            "Pemeriksaan kualitas",
            "Pengemasan produk"
        ]

        for i, langkah in enumerate(tahap, start=1):
            st.markdown(
                f"**{i}.** {langkah}"
            )

        st.success(
            "Produksi yang terencana dan terkendali "
            "dapat membantu perusahaan menghasilkan "
            "produk berkualitas secara efisien."
        )


    
    elif menu == "Data Produksi":

        st.header("Data Produksi")

        st.write(
            "Menampilkan seluruh data produksi "
            "PT Cup Plastik Nusantara."
        )

        st.divider()

        # Filter data
        st.subheader("Filter Data Produksi")

        col1, col2, col3 = st.columns(3)

        with col1:
            pilihan_produk = st.selectbox(
                "Pilih Produk",
                ["Semua"] + sorted(
                    df["Produk"].dropna().astype(str).unique().tolist()
                )
            )

        with col2:
            pilihan_shift = st.selectbox(
                "Pilih Shift",
                ["Semua"] + sorted(
                    df["Shift"].dropna().astype(str).unique().tolist()
                )
            )

        with col3:
            pilihan_mesin = st.selectbox(
                "Pilih Mesin",
                ["Semua"] + sorted(
                    df["Kode Mesin"].dropna().astype(str).unique().tolist()
                )
            )

        # Menyalin data
        data_tampil = df.copy()

        if pilihan_produk != "Semua":
            data_tampil = data_tampil[
                data_tampil["Produk"].astype(str) == pilihan_produk
            ]

        if pilihan_shift != "Semua":
            data_tampil = data_tampil[
                data_tampil["Shift"].astype(str) == pilihan_shift
            ]

        if pilihan_mesin != "Semua":
            data_tampil = data_tampil[
                data_tampil["Kode Mesin"].astype(str) == pilihan_mesin
            ]

        st.divider()

        # Ringkasan data
        st.subheader("Tabel Data Produksi")

        st.metric(
            "Jumlah Data Ditampilkan",
            f"{len(data_tampil):,} data"
        )

        st.dataframe(
            data_tampil,
            use_container_width=True,
            hide_index=True
        )

        st.success(
            "Data ditampilkan berdasarkan sheet Laporan_Produksi "
            "pada file Excel."
        )

    
    elif menu == "Penjadwalan Produksi":

        st.header("Penjadwalan Produksi")

        st.write(
            "Informasi perencanaan dan pelaksanaan produksi "
            "PT Cup Plastik Nusantara."
        )

        st.divider()

        st.subheader("Filter Jadwal Produksi")

        col1, col2, col3 = st.columns(3)

        with col1:
            produk_jadwal = st.selectbox(
                "Pilih Produk",
                ["Semua"] + sorted(
                    df["Produk"].dropna().astype(str).unique().tolist()
                ),
                key="produk_jadwal"
            )

        with col2:
            shift_jadwal = st.selectbox(
                "Pilih Shift",
                ["Semua"] + sorted(
                    df["Shift"].dropna().astype(str).unique().tolist()
                ),
                key="shift_jadwal"
            )

        with col3:
            mesin_jadwal = st.selectbox(
                "Pilih Mesin",
                ["Semua"] + sorted(
                    df["Kode Mesin"].dropna().astype(str).unique().tolist()
                ),
                key="mesin_jadwal"
            )

        # Mengambil data jadwal
        jadwal = df.copy()

        if produk_jadwal != "Semua":
            jadwal = jadwal[
                jadwal["Produk"].astype(str) == produk_jadwal
            ]

        if shift_jadwal != "Semua":
            jadwal = jadwal[
                jadwal["Shift"].astype(str) == shift_jadwal
            ]

        if mesin_jadwal != "Semua":
            jadwal = jadwal[
                jadwal["Kode Mesin"].astype(str) == mesin_jadwal
            ]

        st.divider()

        st.subheader("Ringkasan Penjadwalan")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Jumlah Jadwal",
            f"{len(jadwal):,} data"
        )

        col2.metric(
            "Total Target Produksi",
            f"{jadwal['Target Shift (pcs)'].sum():,.0f} pcs"
        )

        col3.metric(
            "Total Realisasi",
            f"{jadwal['Realisasi (pcs)'].sum():,.0f} pcs"
        )

        st.divider()

        st.subheader("Tabel Jadwal Produksi")

        kolom_jadwal = [
            "Tanggal",
            "Shift",
            "Kode Mesin",
            "No SPK",
            "Produk",
            "Ukuran (oz)",
            "Target Shift (pcs)",
            "Realisasi (pcs)",
            "Capaian (%)"
        ]

        st.dataframe(
            jadwal[kolom_jadwal],
            use_container_width=True,
            hide_index=True
        )

        st.info(
            "Jadwal ditampilkan berdasarkan catatan produksi "
            "yang tersedia pada file Excel."
        )

    
    elif menu == "Tambah Jadwal Produksi":

        st.header("Tambah Jadwal Produksi")

        st.write(
            "Masukkan informasi rencana produksi "
            "PT Cup Plastik Nusantara."
        )

        st.divider()

        st.subheader("Formulir Rencana Produksi")

        with st.form("form_tambah_jadwal"):

            col1, col2 = st.columns(2)

            with col1:
                tanggal = st.date_input(
                    "Tanggal Produksi"
                )

                shift = st.selectbox(
                    "Shift",
                    sorted(df["Shift"].dropna().unique().tolist())
                )

                kode_mesin = st.selectbox(
                    "Kode Mesin",
                    sorted(df["Kode Mesin"].dropna().unique().tolist())
                )

                no_spk = st.text_input(
                    "Nomor SPK"
                )

                produk = st.selectbox(
                    "Produk",
                    sorted(df["Produk"].dropna().unique().tolist())
                )

            with col2:
                ukuran = st.selectbox(
                    "Ukuran Produk (oz)",
                    sorted(df["Ukuran (oz)"].dropna().unique().tolist())
                )

                target = st.number_input(
                    "Target Produksi (pcs)",
                    min_value=1,
                    step=100
                )

                operator = st.text_input(
                    "Operator Mesin"
                )

                line = st.selectbox(
                    "Line",
                    sorted(df["Line"].dropna().unique().tolist())
                )

            simpan = st.form_submit_button(
                "Simpan Jadwal Produksi"
            )

        
        if simpan:

            if no_spk.strip() == "" or operator.strip() == "":
                st.warning("Nomor SPK dan Operator Mesin wajib diisi.")

            else:
                nilai_baru = {
                    "tanggal": pd.to_datetime(tanggal),
                    "shift": shift,
                    "kode mesin": kode_mesin,
                    "no spk": no_spk.strip(),
                    "produk": produk,
                    "ukuran (oz)": ukuran,
                    "target shift (pcs)": target,
                    "realisasi (pcs)": 0,
                    "selisih (pcs)": target,
                    "capaian (%)": 0,
                    "reject (pcs)": 0,
                    "output baik (pcs)": 0,
                    "total pakan terpakai (kg)": 0,
                    "pakan regrind (kg)": 0,
                    "pakan virgin (kg)": 0,
                    "scrap pp dihasilkan (kg)": 0,
                    "downtime (menit)": 0,
                    "kendala": "",
                    "operator mesin": operator.strip(),
                    "line": line
                }

                baris_baru = {
                    kolom: nilai_baru.get(str(kolom).strip().lower(), "")
                    for kolom in df.columns
                }

                data_tambahan = pd.DataFrame(
                    [baris_baru],
                    columns=df.columns
                )

                
        
                if os.path.exists(FILE_JADWAL_BARU):
                    df_lama = pd.read_excel(FILE_JADWAL_BARU)
                    df_lama = df_lama.reindex(columns=df.columns)

                    spk_lama = (
                        df_lama["No SPK"]
                        .dropna()
                        .astype(str)
                        .str.strip()
                        .tolist()
                    )

                    if no_spk.strip() in spk_lama:
                        st.error(
                            "Nomor SPK sudah digunakan. "
                            "Gunakan nomor SPK lain."
                        )

                    else:
                        df_gabungan = pd.concat(
                            [df_lama, data_tambahan],
                            ignore_index=True
                        )

                        df_gabungan.to_excel(
                            FILE_JADWAL_BARU,
                            index=False
                        )

                        st.success(
                            "Jadwal produksi berhasil disimpan!"
                        )

                        st.info(
                            f"Data tersimpan dalam file {FILE_JADWAL_BARU}"
                        )

                else:
                    data_tambahan.to_excel(
                        FILE_JADWAL_BARU,
                        index=False
                    )

                    st.success(
                        "Jadwal produksi berhasil disimpan!"
                    )


    
    elif menu == "Update Hasil Produksi":

        st.header("Update Hasil Produksi")

        st.write(
            "Masukkan hasil produksi aktual berdasarkan "
            "Nomor SPK yang telah dijadwalkan."
        )

        st.divider()

        st.subheader("Formulir Hasil Produksi")

        daftar_spk = df["No SPK"].dropna().astype(str).unique().tolist()

        if len(daftar_spk) == 0:
            st.warning("Belum ada jadwal produksi yang tersedia.")

        else:
            with st.form("form_update_hasil"):

                no_spk_update = st.selectbox(
                    "Pilih Nomor SPK",
                    daftar_spk
                )

                realisasi = st.number_input(
                    "Realisasi Produksi (pcs)",
                    min_value=0,
                    step=100
                )

                reject = st.number_input(
                    "Jumlah Produk Reject (pcs)",
                    min_value=0,
                    step=10
                )

                bahan = st.number_input(
                    "Total Bahan Baku Terpakai (kg)",
                    min_value=0.0,
                    step=1.0
                )

                downtime = st.number_input(
                    "Downtime Mesin (menit)",
                    min_value=0,
                    step=5
                )

                simpan_hasil = st.form_submit_button(
                    "Simpan Hasil Produksi"
                )
        
            if simpan_hasil:

                if not os.path.exists(FILE_JADWAL_BARU):
                    st.error("File jadwal produksi belum ditemukan.")

                else:
                    df_update = pd.read_excel(FILE_JADWAL_BARU)

                    data_spk = df_update[
                        df_update["No SPK"].astype(str) == no_spk_update
                    ]

                    if data_spk.empty:
                        st.error("Nomor SPK tidak ditemukan.")

                    elif realisasi < reject:
                        st.warning(
                            "Realisasi tidak boleh lebih kecil dari reject."
                        )

                    else:
                        indeks = data_spk.index[0]

                        target_lama = pd.to_numeric(
                            df_update.loc[indeks, "Target Shift (pcs)"],
                            errors="coerce"
                        )

                        output_baik = realisasi - reject
                        selisih = target_lama - realisasi

                        capaian = (
                            realisasi / target_lama * 100
                            if target_lama > 0 else 0
                        )

                        df_update.loc[indeks, "Realisasi (pcs)"] = realisasi
                        df_update.loc[indeks, "Reject (pcs)"] = reject
                        df_update.loc[indeks, "Output Baik (pcs)"] = output_baik
                        df_update.loc[indeks, "Selisih (pcs)"] = selisih
                        df_update.loc[indeks, "Capaian (%)"] = capaian
                        df_update.loc[indeks, "Total pakan terpakai (kg)"] = bahan
                        df_update.loc[indeks, "Downtime (menit)"] = downtime

                        df_update.to_excel(
                            FILE_JADWAL_BARU,
                            index=False
                        )

                        st.success(
                            "Hasil produksi berhasil diperbarui!"
                        )

                        st.subheader("Ringkasan Hasil Produksi")

                        col1, col2, col3 = st.columns(3)

                        col1.metric("Output Baik", f"{output_baik:,.0f} pcs")
                        col2.metric("Selisih", f"{selisih:,.0f} pcs")
                        col3.metric("Capaian", f"{capaian:.2f}%")

            

    elif menu == "Laporan Produksi":

        st.header("Laporan Produksi")

        st.write(
            "Evaluasi hasil produksi PT Cup Plastik Nusantara."
        )

        st.divider()

        # Menghitung data produksi
        total_target = df["Target Shift (pcs)"].sum()
        total_realisasi = df["Realisasi (pcs)"].sum()
        total_reject = df["Reject (pcs)"].sum()
        total_output = df["Output Baik (pcs)"].sum()

        if total_target > 0:
            capaian = (total_realisasi / total_target) * 100
        else:
            capaian = 0

        # Ringkasan laporan
        st.subheader("Ringkasan Hasil Produksi")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Target",
            f"{total_target:,.0f} pcs"
        )

        col2.metric(
            "Total Realisasi",
            f"{total_realisasi:,.0f} pcs"
        )

        col3.metric(
            "Total Reject",
            f"{total_reject:,.0f} pcs"
        )

        col4, col5 = st.columns(2)

        col4.metric(
            "Output Baik",
            f"{total_output:,.0f} pcs"
        )

        col5.metric(
            "Pencapaian Target",
            f"{capaian:.2f}%"
        )

        st.divider()

        # Grafik hasil produksi
        st.subheader("Grafik Target dan Realisasi")

        grafik_laporan = df.groupby("Tanggal")[
            ["Target Shift (pcs)", "Realisasi (pcs)"]
        ].sum()

        st.line_chart(grafik_laporan)

        st.divider()

        # Analisis hasil produksi
        st.subheader("Analisis Produksi")

        selisih = total_target - total_realisasi

        st.write(
            f"Selisih target dan realisasi: **{selisih:,.0f} pcs**"
        )

        if capaian >= 100:
            st.success(
                "Produksi telah mencapai atau melampaui target."
            )
        else:
            st.warning(
                "Produksi belum mencapai target yang ditetapkan."
            )

        st.write(
            f"Jumlah catatan produksi: {len(df):,} data."
        )

        st.info(
            "Laporan dihitung berdasarkan data pada "
            "sheet Laporan_Produksi."
        )


    
    elif menu == "Laporan Per Shift":

        st.header("Laporan Per Shift")

        st.write(
            "Perbandingan hasil produksi berdasarkan shift kerja."
        )

        st.divider()

        # Mengelompokkan data berdasarkan shift
        laporan_shift = df.groupby("Shift").agg(
            Jumlah_Jadwal=("Shift", "count"),
            Total_Target=("Target Shift (pcs)", "sum"),
            Total_Realisasi=("Realisasi (pcs)", "sum"),
            Total_Reject=("Reject (pcs)", "sum"),
            Output_Baik=("Output Baik (pcs)", "sum")
        ).reset_index()

        # Menghitung persentase pencapaian
        laporan_shift["Pencapaian (%)"] = (
            laporan_shift["Total_Realisasi"]
            / laporan_shift["Total_Target"].replace(0, float("nan"))
            * 100
        ).fillna(0)

        st.subheader("Ringkasan Produksi Per Shift")

        st.dataframe(
            laporan_shift,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        # Grafik perbandingan
        st.subheader("Grafik Target dan Realisasi Per Shift")

        grafik_shift = laporan_shift.set_index("Shift")[
            ["Total_Target", "Total_Realisasi"]
        ]

        st.bar_chart(grafik_shift)

        st.divider()

        # Grafik reject
        st.subheader("Jumlah Produk Reject Per Shift")

        grafik_reject = laporan_shift.set_index("Shift")[
            ["Total_Reject"]
        ]

        st.bar_chart(grafik_reject)

        st.info(
            "Laporan ini digunakan untuk membandingkan "
            "kinerja produksi setiap shift."
        )

    # ======================================
    # 9. FOOTER
    # ======================================

    st.divider()

    st.markdown("""
    <div style="text-align: center; color: #526477; padding: 10px;">
        <b>PT Cup Plastik Nusantara</b><br>
        Sistem Informasi Produksi dan Penjadwalan<br>
        <small>Manufacturing Management System</small>
    </div>
    """, unsafe_allow_html=True)

else:

    st.error(
        "File Excel tidak ditemukan. "
        "Pastikan file berada dalam folder yang sama dengan app.py."
    )
