<div align="center">

# 🔍 SEO Toolkit

### Kapsamlı SEO Analiz Aracı

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

Web sitelerini kapsamlı şekilde analiz eden, rakip analizi yapan,
teknik SEO denetimi gerçekleştiren Python tabanlı araç.

[![Stars](https://img.shields.io/github/stars/yasar-afk/seo-kutuphane?style=social)](https://github.com/yasar-afk/seo-kutuphane/stargazers)
[![Forks](https://img.shields.io/github/forks/yasar-afk/seo-kutuphane?style=social)](https://github.com/yasar-afk/seo-kutuphane/network/members)

</div>

---

## ✨ Özellikler

| Modül | Açıklama | Durum |
|-------|----------|-------|
| 🕷️ **Web Crawler** | Siteyi tarar, tüm sayfaları indeksler | ✅ |
| 🔍 **SEO Auditor** | Meta tag, heading, içerik analizi | ✅ |
| 🏢 **Competitor Analysis** | Rakip site karşılaştırması | ✅ |
| ⚡ **PageSpeed** | Google PageSpeed API entegrasyonu | ✅ |
| 🌍 **Geo Analyzer** | Coğrafi SEO analizi | ✅ |
| 📋 **Schema Generator** | JSON-LD structured data oluşturma | ✅ |
| 🤖 **Robots.txt Parser** | Robots.txt analizi | ✅ |
| 📊 **Export** | Excel/CSV dışa aktarma | ✅ |
| 💾 **Database** | SQLite ile veri saklama | ✅ |

---

## 🚀 Hızlı Başlangıç

### Kurulum

```bash
# 1. Depoyu klonla
git clone https://github.com/yasar-afk/seo-kutuphane.git
cd seo-kutuphane

# 2. Sanal ortam oluştur
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# 3. Bağımlılıkları yükle
pip install -r requirements.txt

# 4. Konfigürasyon
cp .env.example .env
# .env dosyasını düzenle (API anahtarları)

# 5. Çalıştır
python app.py
```

### Kullanım

**Web Arayüzü:**
```bash
python app.py
# Tarayıcıda http://localhost:5000 adresini açın
```

**Python ile Programatik Kullanım:**
```python
from modules.crawler import crawl_site
from modules.auditor import audit_page
from modules.competitor import compare_sites

# Siteyi tara
pages = crawl_site("https://example.com")

# SEO denetimi
results = audit_page("https://example.com")

# Rakip analizi
comparison = compare_sites("https://mysite.com", "https://rival.com")
```

---

## 📦 Modül Detayları

### 🕷️ Crawler
- BFS (Breadth-First Search) ile site tarama
- Yapılandırılabilir derinlik ve gecikme
- Dead link tespiti
- Otomatik sitemap oluşturma

### 🔍 Auditor
- Title ve meta description analizi
- Heading hierarchy kontrolü (H1-H6)
- Image alt text denetimi
- Internal/external link analizi
- Keyword density hesaplama

### 🏢 Competitor
- Meta tag karşılaştırması
- İçerik analizi ve karşılaştırması
- Backlink karşılaştırması
- Keyword gap analysis

### ⚡ PageSpeed
- Google PageSpeed Insights API entegrasyonu
- Core Web Vitals метриklари (LCP, FID, CLS)
- Mobile/Desktop skorları
- Optimizasyon önerileri

### 🌍 Geo Analyzer
- Hreflang tag kontrolü
- Local SEO analizi
- Coğrafi hedefleme önerileri
- Dil ve bölge uyumluluğu

### 📋 Schema Generator
- JSON-LD structured data oluşturma
- Article, Product, FAQ şablonları
- Schema validation ve doğrulama

---

## 🏗️ Mimari

```
seo-kutuphane/
├── app.py                  ← Flask web uygulaması (ana giriş noktası)
├── config.py               ← Konfigürasyon ve API anahtarları
├── requirements.txt        ← Python bağımlılıkları
├── .env.example            ← Örnek konfigürasyon dosyası
│
├── modules/                ← Çekirdek modüller
│   ├── __init__.py
│   ├── crawler.py          ← Web crawler
│   ├── auditor.py          ← SEO denetimi
│   ├── competitor.py       ← Rakip analizi
│   ├── pagespeed.py        ← PageSpeed API
│   ├── geo_analyzer.py     ← Coğrafi analiz
│   ├── schema_gen.py       ← JSON-LD oluşturucu
│   ├── robots_parser.py    ← Robots.txt analizi
│   └── exporter.py         ← Excel/CSV dışa aktarma
│
├── database/               ← Veritabanı dosyaları
│   ├── schema.sql          ← Veritabanı şeması
│   └── seo_database.db     ← SQLite veritabanı
│
├── templates/              ← HTML şablonları
│   └── index.html          ← Web arayüzü
│
└── static/                 ← Statik dosyalar
    ├── app.js              ← Frontend JavaScript
    └── style.css           ← Stil dosyası
```

---

## 🔧 Konfigürasyon

`.env` dosyasında aşağıdaki ayarları yapılandırın:

```env
# Google PageSpeed Insights API Key (isteğe bağlı)
# https://developers.google.com/speed/docs/insights/v5/get-started
PAGESPEED_API_KEY=your_api_key_here

# Google Gemini API Key (isteğe bağlı, AI önerileri için)
# https://aistudio.google.com/
GEMINI_API_KEY=your_api_key_here

# Server ayarları
PORT=5000
DEBUG=True
```

---

## 🛡️ Güvenlik

- `.env` dosyası `.gitignore`'da - API anahtarlarınız güvende
- API anahtları kodda hardcoded değil
- Rate limiting mevcut
- Girdi doğrulama ve sanitizasyon

---

## 🤫 Katkıda Bulunma

Contributions are welcome! Please:

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📜 Lisans

Bu proje MIT Lisansı altında lisanslanmıştır - detaylar için [LICENSE](LICENSE) dosyasına bakın.

---

<div align="center">

**SEO Toolkit** — Web sitenizi analiz edin, rakiplerinizin önüne geçin

[![Star History Chart](https://api.star-history.com/svg?repos=yasar-afk/seo-kutuphane&type=Date)](https://star-history.com/#yasar-afk/seo-kutuphane&Date)

</div>
