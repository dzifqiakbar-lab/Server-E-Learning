import streamlit as st

st.set_page_config(page_title="ARKOM Analyzer", page_icon="🖥️", layout="wide")

# ----------------------------------------------------------------------------
# DATA SIMULASI
# ----------------------------------------------------------------------------
STUDI_KASUS = "Server E-Learning"

SKENARIO = {
    "Contoh dashboard": {"CPU": 65, "RAM": 92, "Storage I/O": 38, "Jaringan": 45},
    "Ringan": {"CPU": 20, "RAM": 30, "Storage I/O": 15, "Jaringan": 20},
    "Sedang": {"CPU": 65, "RAM": 75, "Storage I/O": 50, "Jaringan": 50},
    "Berat": {"CPU": 95, "RAM": 90, "Storage I/O": 88, "Jaringan": 85},
}

SPEK_AWAL = [
    {"Komponen": "CPU", "Spesifikasi": "Intel Core i5-12400"},
    {"Komponen": "Arsitektur", "Spesifikasi": "x86-64"},
    {"Komponen": "Core / Thread", "Spesifikasi": "6 / 12"},
    {"Komponen": "Clock", "Spesifikasi": "2,5 - 4,4 GHz"},
    {"Komponen": "Cache L1", "Spesifikasi": "Per core: 32 KB instruksi + 48 KB data"},
    {"Komponen": "Cache L2", "Spesifikasi": "7,5 MB total"},
    {"Komponen": "Cache L3", "Spesifikasi": "18 MB"},
    {"Komponen": "RAM", "Spesifikasi": "8 GB DDR4"},
    {"Komponen": "Storage", "Spesifikasi": "SSD NVMe 512 GB"},
    {"Komponen": "Kecepatan baca/tulis", "Spesifikasi": "3.000 / 2.000 MB/s (simulasi)"},
    {"Komponen": "GPU", "Spesifikasi": "Integrated graphics"},
]

ALTERNATIF = [
    {"Nama": "A - Awal", "CPU": "Intel Core i5-12400", "Core": 6, "RAM (GB)": 8,
     "SSD (GB)": 512, "Biaya": 8_500_000},
    {"Nama": "B - Upgrade", "CPU": "Intel Core i5-12400", "Core": 6, "RAM (GB)": 16,
     "SSD (GB)": 1024, "Biaya": 9_500_000},
    {"Nama": "C - Premium", "CPU": "Intel Core i7-12700", "Core": 12, "RAM (GB)": 32,
     "SSD (GB)": 1024, "Biaya": 14_500_000},
]

INTERCONNECT = [
    {"Interconnection": "Memory bus", "Fungsi": "CPU - RAM (DDR4 dual channel)"},
    {"Interconnection": "PCIe", "Fungsi": "GPU / SSD NVMe"},
    {"Interconnection": "SATA", "Fungsi": "SSD SATA / HDD"},
    {"Interconnection": "USB", "Fungsi": "Perangkat input/output"},
    {"Interconnection": "Ethernet", "Fungsi": "Komunikasi jaringan"},
]

PENYEBAB = {
    "CPU": "Banyak proses login, kuis, dan query database berjalan bersamaan.",
    "RAM": "Data aktif, sesi pengguna, dan cache database melebihi kapasitas RAM.",
    "Storage I/O": "Akses baca/tulis materi dan pengumpulan tugas sangat sering.",
    "Jaringan": "Banyak pengguna mengunduh/streaming materi pada waktu yang sama.",
}
DAMPAK = {
    "CPU": "Respons melambat dan antrean proses meningkat.",
    "RAM": "Sistem melakukan paging/swap sehingga akses data jadi lambat.",
    "Storage I/O": "Waktu muat materi lama dan throughput menurun.",
    "Jaringan": "Latensi naik, halaman lambat dimuat, koneksi dapat terputus.",
}
SARAN = {
    "CPU": "Gunakan CPU dengan core lebih banyak atau aktifkan load balancing.",
    "RAM": "Evaluasi paging dan pertimbangkan penambahan kapasitas RAM.",
    "Storage I/O": "Gunakan SSD NVMe, tambahkan caching, atau pisahkan storage materi.",
    "Jaringan": "Tingkatkan bandwidth, gunakan CDN atau kompresi konten.",
}


