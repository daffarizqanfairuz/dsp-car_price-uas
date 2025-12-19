print("--- APLIKASI SEDANG DIMUAT ---")  # <--- Tambahkan ini di baris 1
from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

# Load model versi 2
model = joblib.load('model_cardekho_v2.pkl')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # 1. AMBIL INPUT DARI FORM
        # Kita butuh 5 data sesuai urutan training:
        # [Year, Present_Price, Kms_Driven, Fuel_Type, Transmission]
        
        tahun = int(request.form['tahun'])
        km = int(request.form['km'])
        transmisi = int(request.form['transmisi'])
        bahan_bakar = int(request.form['bahan_bakar'])
        
        # Harga Baru diinput user dalam Juta, tapi model butuh dalam Lakhs
        # Asumsi: 1 Lakh = 19 Juta Rupiah
        harga_baru_juta = float(request.form['harga_baru'])
        harga_baru_lakhs = harga_baru_juta / 19 
        
        # 2. PREDIKSI
        # Susun array sesuai urutan saat training di Colab!
        # Urutan: Year, Present_Price, Kms_Driven, Fuel_Type, Transmission
        data_input = [[tahun, harga_baru_lakhs, km, bahan_bakar, transmisi]]
        
        prediction = model.predict(data_input)
        
        # 3. KONVERSI HASIL
        # Hasil prediksi model adalah Lakhs, kita kembalikan ke Juta
        estimasi_juta = prediction[0] * 19
        
        # Format teks (misal: Rp 150.5 Juta)
        hasil_teks = f"Rp {estimasi_juta:.1f} Juta"
        
        # Kembalikan ke HTML beserta nilai-nilai input agar tidak hilang
        return render_template('index.html', 
                               hasil_teks=hasil_teks,
                               val_tahun=tahun,
                               val_km=km,
                               val_harga_baru=harga_baru_juta)
                               
    except Exception as e:
        return render_template('index.html', hasil_teks=f"Error: {e}")

if __name__ == '__main__':
    app.run(debug=True)