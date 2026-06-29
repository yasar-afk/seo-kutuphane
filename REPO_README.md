<div align="center">

# 🔍 SEO Toolkit

### Kapsamlı SEO Analiz Aracı

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=flat&logo=flask&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat&logo=sqlite&logoColor=white)

Web sitelerini kapsamlı şekilde analiz eden, rakip analizi yapan,
teknik SEO denetimi gerçekleştiren Python tabanlı araç.

</div>

---

## 📋 Özellikler

| Modül | Açıklama |
|-------|----------|
| 🕷️ **Web Crawler** | Siteyi tarar, tüm sayfaları indeksler |
| 🔍 **SEO Auditor** | Meta tag, heading, içerik analizi |
| 🏢 **Competitor Analysis** | Rakip site karşılaştırması |
| ⚡ **PageSpeed** | Google PageSpeed API entegrasyonu |
| 🌍 **Geo Analyzer** | Coğrafi SEO analizi |
| 📋 **Schema Generator** | JSON-LD structured data oluşturma |
| 🤖 **Robots.txt Parser** | Robots.txt analizi |
| 📊 **Export** | Excel/CSV dışa aktarma |
| 💾 **Database** | SQLite ile veri saklama |

---

## 🏗️ Mimari

```
seo-toolkit/
├── app.py                  ← Flask web uygulaması
├── config.py               ← Konfigürasyon
├── requirements.txt
├── modules/
│   ├── crawler.py          ← Web crawler
│   ├── auditor.py          ← SEO denetimi
│   ├── competitor.py       ← Rakip analizi
│   ├── pagespeed.py        ← PageSpeed API
│   ├── geo_analyzer.py     ← Coğrafi analiz
│   ├── schema_gen.py       ← JSON-LD oluşturucu
│   ├── robots_parser.py    ← Robots.txt analizi
│   └── exporter.py         ← Excel/CSV dışa aktarma
├── database/
│   ├── schema.sql          ← Veritabanı şeması
│   └── seo_database.db     ← SQLite veritabanı
├── templates/
│   └── index.html          ← Web arayüzü
└── static/
    ├── app.js              ← Frontend JS
    └── style.css           ← Stil dosyası
```

---

## 🚀 Kurulum

```bash
# 1. Depoyu klonla
git clone https://github.com/yasar-afk/seo-toolkit.git
cd seo-toolkit

# 2. Sanal ortam
python -m venv venv
venv\Scripts\activate

# 3. Bagimliliklar
pip install -r requirements.txt

# 4. Konfigürasyon
cp .env.example .env
# .env dosyasını düzenle

# 5. Çalıştır
python app.py
```

---

## 🔧 Kullanım

### Web Arayüzü
```bash
python app.py
# Tarayıcıda http://localhost:5000
```

### Python ile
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

## 📦 Modüller

### 🕷️ Crawler
- BFS ile site tarama
- Configurable depth ve delay
- Dead link detection
- Sitemap oluşturma

### 🔍 Auditor
- Title, meta description analizi
- Heading hierarchy kontrolü
- Image alt text denetimi
- Internal/external link analizi
- Keyword density

### 🏢 Competitor
- Meta tag karşılaştırması
- Content analysis
- Backlink karşılaştırması
- Keyword gap analysis

### ⚡ PageSpeed
- Google PageSpeed Insights API
- Core Web Vitals (LCP, FID, CLS)
- Mobile/Desktop skorları

### 🌍 Geo Analyzer
- Hreflang tag kontrolü
- Local SEO analizi
- Coğrafi hedefleme önerileri

### 📋 Schema Generator
- JSON-LD structured data
- Article, Product, FAQ şablonları
- Schema validation

---

## 🛡️ Güvenlik

- `.env` dosyası `.gitignore`'da
- API anahtları paylaşılmıyor
- Rate limiting mevcut

---

## 📜 Lisans

MIT License

---

<div align="center">

**SEO Toolkit** — Web sitenizi analiz edin, rakiplerinizin önüne geçin

</div>