# ----------------------------------------------------------------------------
# FUNGSI BANTU
# ----------------------------------------------------------------------------
def rupiah(nilai):
    return "Rp" + f"{nilai:,.0f}".replace(",", ".")


def klasifikasi(persen):
    """Percabangan: 0-69 Normal, 70-84 Warning, 85-100 Critical."""
    if persen >= 85:
        return "Critical"
    elif persen >= 70:
        return "Warning"
    else:
        return "Normal"


def tampilkan_status(nama, persen):
    status = klasifikasi(persen)
    if status == "Critical":
        st.error(f"{nama}: {persen}% - Critical (potensi bottleneck)")
    elif status == "Warning":
        st.warning(f"{nama}: {persen}% - Warning")
    else:
        st.success(f"{nama}: {persen}% - Normal")
    return status


def cek_konfigurasi(k, anggaran, ram, storage, core):
    memenuhi = {
        "RAM": k["RAM (GB)"] >= ram,
        "Storage": k["SSD (GB)"] >= storage,
        "Core": k["Core"] >= core,
        "Anggaran": k["Biaya"] <= anggaran,
    }
    return memenuhi


def footer():
    st.divider()
    st.caption(f"Developed by {nama} | {nim} | Python & Streamlit")


# ----------------------------------------------------------------------------
# SIDEBAR
# ----------------------------------------------------------------------------
st.sidebar.title("ARKOM ANALYZER")
st.sidebar.subheader("Identitas mahasiswa")
nama = st.sidebar.text_input("Nama", value="ADE IRAWAN")
nim = st.sidebar.text_input("NIM", value="261011400059")
kelas = st.sidebar.text_input("Kelas", value="")
st.sidebar.caption("Teknik Informatika S-1 | Universitas Pamulang")

st.sidebar.write("Menu")
menu = st.sidebar.radio(
    "Menu",
    ["Dashboard", "Kebutuhan Sistem", "Spesifikasi Hardware", "I/O dan Interconnection",
     "Analisis Performa", "Bottleneck", "Alternatif Arsitektur", "Rekomendasi"],
    label_visibility="collapsed",
)

st.sidebar.divider()
st.sidebar.subheader("Pengaturan kebutuhan sistem")
anggaran = st.sidebar.number_input("Anggaran (Rp)", min_value=0, value=10_000_000, step=500_000)
pengguna = st.sidebar.number_input("Jumlah pengguna bersamaan (estimasi)", min_value=1, value=100, step=10)
req_ram = st.sidebar.number_input("Kebutuhan RAM (GB)", min_value=1, value=12, step=1)
req_storage = st.sidebar.number_input("Kebutuhan storage (GB)", min_value=1, value=500, step=50)
req_core = st.sidebar.number_input("Kebutuhan core CPU", min_value=1, value=6, step=1)
pilihan_skenario = st.sidebar.selectbox(
    "Skenario pengujian", list(SKENARIO.keys()) + ["Input manual"]
)

if pilihan_skenario == "Input manual":
    st.sidebar.caption("Input persentase penggunaan hardware")
    usage = {
        "CPU": st.sidebar.slider("CPU (%)", 0, 100, 65),
        "RAM": st.sidebar.slider("RAM (%)", 0, 100, 92),
        "Storage I/O": st.sidebar.slider("Storage I/O (%)", 0, 100, 38),
        "Jaringan": st.sidebar.slider("Jaringan (%)", 0, 100, 45),
    }
else:
    usage = SKENARIO[pilihan_skenario]

kelas_tampil = kelas if kelas.strip() else "-"

# ----------------------------------------------------------------------------
# HEADER
# ----------------------------------------------------------------------------
st.title("Computer Architecture Analyzer")
st.caption(f"Project Akhir Arsitektur dan Organisasi Komputer | {STUDI_KASUS}")
st.info("Seluruh angka performa, spesifikasi contoh dan harga adalah data simulasi, "
        "bukan monitoring langsung.")

