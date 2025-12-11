import streamlit as st

st.set_page_config(page_title="Bangun Datar", page_icon="📐")

st.title("Aplikasi perhitungan bangun datar")
st.write("Silahkan pilih menu di samping untuk memulai")

def luas_persegi(sisi):
    return sisi * sisi

def luas_segitiga(alas, tinggi):
    return 0.5 * alas * tinggi

def luas_lingkaran(jari_jari):
    return 3.14 * jari_jari * jari_jari

# Sidebar
menu = st.sidebar.selectbox("Pilih bangun datar", ("Luas Persegi", "Luas Segitiga", "Luas Lingkaran"))

if menu == "Luas Persegi":
    st.header("Luas Persegi")

    # Image
    st.image("data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAPEAAADRCAMAAAAquaQNAAAA1VBMVEX/////AAAAAAD/tbX/8PD/9PT/MTH/5eX/CQn/jo7/NTX/m5uPj4/Dw8OcnJzQ0NDt7e15eXni4uLJyck7OztDQ0PDAACcAACPAADQAACWlpbx8fF6AAAnJyd1dXVDAAC4uLjtAAA7AAAZGRkRERHiAADQ1dWqqqrDubmclZWPiYnQxMT/KSn/cHDDjIyccXGPZ2fQlZX/goLtLy/tk5N6W1t6cHA7JycyMjJnZ2e/ra1QUFDJJibJfn5DMjJ5FhZ5S0vioaHizMycICCPHh7DbGycV1dAob3mAAAC5klEQVR4nO3da1PTQBSA4XCgKpCkbSJV06aEa7Ug3hUF78L//0kmgQEG8MPWOXua5n0+sJ3JZLavkt0y0zZBAAAAAAAAAAAAAADwbT8Mo2qMwjCxfi5+RCJZNYYiXevn4kdZHFcjxYuL4sVHceOsOOo8F3nRKcepyEHH9ewV69wg6BwuORqIPKnGpyLPXM9dWnpoHRx0HngtfkSxTfHLZRdHIq+q8bXIG6cTl9/OTfG60xk31up9t7mWm1/suDtRbGOm4hn/WmxqcVIU9fXbLYqe21xNLZ4dxTYo1kSxDYo1UWyDYk0U26BYE8U2KNZEsQ2KNVFsg2JNFNugWBPFNijWRLENijVRbINiTRTboFgTxTZaVdyrJO+2tt4P64dD7QmtiyO5pa89Y1Vs+SZ6n8XDcb/0YTQafezXpjcOhuXc+URv8itp/riyvb39qX5wHOrN1bv9r5tfH+tL3v8s4iO55mflulO8c3VomEu5gMRyov4kLnlaq4uodDQYDL5EF66OlMVxLwgSb59ztd+dpuV/+Uns+Dbe/2BfHGT173mhP38vSksHp4PB1271KHX81IO7f+7H6XRXdtRfDtzdncbaM95bnMRF+XO4K/oXstf9ON8ofdvc3Ny4cL0yp7I7rBdz/eJu/apg/H00+lG/KBgr7oh3dqfj62MnkmdZLp/1Zr9lzXg/Dnrj+pLSv4wveVqrk8rPvb29X8mFmwd7SeJvc5qH3ckzijVRbINiTRTboFgTxTYo1kSxDYo1UWyDYk0U26BYE8U2KNZEsQ2KNVFsg2JNFNugWBPFNijWRLENijVRbGOG7zbO4rQaozhzfCtlU4vb9/3VrfyO8pYVp5fFWYPvNXC45uJU5Hc1/hE5dTpx7XBuilt2z5D23QlnfdXRmch5NZ6LnLmeu7o6B7c7cjb7ytVUjb+HlzOKFx/Fi6+VxS27N24ymdSl3cnE4yfRAAAAAAAAAAAAAAAAAAAAAAC4z1/bYEMvqNEwlAAAAABJRU5ErkJggg==", caption="Rumus Luas Persegi", width=300)

    # Input
    sisi = st.number_input("Masukkan panjang sisi persegi", min_value=0)
    if st.button("Hitung"):
        luas = luas_persegi(sisi)
        st.write(f"Luas persegi dengan sisi {sisi} adalah {luas}")

elif menu == "Luas Segitiga":
    st.header("Luas Segitiga")

    # Image
    st.image("data:image/jpeg;base64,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", caption="Rumus Luas Segitiga", width=300)

    # Input
    alas = st.number_input("Masukkan panjang alas segitiga", min_value=0)
    tinggi = st.number_input("Masukkan panjang tinggi segitiga", min_value=0)
    if st.button("Hitung"):
        luas = luas_segitiga(alas, tinggi)
        st.write(f"Luas segitiga dengan alas {alas} dan tinggi {tinggi} adalah {luas}")
    
elif menu == "Luas Lingkaran":
    st.header("Luas Lingkaran")

    # Image
    st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRscEZHS-Sn3oU6idg-cHH0ljH4723_xRWl2g&s", caption="Rumus Luas Lingkaran", width=300)

    # Input
    jari_jari = st.number_input("Masukkan panjang jari-jari lingkaran", min_value=0)
    if st.button("Hitung"):
        luas = luas_lingkaran(jari_jari)
        st.write(f"Luas lingkaran dengan jari-jari {jari_jari} adalah {luas}")