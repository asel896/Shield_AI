# 🛡️ Shield AI — Tehdit Analizi Sistemi

SMS ve e-posta tehditlerini gerçek zamanlı analiz eden, Gemini AI destekli güvenlik uygulaması.

## 📁 Proje Yapısı

```
shield_ai/
├── app.py            → Ana Streamlit uygulaması (giriş noktası)
├── config.py         → Sayfa CSS ve tema ayarları
├── models.py         → Veri sınıfları (Bulgu) ve ML modeli
├── analyzers.py      → Tüm analiz katmanları (URL, karakter, sosyal mühendislik vb.)
├── llm_service.py    → Google Gemini AI entegrasyonu
├── database.py       → SQLite veritabanı işlemleri
├── ui_components.py  → HTML render bileşenleri
├── requirements.txt  → Python bağımlılıkları
└── README.md         → Bu dosya
```

## 🚀 Kurulum

```bash
# Bağımlılıkları kur
pip install -r requirements.txt

# Uygulamayı başlat
streamlit run app.py
```

## 🔑 API Anahtarları

Sidebar üzerinden ya da ortam değişkeni olarak girin:

| Değişken | Kullanım |
|---|---|
| `GEMINI_API_KEY` | Gemini 2.0 Flash AI yorumu |
| `GOOGLE_SAFE_BROWSING_API_KEY` | Gerçek zamanlı URL tehlike kontrolü |

```bash
export GEMINI_API_KEY="your-key-here"
export GOOGLE_SAFE_BROWSING_API_KEY="your-key-here"
```

## 📊 Özellikler

- **AI + Kural Motoru**: TF-IDF + Random Forest ile ML tabanlı spam tespiti
- **Çok Katmanlı Analiz**: URL, karakter, sosyal mühendislik, gönderici doğrulama
- **Gemini AI Yorumu**: Teknik bilgisi olmayan kullanıcılara sade Türkçe açıklama
- **Hızlı URL Kontrol**: Ana sayfada tek kutuda URL güvenlik taraması
- **Gerçek Zamanlı URL Tarama**: Google Safe Browsing API entegrasyonu
- **Analiz Geçmişi**: SQLite ile tüm analizler kaydedilir

## 🗂️ Veri Seti

`TurkishSMSCollection.csv` dosyası proje dizininde olmalı (kolon ayracı `;`):
- `Message`: SMS metni
- `GroupText`: Etiket (örn. `Spam`, `Normal`)