# ----------------------------------------------------------------------------
# HALAMAN
# ----------------------------------------------------------------------------
if menu == "Dashboard":
    st.subheader(f"{nama} | {nim}")
    st.write(f"Kelas: {kelas_tampil} | Mode: Mandiri | Skenario: {pilihan_skenario}")
    st.write(f"Workload: Memory & I/O-intensive | Anggaran: {rupiah(anggaran)}")

    kolom = st.columns(4)
    for kol, (k, v) in zip(kolom, usage.items()):
        kol.metric(k, f"{v}%")
        kol.progress(v / 100)

    st.subheader("Grafik performa hardware")
    st.bar_chart({"Penggunaan (%)": usage})

    st.subheader("Hasil analisis")
    for k, v in usage.items():
        tampilkan_status(k, v)

elif menu == "Kebutuhan Sistem":
    st.subheader("Identifikasi kebutuhan sistem")
    st.table([
        {"Parameter": "Studi kasus", "Kebutuhan": STUDI_KASUS},
        {"Parameter": "Pengguna bersamaan", "Kebutuhan": str(pengguna)},
        {"Parameter": "Workload", "Kebutuhan": "Memory & I/O-intensive"},
        {"Parameter": "Anggaran", "Kebutuhan": rupiah(anggaran)},
        {"Parameter": "RAM minimum", "Kebutuhan": f"{req_ram} GB"},
        {"Parameter": "Storage minimum", "Kebutuhan": f"{req_storage} GB"},
        {"Parameter": "Core minimum", "Kebutuhan": str(req_core)},
    ])
    st.write("Sistem melayani login, akses materi, pengumpulan tugas, kuis, dan query database.")
    st.write("RAM menyimpan data aktif, CPU memproses permintaan, dan storage menangani baca/tulis.")
    st.caption("Estimasi kebutuhan kapasitas ditentukan manual; jumlah pengguna tidak "
               "otomatis menentukan kapasitas.")

elif menu == "Spesifikasi Hardware":
    st.subheader("Spesifikasi konfigurasi awal")
    st.table(SPEK_AWAL)
    st.write("Cache L1 paling dekat dengan core, L2 menyimpan data tambahan, dan L3 "
             "umumnya dibagi antarcore.")

elif menu == "I/O dan Interconnection":
    st.subheader("Hubungan antar komponen")
    st.graphviz_chart("""
    digraph G {
        CPU -> "Memory bus";
        CPU -> Cache;
        CPU -> "PCIe (backbone)";
        "Memory bus" -> RAM;
        "PCIe (backbone)" -> GPU;
        "PCIe (backbone)" -> Chipset;
        Chipset -> "PCIe/NVMe";
        "PCIe/NVMe" -> SSD;
        Chipset -> USB;
        Chipset -> SATA;
        Chipset -> Jaringan;
    }
    """)
    st.table(INTERCONNECT)
    st.caption("Diagram menunjukkan topologi sebuah kerja motherboard.")

elif menu == "Analisis Performa":
    st.subheader("Analisis performa")
    kolom = st.columns(4)
    for kol, (k, v) in zip(kolom, usage.items()):
        kol.metric(k, f"{v}%")
        kol.progress(v / 100)

    st.subheader("Grafik performa hardware")
    st.bar_chart({"Penggunaan (%)": usage})

    st.subheader("Perbandingan tiga skenario")
    tabel = []
    for nm in ["Ringan", "Sedang", "Berat"]:
        s = SKENARIO[nm]
        tabel.append({"Skenario": nm, "CPU": f"{s['CPU']}%", "RAM": f"{s['RAM']}%",
                      "Storage I/O": f"{s['Storage I/O']}%",
                      "Status tertinggi": klasifikasi(max(s["CPU"], s["RAM"], s["Storage I/O"]))})
    st.table(tabel)
    st.line_chart({
        "CPU": [SKENARIO[n]["CPU"] for n in ["Ringan", "Sedang", "Berat"]],
        "RAM": [SKENARIO[n]["RAM"] for n in ["Ringan", "Sedang", "Berat"]],
        "Storage I/O": [SKENARIO[n]["Storage I/O"] for n in ["Ringan", "Sedang", "Berat"]],
    })
    st.caption("Urutan sumbu X: Ringan, Sedang, Berat. Beban berat menaikkan seluruh komponen.")

