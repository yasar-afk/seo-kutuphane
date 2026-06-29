# SEO-Pilot: Yapay Zeka Destekli Analiz, Takip ve Eğitim Hub'ı Kılavuzu

Yeni başladığınız SEO uzmanlığı kariyerinizde size yol göstermek ve projelerinizdeki web sitelerini baştan sona analiz etmek amacıyla geliştirilen **SEO-Pilot** sistemine hoş geldiniz! 

Bu kılavuz, hem yerel olarak kurduğunuz bu yazılımı nasıl çalıştıracağınızı anlatır hem de 2026 yılı güncel arama motoru optimizasyonu standartlarını barındıran bir **SEO El Kitabı** görevi görür.

---

## 1. Sistemi Nasıl Çalıştıracaksınız?

SEO-Pilot, backend tarafında **Python (Flask & SQLite)** ve frontend tarafında modern **HTML/CSS/JS** teknolojilerini kullanan hafif ve güçlü bir masaüstü web uygulamasıdır.

### Adım Adım Kurulum ve Çalıştırma:

1.  **Python Kurulumu:** Bilgisayarınızda Python'ın (versiyon 3.8 veya üzeri) kurulu olduğundan emin olun.
2.  **Bağımlılıkları Yükleyin:** Proje dizininde (`seo kütüphane` klasöründe) bir terminal/komut satırı açın ve şu komutu çalıştırarak gerekli kütüphaneleri yükleyin:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Çevre Değişkenlerini Ayarlayın (İsteğe Bağlı):**
    *   Klasördeki `.env.example` dosyasının adını `.env` olarak değiştirin.
    *   Gerçek **Core Web Vitals** verilerini çekmek için [Google PageSpeed Insights API Key](https://developers.google.com/speed/docs/insights/v5/get-started) alıp ilgili alana girin.
    *   Gerçek **Yapay Zeka SEO Metinleri** üretmek için [Google Gemini API Key](https://aistudio.google.com/) alıp ilgili alana girin.
    *   *Not: API anahtarı girmediğinizde sistem yerel akıllı şablonlar ve tahmin algoritmalarıyla çalışmaya devam eder.*
4.  **Uygulamayı Başlatın:** Terminalde şu komutu çalıştırarak yerel sunucuyu ayağa kaldırın:
    ```bash
    python app.py
    ```
5.  **Arayüze Erişin:** Tarayıcınızı açın ve [http://127.0.0.1:5000](http://127.0.0.1:5000) adresine gidin. Karşınıza premium neon dark mode temalı SEO-Pilot kontrol paneli gelecektir.

---

## 2. Yazılım Mimarisi (Nasıl Yapıldı?)

Bu proje, kod kalitesi ve performansın korunması için modüler yapıda tasarlanmıştır:

```
seo kütüphane/
│
├── app.py                      # Ana sunucu, API yönlendirmeleri ve hata yönetimi
├── config.py                   # .env dosyasından API anahtarlarını yükleme ve ayarlar
├── requirements.txt            # Python bağımlılık listesi
│
├── database/
│   ├── schema.sql              # SQLite tabloları (audits, keywords, crawl_pages vb.)
│   └── seo_database.db         # Çalışma zamanında oluşan SQLite veritabanı
│
├── modules/
│   ├── auditor.py              # On-Page, Güvenlik ve E-E-A-T metriklerini tarayan motor
│   ├── pagespeed.py            # Google PageSpeed Insights API entegrasyonu (CWV çekici)
│   ├── robots_parser.py        # robots.txt kurallarını okuyan ve sitemap.xml parse eden araç
│   ├── crawler.py              # Threading kullanan, siteyi kilitlemeyen asenkron crawler
│   ├── schema_gen.py           # FAQ, Article, Product şemalarını üreten JSON-LD motoru
│   ├── geo_analyzer.py         # llms.txt ve AI Overview (GEO) skorlama sistemi
│   ├── competitor.py           # İki sitenin verilerini kıyaslayan karşılaştırıcı
│   └── exporter.py             # CSV ve Standart HTML/PDF rapor jeneratörü
│
├── templates/
│   └── index.html              # Sekmeli (SPA) modern kontrol paneli arayüzü
│
└── static/
    ├── style.css               # Koyu tema, glassmorphism kartlar ve neon efektleri
    └── app.js                  # Grafik çizimleri, API istekleri ve SEO Akademisi Sınavı
```

### Önemli Geliştirici Notları:
*   **Asenkron Tarama:** Crawler çalışırken web arayüzünün donmaması için Python `threading` modülü kullanıldı. Taramalar arka planda yapılır ve sonuçlar doğrudan SQLite veritabanına yazılır. Arayüz ise her 2 saniyede bir durumu sorgular.
*   **SQLite Index Kullanımı:** Veri sorgularının (özellikle kelime geçmişi ve taranan sayfalar) hızlı çalışması için kritik sütunlara `CREATE INDEX` ile endeksler eklenmiştir.

---

## 3. Profesyonel SEO El Kitabı (2026 Standartları)

Yeni işinizde başarılı olmak için arama motorlarının güncel olarak web sitelerinden ne beklediğini çok iyi bilmelisiniz. İşte 2026 SEO trendleri ve teknik checklist'iniz:

### A) Core Web Vitals (CWV) — Hız & Deneyim
Kullanıcı deneyimi doğrudan bir sıralama faktörüdür. Google, Core Web Vitals verilerini Chrome kullanıcılarının gerçek tarama deneyimlerinden (CruX raporu) toplar.

1.  **LCP (Largest Contentful Paint):** Sayfadaki en büyük görsel veya metin blokunun yüklenme süresidir. **2.5 saniyeden kısa** olmalıdır.
2.  **INP (Interaction to Next Paint):** *Çok Önemli!* Google, Mart 2024'te eski FID (First Input Delay) metriğini INP ile değiştirmiştir. Kullanıcının sayfadaki bir butona tıkladığında tarayıcının sonraki kareyi çizme hızını ölçer. İyi bir INP skoru **200ms'nin altında** olmalıdır.
3.  **CLS (Cumulative Layout Shift):** Sayfa yüklenirken içeriklerin kaymasıdır (Örn: üstte bir reklam yüklenince altındaki metnin aniden aşağı kayması). CLS değeri **0.1'den küçük** olmalıdır.

### B) GEO (Generative Engine Optimization) — Yapay Zeka SEO'su
Yapay zeka arama motorları (Perplexity, Google AI Overviews, ChatGPT Search) bilgiyi web sitelerinden alıp özetleyerek sunar. AI motorlarının sitenizi kaynak göstermesi için:

1.  **BLUF (Bottom Line Up Front):** Yazılarınızın en başında (ilk 50-80 kelimede) aranan sorunun doğrudan, net cevabını verin. AI motorları bu tanımları doğrudan alıntılar.
2.  **llms.txt Dosyası:** Sitenizin kök dizinine ekleyeceğiniz `llms.txt` ve `llms-full.txt` dosyaları, yapay zekanın sitenizi hızlıca anlamasını ve doğru sayfaları alıntılamasını sağlar.
3.  **Tablo ve Liste Kullanımı:** AI botları yapılandırılmış karşılaştırma tablolarını ve listeleri alıntılamayı çok sever.

### C) E-E-A-T (Deneyim, Uzmanlık, Yetkinlik, Güvenilirlik)
Google, arama sonuçlarında insanlara zarar verebilecek bilgileri (sağlık, finans vb. - YMYL) engellemek için içeriklerin arkasındaki kişileri sorgular.

*   İçeriklerin altında mutlaka **Yazar Biyografisi (Author box)** ve yazarın sosyal medya profillerine giden linkler bulunmalıdır.
*   Sitede şeffaf bir **Hakkımızda**, **İletişim** ve **Gizlilik Politikası** sayfası bulunmalıdır.
*   Yazılarda otoriter dış kaynaklara (örn: Wikipedia, .gov.tr, üniversite kaynakları) atıfta bulunulmalı ve link verilmelidir.

### D) On-Page & Teknik Temeller
*   **H1 Başlığı:** Her sayfada **sadece 1 adet** H1 olmalıdır. H1 sayfanın ana temasıdır.
*   **Alt Başlıklar:** H1'den H6'ya kadar hiyerarşik sıralanmalıdır (H2'den sonra doğrudan H4 gelmemelidir).
*   **Görseller:** Her görselde açıklayıcı `alt="..."` etiketi olmalı, boyutları 100KB'ın altında tutulmalı ve yeni nesil **WebP / AVIF** formatları tercih edilmelidir.
*   **Robots.txt & Sitemap:** Taramayı optimize etmek için robots.txt'te site haritası linki bulunmalı ve AI botlarının (GPTBot vb.) tarama izinleri düzenlenmelidir.

---

## 4. Kendinizi Geliştirmek İçin Neler Yapabilirsiniz?

*   **SEO Akademi Sınavı:** Uygulama içerisindeki **SEO Akademi** sekmesine giderek dersleri okuyun ve ardından **15 soruluk testi** çözün. Yanlış cevap verdiğinizde karşınıza çıkan açıklamaları dikkatlice okuyarak bilgilerinizi pekiştirin.
*   **Rakip Analizleri Yapın:** Çalıştığınız şirketin web sitesi ile en büyük rakibinin web sitesini **Rakip Karşılaştırma** modülünde yan yana analiz ederek sitenizin teknik eksiklerini rapor haline getirin.
*   **Kelime Sıralaması Takibi:** Şirketiniz için kritik olan 10-15 anahtar kelimeyi **Kelime Takipçisi** modülüne kaydedip düzenli aralıklarla konumlarını takip edin.
