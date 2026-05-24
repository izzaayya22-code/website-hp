import streamlit as st
import pandas as pd
import os

# =========================
# KONFIGURASI HALAMAN
# =========================
st.set_page_config(
    page_title="Toko HP",
    page_icon="📱",
    layout="wide"
)

# =========================
# HEADER WEBSITE
# =========================
st.title("📱 TOKO HP")
st.subheader("Katalog Smartphone Terlengkap")
st.divider()

# =========================
# MEMBACA DATA CSV
# =========================
try:
    if os.path.exists("data_hp1.csv"):

        df = pd.read_csv("data_hp1.csv")

        # Bersihkan data kosong
        df = df.dropna(subset=["foto"])

        # Ambil daftar kategori
        daftar_kategori = df["kategori"].unique()

        for kategori in daftar_kategori:

            st.header(f"📂 Kategori : {kategori.capitalize()}")

            data_kategori = df[df["kategori"] == kategori]

            cols = st.columns(4)

            for index, row in data_kategori.reset_index().iterrows():

                with cols[index % 4]:

                    # lokasi gambar dalam folder img
                    foto_path = os.path.join(
                        "img",
                        str(row["foto"]).strip()
                    )

                    if os.path.exists(foto_path):

                        st.image(
                            foto_path,
                            use_container_width=True
                        )

                    else:
                        st.warning(
                            f"Gambar '{row['foto']}' tidak ditemukan"
                        )

                    st.subheader(row["nama"])

                    # Harga
                    harga = int(row["harga"])
                    st.markdown(
                        f"### 💰 Rp {harga:,}".replace(",", ".")
                    )

                    # Stok
                    st.write(f"📦 Stok : {row['stok']}")

                    # Status
                    if str(row["status"]).lower() == "tersedia":
                        st.success("✅ Tersedia")
                    else:
                        st.error("❌ Tidak Tersedia")

            st.divider()

    else:
        st.error("File data_hp1.csv tidak ditemukan!")

except Exception as e:
    st.error(f"Terjadi kesalahan: {e}")

# =========================
# FOOTER
# =========================
st.divider()

st.subheader("📍 Hubungi Kami")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    **Alamat Toko HP:**  
    Jl. Teknologi No. 123  
    Yogyakarta, Indonesia
    """)

with col2:
    no_hp = "089519120466"

    pesan = (
        "Halo, saya tertarik membeli HP "
        "yang ada di katalog website."
    )

    link_wa = (
        f"https://wa.me/{no_hp}"
        f"?text={pesan.replace(' ', '%20')}"
    )

    st.link_button(
        "📱 Pesan Sekarang via WhatsApp",
        link_wa
    )

st.caption("© 2026 Toko HP Digital - Semua Hak Dilindungi")