import streamlit as st
import pandas as pd
from sklearn.preprocessing import LabelEncoder

st.set_page_config(
    page_title="Encoding dan Decoding",
    layout="wide"
)

st.title("Program Encoding dan Decoding")

st.write("""
Aplikasi ini digunakan untuk mengubah data kategorikal menjadi data numerik (Encoding)
dan mengembalikannya lagi ke bentuk semula (Decoding).
""")

# Dataset
data = pd.DataFrame({

    "Kategori": [

        "Mahasiswa",

        "Dosen",

        "Staff",

        "Mahasiswa",

        "Dosen",

        "Staff"

    ]

})

encoder = LabelEncoder()

data["Encoding"] = encoder.fit_transform(data["Kategori"])

# Menampilkan dataset

st.subheader("Dataset")

st.dataframe(
    data,
    use_container_width=True
)

# Input user

st.subheader("Encoding")

opsi = st.selectbox(

    "Pilih kategori",

    encoder.classes_

)

if st.button("Lakukan Encoding"):

    hasil = encoder.transform([opsi])[0]

    st.success(

        f"Hasil Encoding : {hasil}"

    )

# Decoding

st.subheader("Decoding")

angka = st.number_input(

    "Masukkan angka",

    min_value=0,

    max_value=len(encoder.classes_)-1,

    step=1

)

if st.button("Lakukan Decoding"):

    hasil = encoder.inverse_transform([angka])[0]

    st.success(

        f"Hasil Decoding : {hasil}"

    )

# Mapping

st.subheader("Mapping")

mapping = pd.DataFrame({

    "Kategori": encoder.classes_,

    "Kode": range(len(encoder.classes_))

})

st.table(mapping)

# Penjelasan

with st.expander("ℹ️ Penjelasan"):

    st.write("""

Encoding:

Mengubah data kategorikal menjadi angka.

Decoding:

Mengubah angka menjadi data kategorikal.

Contoh:

Dosen → 0

Mahasiswa → 1

Staff → 2

""")