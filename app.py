import streamlit as st
import joblib
import numpy as np

# 1. Sayfa Genişlik ve Başlık Ayarı
st.set_page_config(page_title="Kalp Sağlığı Analizi", layout="centered")

# Sayfa Başlığı
st.markdown("<h1 style='text-align: center; color: #e74c3c;'>❤️ Kalp Hastalığı Risk Tahmini</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center;'>Lütfen analiz için aşağıdaki bilgileri doldurunuz.</p>", unsafe_allow_html=True)
st.write("---")

# 2. Modelleri Yükle
try:
    model = joblib.load("kalp_model.pkl")
    scaler = joblib.load("scaler.pkl")
except:
    st.error("⚠️ HATA: 'kalp_model.pkl' veya 'scaler.pkl' dosyaları bulunamadı!")

# 3. Form Düzeni (Sütunlar Kullanarak)
with st.container():
    col1, col2 = st.columns(2)

    with col1:
        age = st.number_input("Yaş", 1, 120, 50)
        sex = st.selectbox("Cinsiyet", ["Erkek", "Kadın"])
        cp = st.selectbox("Göğüs Ağrısı Tipi", [0, 1, 2, 3], help="0: Tipik, 1: Atipik, 2: Ağrısız, 3: Asemptomatik")
        trestbps = st.number_input("Dinlenme Kan Basıncı (mm Hg)", 50, 250, 120)
        chol = st.number_input("Kolesterol (mg/dl)", 100, 600, 200)
        fbs = st.selectbox("Açlık Kan Şekeri > 120 mg/dl", ["Hayır", "Evet"])

    with col2:
        restecg = st.selectbox("EKG Sonucu", [0, 1, 2])
        thalach = st.number_input("Maksimum Kalp Atışı", 50, 220, 150)
        exang = st.selectbox("Egzersize Bağlı Anjin", ["Hayır", "Evet"])
        oldpeak = st.number_input("ST Depresyonu (Oldpeak)", 0.0, 10.0, 1.0)
        slope = st.selectbox("ST Segment Eğimi", [0, 1, 2])
        ca = st.selectbox("Büyük Damar Sayısı", [0, 1, 2, 3, 4])
        thal = st.selectbox("Thal Değeri", [0, 1, 2, 3])

# Sayısal Dönüştürmeler
sex_val = 1 if sex == "Erkek" else 0
fbs_val = 1 if fbs == "Evet" else 0
exang_val = 1 if exang == "Evet" else 0

st.write("---")

# 4. TAHMİN BUTONU (Ortalanmış)
_, col_btn, _ = st.columns([1, 1, 1])
with col_btn:
    submit = st.button("🔍 ANALİZ ET", use_container_width=True)

if submit:
    # 16 sütunluk veri (Hata vermemesi için sonuna 3 tane 0 ekledik)
    input_list = [age, sex_val, cp, trestbps, chol, fbs_val, restecg, thalach, exang_val, oldpeak, slope, ca, thal, 0, 0, 0]
    input_data = np.array([input_list])
    
    # Ölçekleme ve Tahmin
    input_data_scaled = scaler.transform(input_data)
    prediction = model.predict(input_data_scaled)
    
    # Sonuç Paneli
    st.markdown("### Sonuç Analizi")
    if prediction[0] == 1:
        st.error("🚨 DİKKAT: Veriler kalp hastalığı riski taşıdığınızı gösteriyor. Bir uzmana görünmeniz önerilir.")
    else:
        st.success("✨ HARİKA: Analiz sonucunda kalp hastalığı riski düşük çıktı. Sağlıklı yaşamaya devam!")

st.markdown("---")
st.caption("Bu uygulama ZeynepTekin-DS tarafından geliştirilmiştir.")