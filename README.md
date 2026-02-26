# 📊 Deloitte-Data Analyst

[![Python](https://img.shields.io/badge/Python-3.11-blue)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28-red)](https://streamlit.io/)
[![Ollama](https://img.shields.io/badge/Ollama-Mistral%20%7C%20Llama2-green)](https://ollama.ai/)

## 📋 Deskripsi Proyek
Proyek ini merupakan solusi analisis data telemetri untuk klien Daikibo, sebuah perusahaan manufaktur dengan 4 pabrik di Tokyo, Osaka, Berlin, dan Shenzhen. Tujuan utama adalah mengidentifikasi lokasi dan jenis mesin dengan tingkat kerusakan tertinggi selama periode Mei 2021.

## ✨ Fitur Utama
- ✅ **Data Processing**: Load dan preprocessing data telemetri JSON
- ✅ **Analytics**: Perhitungan downtime per pabrik dan per jenis mesin
- ✅ **Visualisasi**: Chart interaktif dengan Plotly
- ✅ **Dashboard**: Streamlit dashboard dengan filter interaktif
- ✅ **AI Insights**: Local LLM (Mistral/Llama2) untuk analisis otomatis
- ✅ **Export Ready**: Layout dioptimalkan untuk screenshot

## 🏗️ Struktur Proyek
```
Deloitte-Data Analyst/
├── src/                    # Source code utama
│   ├── app.py              # Main Streamlit application
│   ├── data_loader.py      # Data loading & preprocessing
│   ├── analyzer.py         # Business logic & metrics
│   ├── visualizer.py       # Plotly charts
│   └── ai_assistant.py     # Ollama integration
├── data/                   # Data telemetri JSON
├── notebooks/              # Jupyter notebooks (eksplorasi)
├── scripts/                # Utility scripts
├── docs/                    # Dokumentasi tambahan
├── outputs/                 # Screenshots dan reports
├── requirements.txt        # Dependency management
├── .gitignore              # Git ignore rules
└── README.md               # Dokumentasi utama
```

## 🚀 Cara Install dan Menjalankan

### Prasyarat
- Python 3.11 atau lebih baru
- Ollama (https://ollama.ai)
- Git

### Langkah-langkah Instalasi

1. **Clone repository**
```bash
git clone https://github.com/burhanudinera2018/Deloitte-Data-Analyst.git
cd Deloitte-Data-Analyst
```
2. **Buat dan aktivasi virtual environment**   
```bash
# Linux/Mac
python3 -m venv venv_deloitte
source venv_deloitte/bin/activate

# Windows
# python -m venv venv_deloitte
# .\venv_deloitte\Scripts\activate
```

3. **Install dependencies**
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

4. **Setup Ollama**
```bash
# Terminal 1: Jalankan Ollama service
ollama serve

# Terminal 2: Download model
ollama pull mistral:latest  # atau llama2:latest
```

5. **Jalankan aplikasi**
```bash
streamlit run src/app.py --server.port 8502
```

6. **Buka browser**
```
http://localhost:8502
```
<img width="1280" height="760" alt="deloitte_1" src="https://github.com/user-attachments/assets/2dad3bde-1b77-4715-97ab-0928a587d3bf" />

## 📊 Cara Menggunakan Dashboard

1. **Identifikasi Pabrik Terburuk**
   - Lihat chart pertama "Waktu Henti per Pabrik"
   - Bar tertinggi menunjukkan pabrik dengan kerusakan terbanyak

2. **Filter Detail Pabrik**
   - Klik bar di chart pertama atau pilih dari dropdown
   - Chart kedua akan otomatis menampilkan data mesin di pabrik tersebut

3. **Generate AI Insights**
   - Di sidebar, klik tombol "Generate Insights"
   - AI akan menganalisis data dan memberikan rekomendasi

4. **Ambil Screenshot**
   - Klik tombol "Screenshot Siap" di sidebar
   - Screenshot seluruh dashboard untuk dokumentasi

## 🤖 AI Assistant dengan Local LLM

Proyek ini menggunakan Ollama untuk menjalankan Large Language Model secara lokal:
- **Model**: Mistral 7B (default) atau Llama 2
- **Privasi**: Semua data tetap di lokal, tidak dikirim ke cloud
- **Auto-detection**: Mendeteksi model yang tersedia di sistem
- **Bahasa**: Output dalam Bahasa Indonesia

## 📝 Hasil Analisis

Berdasarkan data telemetri Mei 2021:
- **Pabrik dengan kerusakan tertinggi**: [Hasil akan muncul di dashboard]
- **Mesin paling bermasalah**: [Hasil akan muncul di dashboard]
- **Total downtime**: [Hasil akan muncul di dashboard]

## 🛠️ Teknologi yang Digunakan

| Teknologi | Versi | Kegunaan |
|-----------|-------|----------|
| Python | 3.11 | Base language |
| Streamlit | 1.28 | Dashboard framework |
| Pandas | 2.0.3 | Data processing |
| Plotly | 5.15 | Interactive visualizations |
| Ollama | - | Local LLM runner |
| Mistral/Llama2 | - | Language models |

## 📄 Lisensi

Proyek ini dibuat untuk keperluan tugas analisis data.

## 👨‍💻 Author

**Burhanudin Badiuzaman**  
Data Analyst

## 🙏 Acknowledgments

- Data telemetri disediakan oleh Daikibo
- Dibantu dengan Local LLM untuk analisis insights
- Terima kasih kepada tim teknologi Daikibo atas data yang diberikan

---
*"Memberikan kekuatan AI untuk analitik data, tanpa mengorbankan privasi dan kontrol atas data Anda"*
