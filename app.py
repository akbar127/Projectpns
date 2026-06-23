import streamlit as st
import numpy as np
import joblib # Jika model disimpan sebagai file .pkl
import matplotlib.pyplot as plt

# Konfigurasi Halaman harus paling atas
st.set_page_config(page_title="Dashboard Prediksi Keuntungan", page_icon="📈", layout="wide")

# 1. Load Model (Contoh model regresi minggu ke-4)
model = joblib.load('model_fix.pkl')

# Header Utama
st.markdown("<h1 style='text-align: center; color: #2e7bcf;'>📈 Dashboard Simulasi Keuntungan</h1>", unsafe_allow_html=True)
st.markdown("---")

# 2. UI Interaksi

# Profile Card di Sidebar
st.sidebar.markdown("""
<div style="border: 1px solid #2e7bcf; border-radius: 10px; padding: 15px; background-color: rgba(46, 123, 207, 0.1); text-align: center; margin-bottom: 20px;">
    <h3 style="margin: 0; color: #2e7bcf; font-family: sans-serif;">Fatwabith Akbar</h3>
    <p style="margin: 5px 0 0 0; font-size: 14px; opacity: 0.8;">NPM: 2313020014</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("## 🎛️ Input Kebijakan")
st.sidebar.info("Sesuaikan nilai slider di bawah untuk melihat prediksi keuntungan.")
iklan = st.sidebar.slider("Biaya Iklan (Juta)", 0, 50, 10)
diskon = st.sidebar.slider("Diskon (%)", 0, 20, 5)

# 3. Prediksi (Logika What-If)
# Mengubah input slider menjadi format matriks X [Samples, Features]
input_data = np.array([[iklan, diskon]])
prediksi = model.predict(input_data)[0]

# 4. Tampilkan
col1, col2 = st.columns([1, 1.5])

with col1:
    st.subheader("📊 Hasil Simulasi")
    
    # Hitung selisih
    delta = prediksi - 100
    delta_color = "#4CAF50" if delta >= 0 else "#F44336"
    delta_icon = "↑" if delta >= 0 else "↓"
    
    # Custom HTML Card Putih
    card_html = f"""
    <div style="background-color: white; padding: 20px; border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.3);">
        <p style="color: #666666; font-size: 14px; margin-bottom: 0px;">Prediksi Keuntungan</p>
        <h2 style="color: #1e1e1e; margin-top: 5px; margin-bottom: 5px; font-size: 32px;">Rp {prediksi:.2f} Juta</h2>
        <p style="color: {delta_color}; font-weight: bold; margin-bottom: 15px; font-size: 16px;">
            {delta_icon} {abs(delta):.2f} Juta
        </p>
        <div style="background-color: #e8f5e9; border-left: 5px solid #4CAF50; padding: 10px; border-radius: 4px; color: #2e7d32; font-size: 14px;">
            Berdasarkan input: Iklan = {iklan}, Diskon = {diskon}
        </div>
    </div>
    """
    st.markdown(card_html, unsafe_allow_html=True)
    
with col2:
    st.subheader("📈 Perbandingan Keuntungan")
    fig, ax = plt.subplots(figsize=(8, 4))
    # Logika grafik perbandingan baseline vs intervensi
    bars = ax.bar(['Baseline', 'Skenario Baru'], [100, prediksi], color=['#cccccc', '#2e7bcf'])
    
    # Mempercantik grafik
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.set_ylabel("Keuntungan (Juta Rupiah)", fontweight='bold')
    ax.grid(axis='y', linestyle='--', alpha=0.7)
    
    # Menambahkan nilai di atas bar
    for bar in bars:
        yval = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2, yval + 2, f'Rp {yval:.2f}', ha='center', va='bottom', fontweight='bold')

    st.pyplot(fig)