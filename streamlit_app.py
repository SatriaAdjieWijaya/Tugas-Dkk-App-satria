import streamlit as st

st.title("Aplikasi Genshin Input & Output")

st.write("Program ini menampilkan info karakter dan menghitung damage sederhana.")

# INPUT karakter
nama = st.text_input("Masukkan nama karakter (contoh: Diluc, Venti, Nahida):")

# OUTPUT karakter
if nama:
    low = nama.lower()
    if low == "diluc":
        st.write("Diluc adalah karakter **Pyro** dengan senjata **Claymore**.")
    elif low == "venti":
        st.write("Venti adalah karakter **Anemo** dengan senjata **Bow**.")
    elif low == "nahida":
        st.write("Nahida adalah karakter **Dendro** dengan senjata **Catalyst**.")
    else:
        st.write("Karakter tidak ditemukan di database sederhana ini.")

st.write("---")
st.subheader("Kalkulator Damage Genshin Sederhana")

# INPUT angka
atk = st.number_input("Masukkan Base ATK:", min_value=0)
mult = st.number_input("Masukkan talent multiplier (contoh 2.0 untuk 200%):", min_value=0.0)

# OUTPUT damage
if st.button("Hitung Damage"):
    damage = atk * mult
    st.write(f"**Estimasi Damage:** {damage:.2f}")