elif menu == "Bottleneck":
    st.subheader("Deteksi potensi bottleneck")
    ada_critical = []
    for k, v in usage.items():
        status = tampilkan_status(k, v)
        if status != "Normal":
            st.write(SARAN[k])
        if status == "Critical":
            ada_critical.append(k)
    st.caption("Ambang simulasi: 0-69% Normal, 70-84% Warning, 85-100% Critical. "
               "Validasi dengan pengujian nyata sebelum upgrade.")
    if ada_critical:
        st.write("Dampak potensial: respons melambat, antrean proses meningkat, "
                 "dan throughput dapat turun.")

    st.subheader("Hasil tiga skenario pengujian")
    for nm in ["Ringan", "Sedang", "Berat"]:
        s = SKENARIO[nm]
        with st.expander(f"Skenario {nm}", expanded=(nm == "Berat")):
            for k in ["CPU", "RAM", "Storage I/O"]:
                status = klasifikasi(s[k])
                st.markdown(f"**{k}: {s[k]}% - {status}**")
                if status == "Normal":
                    st.write("Penyebab: beban masih wajar. Dampak: tidak ada. "
                             "Rekomendasi: pertahankan dan lakukan pemantauan berkala.")
                else:
                    st.write(f"Penyebab: {PENYEBAB[k]}")
                    st.write(f"Dampak: {DAMPAK[k]}")
                    st.write(f"Rekomendasi: {SARAN[k]}")
    st.caption("Ambang ini bukan bukti pasti bottleneck perangkat nyata.")

elif menu == "Alternatif Arsitektur":
    st.subheader("Perbandingan alternatif")
    tabel = []
    for k in ALTERNATIF:
        sesuai = "Sesuai" if k["Biaya"] <= anggaran else "Melebihi anggaran"
        tabel.append({"Nama": k["Nama"], "CPU": k["CPU"], "Core": k["Core"],
                      "RAM (GB)": k["RAM (GB)"], "SSD (GB)": k["SSD (GB)"],
                      "Biaya": rupiah(k["Biaya"]), "Status anggaran": sesuai})
    st.table(tabel)
    st.bar_chart({"Biaya (Rp)": {k["Nama"]: k["Biaya"] for k in ALTERNATIF}})
    st.write("A lebih ekonomis, B menyediakan kapasitas RAM dan storage lebih besar dengan "
             "CPU tetap sama, C paling kuat namun biayanya tertinggi.")

elif menu == "Rekomendasi":
    st.subheader("Rekomendasi solusi")
    for k, v in usage.items():
        tampilkan_status(k, v)
        if klasifikasi(v) != "Normal":
            st.write(SARAN[k])

    # pilih konfigurasi: murah yang memenuhi semua syarat
    lolos = []
    sebagian = []
    for k in ALTERNATIF:
        cek = cek_konfigurasi(k, anggaran, req_ram, req_storage, req_core)
        if all(cek.values()):
            lolos.append(k)
        elif cek["Anggaran"]:
            sebagian.append((sum(cek.values()), k))

    st.divider()
    if lolos:
        terpilih = min(lolos, key=lambda x: x["Biaya"])
        st.success(f"Konfigurasi terpilih: {terpilih['Nama']}")
        st.write(f"CPU: {terpilih['CPU']}")
        st.write(f"RAM: {terpilih['RAM (GB)']} GB")
        st.write(f"Storage: {terpilih['SSD (GB)']} GB")
        st.write(f"Total biaya: {rupiah(terpilih['Biaya'])}")
        st.write(f"Sisa anggaran: {rupiah(anggaran - terpilih['Biaya'])}")
        st.write("Alasan: memenuhi seluruh batas kapasitas dengan biaya terendah.")
    elif sebagian:
        sebagian.sort(key=lambda x: x[0], reverse=True)
        terpilih = sebagian[0][1]
        st.warning(f"Tidak ada konfigurasi yang memenuhi semua kebutuhan. "
                   f"Pilihan terdekat dalam anggaran: {terpilih['Nama']}")
        st.write(f"RAM: {terpilih['RAM (GB)']} GB | Storage: {terpilih['SSD (GB)']} GB | "
                 f"Core: {terpilih['Core']} | Biaya: {rupiah(terpilih['Biaya'])}")
    else:
        termurah = min(k["Biaya"] for k in ALTERNATIF)
        st.error(f"Anggaran tidak cukup. Biaya konfigurasi termurah: {rupiah(termurah)}.")
    st.caption("Pastikan kapasitas performa dengan uji nyata sebelum pembelian.")

footer()