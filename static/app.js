// ==========================================================================
// SEO-Pilot Frontend Logic & Interactive Controller
// ==========================================================================

// Global state
let currentAuditData = null;
let crawlInterval = null;
let activeChart = null;

// Academy Lessons Database (Turkish)
const LESSONS = {
    "1": {
        title: "Ders 1: SEO Nedir ve Arama Motorları Nasıl Çalışır?",
        content: `
            <p><strong>SEO (Search Engine Optimization)</strong>, web sitelerinin arama motoru sonuç sayfalarında (SERP) organik olarak daha üst sıralarda yer alması için yapılan çalışmalar bütünüdür.</p>
            <h3>Arama Motorlarının 3 Temel Çalışma Aşaması:</h3>
            <p><strong>1. Tarama (Crawling):</strong> Botlar (örneğin Googlebot) linkleri takip ederek siteleri keşfeder ve HTML kodlarını indirir.</p>
            <p><strong>2. İndeksleme (Indexing):</strong> İndirilen sayfalar analiz edilerek arama motorunun devasa veri tabanına kaydedilir. Sayfanın ne hakkında olduğu çözümlenir.</p>
            <p><strong>3. Sıralama (Ranking):</strong> Bir kullanıcı arama yaptığında, Google yüzlerce algoritma sinyalini değerlendirerek en alakalı ve güvenilir sayfaları listeler.</p>
            <h3>2026 SEO Ekosistemi ve Değişim:</h3>
            <p>Geleneksel anahtar kelime doldurma (keyword stuffing) tamamen sona ermiştir. Günümüzde arama motorları, kullanıcı deneyimine (Core Web Vitals), içerik güvenilirliğine (E-E-A-T) ve yapay zeka arama motorları ile uyumluluğa (GEO) odaklanmaktadır.</p>
        `
    },
    "2": {
        title: "Ders 2: Teknik SEO Temelleri",
        content: `
            <p>Teknik SEO, arama motoru botlarının web sitenizi sorunsuz bir şekilde taramasını ve dizine eklemesini sağlayan yapılandırmalardır. Kod kalitesi ve site mimarisi bu alanın temelidir.</p>
            <h3>En Kritik Teknik Yapılandırmalar:</h3>
            <p><strong>1. Robots.txt:</strong> Botlara hangi dizinleri tarayabileceklerini, hangilerini tarayamayacaklarını söyler. Kökte yer alır (orn: <code>siteniz.com/robots.txt</code>).</p>
            <p><strong>2. XML Site Haritası (Sitemap):</strong> Sitenizdeki tüm indexlenmesini istediğiniz sayfaların listesidir. Botların yeni sayfaları keşfetmesini hızlandırır.</p>
            <p><strong>3. Yönlendirmeler:</strong> Eski veya silinmiş sayfaların (404 hatası vermemesi için) <code>301 Permanent Redirect</code> ile yeni URL'lere yönlendirilmesi gerekir. Zincirleme yönlendirmelerden (A -> B -> C) kaçınılmalıdır.</p>
            <p><strong>4. Canonical (Özgün URL):</strong> Kopya içerik sorununun önüne geçmek için tarayıcıya sayfanın orjinal halini belirtir.</p>
        `
    },
    "3": {
        title: "Ders 3: Core Web Vitals ve INP",
        content: `
            <p>Google, web sitelerinin kullanıcı deneyimini ölçmek için Core Web Vitals (Önemli Web Verileri) adını verdiği teknik metrikleri sıralama faktörü olarak kullanır.</p>
            <h3>3 Temel Core Web Vitals Metriği:</h3>
            <p><strong>1. LCP (Largest Contentful Paint):</strong> Sayfanın ana içeriğinin yüklenme süresidir. İyi bir kullanıcı deneyimi için LCP süresi <strong>2.5 saniyenin altında</strong> olmalıdır.</p>
            <p><strong>2. CLS (Cumulative Layout Shift):</strong> Sayfa yüklenirken gerçekleşen beklenmedik görsel kaymaları ölçer. Butonların veya metinlerin kayması CLS'i yükseltir. Hedef değer <strong>0.1'in altı</strong> olmalıdır.</p>
            <p><strong>3. INP (Interaction to Next Paint):</strong> Sayfanın tıklama, dokunma veya klavye etkileşimlerine ne kadar hızlı yanıt verdiğini ölçer. Google, Mart 2024'te eski FID metriğini kaldırarak yerine INP'yi getirmiştir. İyi bir INP skoru <strong>200 milisaniyenin altında</strong> olmalıdır.</p>
            <h3>Nasıl Optimize Edilir?</h3>
            <p>Görselleri WebP/AVIF formatına dönüştürün, kullanılmayan JavaScript kodlarını erteleyin ve CSS tasarımlarında görsellerin boyutlarını (width, height) sabitleyin.</p>
        `
    },
    "4": {
        title: "Ders 4: Sayfa İçi (On-Page) SEO Kuralları",
        content: `
            <p>Sayfa içi SEO, doğrudan web sayfasındaki içerik ve kodlar üzerinde yapılan düzenlemeleri kapsar.</p>
            <h3>Önemli Kurallar:</h3>
            <p><strong>1. Meta Title (Başlık):</strong> Arama sonuçlarında tıklanan ana başlıktır. İdeal uzunluğu <strong>50-60 karakter</strong> arasındadır.</p>
            <p><strong>2. Meta Description (Açıklama):</strong> Sayfanın özetidir. İdeal uzunluğu <strong>140-160 karakter</strong> arasıdır. Tıklama oranını doğrudan etkiler.</p>
            <p><strong>3. Başlık Etiketleri (H1-H6):</strong> Sayfa hiyerarşisini gösterir. Sayfada **tam olarak 1 adet** H1 olmalı ve alt başlıklar sırayla (H2, ardından H3) gitmelidir.</p>
            <p><strong>4. Görsel SEO:</strong> Arama motorları resimleri doğrudan göremez. Bu yüzden her görselin <code>alt="..."</code> açıklaması olmalı ve görseller hızlı yüklenmesi için lazy load edilmelidir.</p>
        `
    },
    "5": {
        title: "Ders 5: E-E-A-T: Güvenilirlik & Uzmanlık",
        content: `
            <p>Google arama sonuçlarının kalitesini korumak için içeriklerin E-E-A-T standartlarına uymasını bekler.</p>
            <h3>E-E-A-T Açılımı:</h3>
            <p><strong>Experience (Deneyim):</strong> İçeriği yazan kişinin o konuda gerçek hayatta tecrübesi var mı?</p>
            <p><strong>Expertise (Uzmanlık):</strong> Yazarın akademik veya profesyonel kimliği yeterli mi?</p>
            <p><strong>Authoritativeness (Yetkinlik):</strong> Sitenin ve yazarın o alandaki genel tanınırlığı nedir?</p>
            <p><strong>Trustworthiness (Güvenilirlik):</strong> En önemli bileşendir. Güvenli ödeme, şeffaf iletişim bilgileri, gizlilik sözleşmesi, yazar biyografisi ve kaynak gösterme gibi faktörlerle ölçülür.</p>
            <h3>Teknik Göstergeler:</h3>
            <p>Gizlilik politikası bağlantısı, iletişim bilgileri, SSL sertifikası, makalelerde yazar biyografilerinin belirtilmesi ve JSON-LD şemaları sitenizin E-E-A-T puanını yükseltir.</p>
        `
    },
    "6": {
        title: "Ders 6: GEO (AI Arama Motoru Optimizasyonu)",
        content: `
            <p><strong>GEO (Generative Engine Optimization)</strong>, sitenizin ChatGPT Search, Perplexity ve Google AI Overviews gibi yapay zeka tabanlı arama motorlarında alıntılanması için yapılan çalışmalardır.</p>
            <h3>GEO için En Kritik Taktikler:</h3>
            <p><strong>1. llms.txt standardı:</strong> Sitenizin kök dizinine ekleyeceğiniz <code>llms.txt</code> dosyası, büyük dil modellerinin sitenizi nasıl okuması gerektiğini açıklayan yeni standarttır.</p>
            <p><strong>2. BLUF (Bottom Line Up Front) Formatı:</strong> Makalelerin başında 30-80 kelimelik direkt cevap ve özet paragraflarının kullanılmasıdır. AI motorları doğrudan bu özetleri çekerek cevap verir.</p>
            <p><strong>3. Yapısal Zenginlik:</strong> İçeriğinizde karşılaştırma tabloları, listeler (ul/ol) ve Soru-Cevap (FAQ) şemalarının kullanılması AI citation (atıf) oranını ciddi oranda artırır.</p>
        `
    }
};

// Quiz Questions Database (15 Questions)
const QUIZ_QUESTIONS = [
    {
        q: "Google'ın Mart 2024'te FID'in yerine getirdiği ve sayfa etkileşim hızını ölçen Core Web Vitals metriği hangisidir?",
        options: ["LCP", "INP", "CLS", "TBT"],
        correct: 1,
        explanation: "Google, Mart 2024 itibarıyla First Input Delay (FID) metriğini kaldırarak Interaction to Next Paint (INP) metriğini resmi Core Web Vitals standardı yapmıştır."
    },
    {
        q: "İdeal bir Meta Title (Başlık) uzunluğu ortalama kaç karakter olmalıdır?",
        options: ["20 - 30 karakter", "50 - 60 karakter", "120 - 160 karakter", "Sınır yoktur"],
        correct: 1,
        explanation: "Meta Title'lar arama sonuçlarında kesilmemesi için ideal olarak 50-60 karakter (veya 600 piksel) arasında olmalıdır."
    },
    {
        q: "Web sayfasındaki H1 başlık etiketi için hangisi altın kuraldır?",
        options: ["Her sayfada en az 3 H1 bulunmalıdır", "Sayfada hiç H1 olmasa da olur", "Her sayfada tam olarak 1 adet H1 olmalıdır", "H1 en küçük başlık türüdür"],
        correct: 2,
        explanation: "SEO hiyerarşisi açısından arama motorlarının sayfanın ana konusunu anlaması için her sayfada yalnızca bir adet H1 kullanılmalıdır."
    },
    {
        q: "Büyük dil modellerinin ve yapay zeka tarayıcılarının sitenizi tararken referans alması için kök dizine eklenen yeni dosya standardı hangisidir?",
        options: ["robots.txt", "sitemap.xml", "llms.txt", "config.json"],
        correct: 2,
        explanation: "llms.txt, AI modellerinin web sitelerini hızlı ve yapılandırılmış şekilde okumalarını sağlayan 2025/2026 döneminde popülerleşen yeni standarttır."
    },
    {
        q: "Görsel yüklenme performansını artırmak ve LCP puanını iyileştirmek için resimlere eklenen etiket hangisidir?",
        options: ["rel='canonical'", "loading='lazy'", "alt='image'", "target='_blank'"],
        correct: 1,
        explanation: "loading='lazy' etiketi, görsellerin kullanıcı ekrana kaydırdıkça yüklenmesini sağlayarak ilk sayfa yüklenme hızını ciddi şekilde artırır."
    },
    {
        q: "Arama motoru botlarının site içindeki sayfaları kolayca bulması ve dizine eklemesi için hazırlanan XML formatındaki dosya nedir?",
        options: ["robots.txt", "sitemap.xml", "htaccess", "package.json"],
        correct: 1,
        explanation: "Site Haritası (sitemap.xml), web sitenizdeki taranabilir URL'lerin listesidir ve arama motorlarının keşif sürecini kolaylaştırır."
    },
    {
        q: "SEO dünyasında sıkça kullanılan E-E-A-T kısaltmasındaki 'T' harfi neyi temsil eder?",
        options: ["Technical (Teknik)", "Trustworthiness (Güvenilirlik)", "Topic (Konu)", "Traffic (Trafik)"],
        correct: 1,
        explanation: "E-E-A-T: Experience, Expertise, Authoritativeness, Trustworthiness. T harfi en kritik unsur olan Güvenilirlik'i temsil eder."
    },
    {
        q: "Sayfadaki metin boyutunun, sayfanın toplam HTML kod boyutuna oranını ifade eden SEO metriği nedir?",
        options: ["Crawl Depth", "Text to HTML Ratio", "LCP Index", "INP Ratio"],
        correct: 1,
        explanation: "Metin/Kod oranı (Text to HTML Ratio), sayfanın temiz kodlanıp kodlanmadığını ve zayıf içerikli olup olmadığını gösteren bir proxy metriktir."
    },
    {
        q: "Bir web sitesinin güvenli olduğunu ve verilerin şifrelendiğini arama motorlarına bildiren, SEO için zorunlu olan protokol hangisidir?",
        options: ["HTTP", "FTP", "HTTPS", "SMTP"],
        correct: 2,
        explanation: "HTTPS protokolü SSL sertifikasıyla çalışır ve Google için resmi bir sıralama faktörüdür."
    },
    {
        q: "Sitenizin bir sayfasından başka bir sayfasına verilen köprülere ne ad verilir?",
        options: ["Dış Link (Outlink)", "İç Link (Internal Link)", "Backlink", "Canonical Link"],
        correct: 1,
        explanation: "Kendi alan adınız altındaki sayfalar arasında kurulan bağlara iç link (Internal Link) denir."
    },
    {
        q: "Yapay zeka arama motorlarının alıntılama oranını en çok artıran 'Bottom Line Up Front' (BLUF) formatı neyi ifade eder?",
        options: ["Sayfanın en altına eklenen kaynaklar", "Sayfa başında yer alan doğrudan cevap/özet bloku", "Uzun meta açıklaması", "Anahtar kelimelerin kalın yazılması"],
        correct: 1,
        explanation: "BLUF (Bottom Line Up Front), en önemli bilginin veya direkt cevabın sayfanın en başında, net bir paragraf veya liste olarak sunulmasıdır."
    },
    {
        q: "Görsel SEO optimizasyonunda arama motorlarının görselin içeriğini anlamasını sağlayan en kritik öznitelik hangisidir?",
        options: ["src", "alt", "class", "id"],
        correct: 1,
        explanation: "alt (alternatif metin) etiketi, ekran okuyucular ve arama motorları için görselin ne hakkında olduğunu tanımlar."
    },
    {
        q: "Taranan bir sayfanın kalıcı olarak başka bir adrese taşındığını bildiren HTTP durum kodu hangisidir?",
        options: ["301 Yönlendirmesi", "302 Yönlendirmesi", "404 Bulunamadı", "500 Sunucu Hatası"],
        correct: 0,
        explanation: "301 yönlendirmesi, bir sayfanın kalıcı olarak (Permanent) yeni bir URL'e taşındığını bildirir ve link otoritesini yeni sayfaya aktarır."
    },
    {
        q: "Robots.txt dosyası içerisinde yer alan 'Disallow: /admin' ifadesi neyi anlatır?",
        options: ["Admin klasörünün arama sonuçlarında gösterileceğini", "Arama motoru botlarının admin klasörünü taramasının yasaklandığını", "Admin klasörünün silindiğini", "Admin klasörünün şifrelendiğini"],
        correct: 1,
        explanation: "Disallow yönergesi, belirtilen klasör veya URL'lerin arama motoru botları tarafından taranmasını engeller."
    },
    {
        q: "SEO çalışmalarında 'Duplicate Content' (Kopya İçerik) sorununun teknik çözümü için hangi etiket kullanılır?",
        options: ["Meta Viewport", "Robots nofollow", "Link rel='canonical'", "Hreflang"],
        correct: 2,
        explanation: "rel='canonical' etiketi, kopyalanmış veya benzer sayfalar arasından arama motoruna asıl/özgün olan URL'i göstererek kopya içerik cezasını engeller."
    }
];

let currentQuizIndex = 0;
let quizScore = 0;

// Initialize app when DOM loads
document.addEventListener('DOMContentLoaded', () => {
    initApp();
});

function initApp() {
    // 1. Sidebar tab switching
    const navItems = document.querySelectorAll('.nav-item');
    const tabContents = document.querySelectorAll('.tab-content');
    const tabTitle = document.getElementById('currentTabTitle');
    const tabDesc = document.getElementById('currentTabDesc');
    
    navItems.forEach(item => {
        item.addEventListener('click', (e) => {
            e.preventDefault();
            
            // Remove active class
            navItems.forEach(n => n.classList.remove('active'));
            tabContents.forEach(tc => tc.classList.remove('active'));
            
            // Add active to clicked
            item.classList.add('active');
            const tabId = item.getAttribute('data-tab');
            const activeTab = document.getElementById(`${tabId}Tab`);
            if (activeTab) {
                activeTab.classList.add('active');
            }
            
            // Update Top Bar Header text
            tabTitle.textContent = item.textContent.trim();
            if (tabId === 'dashboard') {
                tabDesc.textContent = "Web sitenizin teknik SEO durumunu analiz edin.";
            } else if (tabId === 'crawler') {
                tabDesc.textContent = "Sitenizin tüm sayfalarını tarayın ve hataları görün.";
            } else if (tabId === 'keywords') {
                tabDesc.textContent = "Kelime sıralamalarınızı ve SEO performansınızı takip edin.";
                loadKeywords();
            } else if (tabId === 'aistudio') {
                tabDesc.textContent = "AI ile SEO uyumlu içerik, meta ve şema kodları yazın.";
            } else if (tabId === 'compare') {
                tabDesc.textContent = "Rakiplerinizle web sitenizin SEO değerlerini kıyaslayın.";
            } else if (tabId === 'academy') {
                tabDesc.textContent = "SEO temellerini ve 2026 GEO trendlerini öğrenin.";
                loadLesson("1");
            }
        });
    });
    
    // Light/Dark Theme toggle
    const themeBtn = document.getElementById('themeToggleBtn');
    themeBtn.addEventListener('click', () => {
        document.body.classList.toggle('light-theme');
        const isLight = document.body.classList.contains('light-theme');
        themeBtn.querySelector('span').textContent = isLight ? "Aydınlık Mod" : "Koyu Mod";
        themeBtn.querySelector('i').className = isLight ? "fa-solid fa-sun" : "fa-solid fa-moon";
    });
    
    // 2. Dashboard / Audit Form Submission
    const auditForm = document.getElementById('auditForm');
    auditForm.addEventListener('submit', (e) => {
        e.preventDefault();
        runAudit();
    });
    
    // Audit Inner Section Switching (Criticals / Warnings / Passed)
    const auditTabBtns = document.querySelectorAll('.audit-tab-btn');
    const auditSecs = document.querySelectorAll('.audit-sec');
    auditTabBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            auditTabBtns.forEach(b => b.classList.remove('active'));
            auditSecs.forEach(s => s.classList.remove('active'));
            
            btn.classList.add('active');
            const secId = btn.getAttribute('data-sec');
            
            // capitalize first letter for ID selector
            const targetId = `sec${secId.charAt(0).toUpperCase() + secId.slice(1)}`;
            document.getElementById(targetId).classList.add('active');
        });
    });
    
    // Export report event
    document.getElementById('btnExportReport').addEventListener('click', exportReportHtml);
    
    // 3. Crawler Form
    const crawlForm = document.getElementById('crawlForm');
    crawlForm.addEventListener('submit', (e) => {
        e.preventDefault();
        startCrawlJob();
    });
    
    document.getElementById('btnCancelCrawl').addEventListener('click', (e) => {
        e.preventDefault();
        stopCrawlProgress();
    });
    
    // 4. Keyword Form
    const keywordForm = document.getElementById('keywordForm');
    keywordForm.addEventListener('submit', (e) => {
        e.preventDefault();
        addKeyword();
    });
    
    // 5. AI Studio Input Counters & SERP Mockups
    const aiTitleInput = document.getElementById('aiTitleInput');
    const aiDescInput = document.getElementById('aiDescInput');
    const aiUrl = document.getElementById('aiUrl');
    
    const mockSerpTitle = document.getElementById('mockSerpTitle');
    const mockSerpDesc = document.getElementById('mockSerpDesc');
    const mockSerpUrl = document.getElementById('mockSerpUrl');
    
    const titleCounter = document.getElementById('titleCounter');
    const descCounter = document.getElementById('descCounter');
    
    const updateSerpMockup = () => {
        const titleText = aiTitleInput.value.trim() || "Örnek Sayfa Başlığı";
        const descText = aiDescInput.value.trim() || "Sayfa meta açıklaması buraya gelecektir. İdeal uzunluk mobil ve masaüstü arama motorlarında doğru görüntülenmeyi sağlar.";
        const urlText = aiUrl.value.trim() || "https://mysite.com/page";
        
        mockSerpTitle.textContent = titleText;
        mockSerpDesc.textContent = descText;
        mockSerpUrl.textContent = urlText;
        
        // Count characters
        const titleLen = titleText.length;
        const descLen = descText.length;
        
        // Title feedback
        if (titleLen === 0) {
            titleCounter.textContent = "0 karakter";
            titleCounter.style.color = "var(--text-muted)";
        } else if (titleLen >= 50 && titleLen <= 60) {
            titleCounter.textContent = `${titleLen} karakter (İdeal Uzunluk)`;
            titleCounter.style.color = "var(--success)";
        } else {
            titleCounter.textContent = `${titleLen} karakter (50-60 karakter önerilir)`;
            titleCounter.style.color = "var(--warning)";
        }
        
        // Desc feedback
        if (descLen === 0) {
            descCounter.textContent = "0 karakter";
            descCounter.style.color = "var(--text-muted)";
        } else if (descLen >= 140 && descLen <= 160) {
            descCounter.textContent = `${descLen} karakter (İdeal Uzunluk)`;
            descCounter.style.color = "var(--success)";
        } else {
            descCounter.textContent = `${descLen} karakter (140-160 karakter önerilir)`;
            descCounter.style.color = "var(--warning)";
        }
    };
    
    aiTitleInput.addEventListener('input', updateSerpMockup);
    aiDescInput.addEventListener('input', updateSerpMockup);
    aiUrl.addEventListener('input', updateSerpMockup);
    
    // AI Suggest button
    document.getElementById('btnAiSuggest').addEventListener('click', getAiMetaSuggestions);
    
    // AI GEO generate button
    document.getElementById('btnGenerateGeoSummary').addEventListener('click', generateGeoSummary);
    
    // Schema generation tab button click
    const studioTabBtns = document.querySelectorAll('.studio-tab-btn');
    const studioSecs = document.querySelectorAll('.studio-sec');
    studioTabBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            studioTabBtns.forEach(b => b.classList.remove('active'));
            studioSecs.forEach(s => s.classList.remove('active'));
            
            btn.classList.add('active');
            const targetSec = btn.getAttribute('data-studio');
            
            // Capitalize for ID selector mapping
            const targetId = `studio${targetSec.charAt(0).toUpperCase() + targetSec.slice(1)}`;
            document.getElementById(targetId).classList.add('active');
        });
    });
    
    document.getElementById('btnGenerateSchema').addEventListener('click', generateSchemaJson);
    document.getElementById('btnCopyOutput').addEventListener('click', copyStudioOutput);
    
    // 6. Competitor Form
    const compareForm = document.getElementById('compareForm');
    compareForm.addEventListener('submit', (e) => {
        e.preventDefault();
        compareCompetitors();
    });
    
    // 7. Academy Lesson Click
    const lessonItems = document.querySelectorAll('.lesson-item');
    lessonItems.forEach(item => {
        item.addEventListener('click', (e) => {
            e.preventDefault();
            lessonItems.forEach(li => li.classList.remove('active'));
            item.classList.add('active');
            loadLesson(item.getAttribute('data-lesson'));
        });
    });
    
    // Academy Quiz Actions
    document.getElementById('btnStartQuiz').addEventListener('click', startQuiz);
    document.getElementById('btnNextQuestion').addEventListener('click', nextQuizQuestion);
    document.getElementById('btnRestartQuiz').addEventListener('click', restartQuiz);
}

// ==========================================================================
// 1. Audit / Dashboard Logic
// ==========================================================================
function runAudit() {
    const url = document.getElementById('auditUrl').value.trim();
    const keyword = document.getElementById('auditKeyword').value.trim();
    
    if (!url) return;
    
    // Show progress bar
    const progress = document.getElementById('auditProgress');
    const progressBar = document.getElementById('progressBar');
    const progressPercent = document.getElementById('progressPercent');
    const resultsDiv = document.getElementById('auditResults');
    
    progress.classList.remove('hidden');
    resultsDiv.classList.add('hidden');
    
    // Reset progress bar
    progressBar.style.width = '0%';
    progressPercent.textContent = '0%';
    
    // Animate progress to 90% while loading (fake loading progress)
    let percent = 0;
    const interval = setInterval(() => {
        if (percent < 90) {
            percent += 3;
            progressBar.style.width = `${percent}%`;
            progressPercent.textContent = `${percent}%`;
        }
    }, 400);
    
    fetch('/api/audit', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ url, keyword })
    })
    .then(res => res.json())
    .then(data => {
        clearInterval(interval);
        progressBar.style.width = '100%';
        progressPercent.textContent = '100%';
        
        setTimeout(() => {
            progress.classList.add('hidden');
            if (data.success) {
                currentAuditData = data;
                renderAuditResults(data);
            } else {
                alert(`Hata: ${data.error || 'Bilinmeyen bir hata oluştu.'}`);
            }
        }, 300);
    })
    .catch(err => {
        clearInterval(interval);
        progress.classList.add('hidden');
        alert("Bağlantı hatası oluştu.");
        console.error(err);
    });
}

function renderAuditResults(data) {
    const resultsDiv = document.getElementById('auditResults');
    resultsDiv.classList.remove('hidden');
    
    const scores = data.score_summary;
    const metrics = data.metrics;
    
    // Update subscores & sub bar widths
    document.getElementById('scoreOnPage').textContent = `${scores.on_page_score} / 25`;
    document.getElementById('barOnPage').style.width = `${(scores.on_page_score / 25) * 100}%`;
    
    document.getElementById('scoreSecurity').textContent = `${scores.security_score} / 25`;
    document.getElementById('barSecurity').style.width = `${(scores.security_score / 25) * 100}%`;
    
    document.getElementById('scoreEeat').textContent = `${scores.eeat_score} / 25`;
    document.getElementById('barEeat').style.width = `${(scores.eeat_score / 25) * 100}%`;
    
    document.getElementById('scoreCenterVal').textContent = `${scores.total_score} / 100`;
    
    // Destroy existing Chart to prevent duplicate overlays
    if (activeChart) {
        activeChart.destroy();
    }
    
    // Render score donut chart (Chart.js)
    const ctx = document.getElementById('scoreChart').getContext('2d');
    
    // Determine color based on score
    let scoreColor = '#ff3b30'; // red
    if (scores.total_score >= 80) {
        scoreColor = '#05d59e'; // green
    } else if (scores.total_score >= 50) {
        scoreColor = '#ff7b00'; // orange
    }
    
    activeChart = new Chart(ctx, {
        type: 'doughnut',
        data: {
            datasets: [{
                data: [scores.total_score, 100 - scores.total_score],
                backgroundColor: [scoreColor, 'rgba(255, 255, 255, 0.05)'],
                borderWidth: 0
            }]
        },
        options: {
            cutout: '80%',
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                tooltip: { enabled: false },
                legend: { display: false }
            }
        }
    });
    
    // Core Web Vitals Render
    const performance = metrics.speed_performance;
    const cwvBadge = document.getElementById('cwvBadge');
    
    if (performance.lcp_s !== undefined && performance.lcp_s !== null) {
        cwvBadge.textContent = "Google PSI Canlı Veri";
        cwvBadge.className = "badge";
        
        // LCP
        const lcpVal = performance.lcp_s;
        const lcpEl = document.getElementById('cwvLcp');
        const lcpStatus = document.getElementById('cwvLcpStatus');
        const lcpCard = document.getElementById('cwvCardLcp');
        lcpEl.textContent = `${lcpVal}s`;
        lcpCard.className = "cwv-metric-card";
        if (lcpVal <= 2.5) {
            lcpStatus.textContent = "İyi";
            lcpCard.classList.add('good');
        } else if (lcpVal <= 4.0) {
            lcpStatus.textContent = "Geliştirilmeli";
            lcpCard.classList.add('needs-improvement');
        } else {
            lcpStatus.textContent = "Zayıf";
            lcpCard.classList.add('poor');
        }
        
        // INP
        const inpVal = performance.inp_ms;
        const inpEl = document.getElementById('cwvInp');
        const inpStatus = document.getElementById('cwvInpStatus');
        const inpCard = document.getElementById('cwvCardInp');
        inpEl.textContent = inpVal ? `${inpVal}ms` : "--";
        inpCard.className = "cwv-metric-card";
        if (inpVal) {
            if (inpVal <= 200) {
                inpStatus.textContent = "İyi";
                inpCard.classList.add('good');
            } else if (inpVal <= 500) {
                inpStatus.textContent = "Geliştirilmeli";
                inpCard.classList.add('needs-improvement');
            } else {
                inpStatus.textContent = "Zayıf";
                inpCard.classList.add('poor');
            }
        } else {
            inpStatus.textContent = "Veri Yok";
        }
        
        // CLS
        const clsVal = performance.cls;
        const clsEl = document.getElementById('cwvCls');
        const clsStatus = document.getElementById('cwvClsStatus');
        const clsCard = document.getElementById('cwvCardCls');
        clsEl.textContent = clsVal !== undefined ? clsVal : "--";
        clsCard.className = "cwv-metric-card";
        if (clsVal !== undefined) {
            if (clsVal <= 0.1) {
                clsStatus.textContent = "İyi";
                clsCard.classList.add('good');
            } else if (clsVal <= 0.25) {
                clsStatus.textContent = "Geliştirilmeli";
                clsCard.classList.add('needs-improvement');
            } else {
                clsStatus.textContent = "Zayıf";
                clsCard.classList.add('poor');
            }
        }
        
        // TTFB
        const ttfbVal = performance.ttfb_s;
        const ttfbEl = document.getElementById('cwvTtfb');
        const ttfbStatus = document.getElementById('cwvTtfbStatus');
        const ttfbCard = document.getElementById('cwvCardTtfb');
        ttfbEl.textContent = ttfbVal ? `${ttfbVal}s` : "--";
        ttfbCard.className = "cwv-metric-card";
        if (ttfbVal) {
            if (ttfbVal <= 0.8) {
                ttfbStatus.textContent = "İyi";
                ttfbCard.classList.add('good');
            } else if (ttfbVal <= 1.8) {
                ttfbStatus.textContent = "Geliştirilmeli";
                ttfbCard.classList.add('needs-improvement');
            } else {
                ttfbStatus.textContent = "Zayıf";
                ttfbCard.classList.add('poor');
            }
        }
    } else {
        // Fallback or loading issue
        cwvBadge.textContent = "Yerel Tahmin (PageSpeed Key Yok)";
        cwvBadge.className = "badge text-orange";
        
        document.getElementById('cwvLcp').textContent = "--";
        document.getElementById('cwvLcpStatus').textContent = "Hesaplanamadı";
        document.getElementById('cwvCardLcp').className = "cwv-metric-card";
        
        document.getElementById('cwvInp').textContent = "--";
        document.getElementById('cwvInpStatus').textContent = "Hesaplanamadı";
        document.getElementById('cwvCardInp').className = "cwv-metric-card";
        
        document.getElementById('cwvCls').textContent = "--";
        document.getElementById('cwvClsStatus').textContent = "Hesaplanamadı";
        document.getElementById('cwvCardCls').className = "cwv-metric-card";
        
        // Display local simulated TTFB from request response
        const localTtfb = (performance.response_time_ms / 1000).toFixed(2);
        document.getElementById('cwvTtfb').textContent = `${localTtfb}s`;
        const ttfbCard = document.getElementById('cwvCardTtfb');
        const ttfbStatus = document.getElementById('cwvTtfbStatus');
        ttfbCard.className = "cwv-metric-card";
        if (localTtfb <= 0.8) {
            ttfbStatus.textContent = "İyi (Tahmini)";
            ttfbCard.classList.add('good');
        } else {
            ttfbStatus.textContent = "Gecikmeli";
            ttfbCard.classList.add('needs-improvement');
        }
    }
    
    // Render Issues Tabs
    document.getElementById('countCritical').textContent = data.critical_issues.length;
    document.getElementById('countWarnings').textContent = data.warnings.length;
    document.getElementById('countPassed').textContent = data.passed_audits.length;
    
    const listCritical = document.getElementById('listCritical');
    const listWarnings = document.getElementById('listWarnings');
    const listPassed = document.getElementById('listPassed');
    
    listCritical.innerHTML = data.critical_issues.length ? 
        data.critical_issues.map(c => `<li><i class="fa-solid fa-triangle-exclamation"></i> ${c}</li>`).join('') :
        `<li><i class="fa-solid fa-circle-check"></i> Harika! Kritik SEO sorunu bulunamadı.</li>`;
        
    listWarnings.innerHTML = data.warnings.length ? 
        data.warnings.map(w => `<li><i class="fa-solid fa-circle-info"></i> ${w}</li>`).join('') :
        `<li><i class="fa-solid fa-circle-check"></i> Herhangi bir hafif SEO uyarısı bulunmuyor.</li>`;
        
    listPassed.innerHTML = data.passed_audits.length ? 
        data.passed_audits.map(p => `<li><i class="fa-solid fa-circle-check"></i> ${p}</li>`).join('') :
        `<li>Geçerli denetim sonucu bulunmuyor.</li>`;
}

function exportReportHtml() {
    if (!currentAuditData) return;
    
    fetch('/api/export/audit', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ audit_data: currentAuditData })
    })
    .then(res => res.blob())
    .then(blob => {
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = `seo_audit_${new Date().toISOString().slice(0,10)}.html`;
        document.body.appendChild(a);
        a.click();
        a.remove();
    })
    .catch(err => alert("Rapor indirme başarısız oldu."));
}

// ==========================================================================
// 2. Crawler Logic
// ==========================================================================
let activeCrawlSessionId = null;

function startCrawlJob() {
    const url = document.getElementById('crawlUrl').value.trim();
    const maxPages = document.getElementById('crawlMaxPages').value;
    
    if (!url) return;
    
    document.getElementById('crawlProgress').classList.remove('hidden');
    document.getElementById('crawlSummaryCard').classList.add('hidden');
    document.getElementById('crawlTableCard').classList.add('hidden');
    document.getElementById('btnStartCrawl').disabled = true;
    
    fetch('/api/crawl/start', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ url: url, max_pages: maxPages })
    })
    .then(res => res.json())
    .then(data => {
        if (data.success) {
            activeCrawlSessionId = data.session_id;
            // Start polling status every 2 seconds
            crawlInterval = setInterval(() => pollCrawlStatus(data.session_id), 2000);
        } else {
            alert(`Hata: ${data.error}`);
            stopCrawlProgress();
        }
    })
    .catch(err => {
        alert("Bağlantı hatası oluştu.");
        stopCrawlProgress();
    });
}

function pollCrawlStatus(sessionId) {
    fetch(`/api/crawl/status/${sessionId}`)
    .then(res => res.json())
    .then(data => {
        if (data.success) {
            const session = data.session;
            const pages = data.pages;
            
            // Update Summary Stats
            document.getElementById('crawlSummaryCard').classList.remove('hidden');
            document.getElementById('crawlStatTotal').textContent = session.total_pages;
            document.getElementById('crawlStatBroken').textContent = session.broken_links;
            document.getElementById('crawlStatRedirect').textContent = session.redirects;
            document.getElementById('crawlStatBlocked').textContent = session.blocked_by_robots;
            
            // Update CSV link
            const downloadBtn = document.getElementById('btnDownloadCrawlCsv');
            downloadBtn.href = `/api/export/crawl/${sessionId}`;
            
            // Update Table
            if (pages.length > 0) {
                document.getElementById('crawlTableCard').classList.remove('hidden');
                const tbody = document.querySelector('#crawlTable tbody');
                tbody.innerHTML = pages.map(p => {
                    const statusClass = p.status_code >= 400 ? 'text-red' : (p.status_code >= 300 ? 'text-orange' : 'text-green');
                    return `
                        <tr>
                            <td><a href="${p.url}" target="_blank">${p.url}</a></td>
                            <td class="${statusClass}">${p.status_code || 'Blocked (Robots)'}</td>
                            <td>${p.depth}</td>
                            <td>${p.title || '--'}</td>
                            <td>${p.h1 || '--'}</td>
                        </tr>
                    `;
                }).join('');
            }
            
            // Check if finished
            if (!data.is_running || session.completed_at) {
                stopCrawlProgress();
            }
        } else {
            stopCrawlProgress();
        }
    })
    .catch(err => {
        console.error(err);
        stopCrawlProgress();
    });
}

function stopCrawlProgress() {
    if (crawlInterval) {
        clearInterval(crawlInterval);
        crawlInterval = null;
    }
    document.getElementById('crawlProgress').classList.add('hidden');
    document.getElementById('btnStartCrawl').disabled = false;
}

// ==========================================================================
// 3. Keyword Tracker Logic
// ==========================================================================
function loadKeywords() {
    fetch('/api/keywords')
    .then(res => res.json())
    .then(data => {
        const tbody = document.querySelector('#keywordsTable tbody');
        if (data.length === 0) {
            tbody.innerHTML = `<tr><td colspan="5" style="text-align: center;">Takip edilen anahtar kelime bulunmuyor.</td></tr>`;
            return;
        }
        
        tbody.innerHTML = data.map(kw => {
            const position = kw.last_position !== null ? kw.last_position : "Analiz Edilmedi";
            return `
                <tr>
                    <td><strong>${kw.keyword}</strong></td>
                    <td><a href="${kw.target_url}" target="_blank">${kw.target_url}</a></td>
                    <td>${kw.search_volume || '--'}</td>
                    <td id="rank-${kw.id}">
                        <span class="badge ${kw.last_position <= 10 ? 'bg-green' : 'bg-blue'}">${position}</span>
                    </td>
                    <td>
                        <button class="btn btn-secondary btn-small" onclick="checkRank(${kw.id}, '${kw.keyword}', '${kw.target_url}')">
                            <i class="fa-solid fa-arrows-rotate"></i> Kontrol Et
                        </button>
                        <button class="btn btn-secondary btn-small text-red" onclick="deleteKeyword(${kw.id})">
                            <i class="fa-solid fa-trash"></i> Sil
                        </button>
                    </td>
                </tr>
            `;
        }).join('');
    });
}

function addKeyword() {
    const keyword = document.getElementById('kwInput').value.trim();
    const targetUrl = document.getElementById('kwUrlInput').value.trim();
    const volume = document.getElementById('kwVolumeInput').value;
    
    if (!keyword || !targetUrl) return;
    
    fetch('/api/keywords', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            keyword: keyword,
            target_url: targetUrl,
            search_volume: volume
        })
    })
    .then(res => res.json())
    .then(data => {
        if (data.success) {
            document.getElementById('kwInput').value = "";
            document.getElementById('kwUrlInput').value = "";
            document.getElementById('kwVolumeInput').value = "";
            loadKeywords();
        } else {
            alert(data.error);
        }
    });
}

function checkRank(id, keyword, targetUrl) {
    const cell = document.getElementById(`rank-${id}`);
    cell.innerHTML = `<i class="fa-solid fa-spinner fa-spin"></i> Taranıyor...`;
    
    fetch('/api/keywords/check-rank', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ id, keyword, target_url: targetUrl })
    })
    .then(res => res.json())
    .then(data => {
        if (data.success) {
            loadKeywords();
        } else {
            cell.textContent = "Hata";
        }
    })
    .catch(() => {
        cell.textContent = "Bağlantı Hatası";
    });
}

function deleteKeyword(id) {
    if (confirm("Bu kelimeyi silmek istediğinize emin misiniz?")) {
        fetch(`/api/keywords/${id}`, { method: 'DELETE' })
        .then(res => res.json())
        .then(data => {
            if (data.success) {
                loadKeywords();
            }
        });
    }
}

// ==========================================================================
// 4. AI Studio Logic
// ==========================================================================
function getAiMetaSuggestions() {
    const url = document.getElementById('aiUrl').value.trim();
    if (!url) {
        alert("Lütfen taranacak bir URL giriniz.");
        return;
    }
    
    const output = document.getElementById('studioOutputCode');
    output.textContent = "// Yapay zekadan başlık ve açıklama önerileri alınıyor...\n// Lütfen bekleyin...";
    
    fetch('/api/ai/optimize', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ type: 'meta', url: url })
    })
    .then(res => res.json())
    .then(data => {
        if (data.success) {
            const meta = data.data;
            document.getElementById('aiTitleInput').value = meta.title;
            document.getElementById('aiDescInput').value = meta.description;
            
            // Trigger Serp Mockup Updates
            document.getElementById('aiTitleInput').dispatchEvent(new Event('input'));
            
            output.textContent = JSON.stringify(data, null, 2);
        } else {
            output.textContent = `Hata: ${data.error}`;
        }
    })
    .catch(err => {
        output.textContent = "Bağlantı Hatası.";
    });
}

function generateSchemaJson() {
    const type = document.getElementById('schemaTypeSelect').value;
    const output = document.getElementById('studioOutputCode');
    
    output.textContent = "// Şema kodları oluşturuluyor...";
    
    let params = {};
    if (type === 'faq') {
        const faqs = [];
        const items = document.querySelectorAll('.faq-item');
        items.forEach(item => {
            const q = item.querySelector('.faq-q').value.trim();
            const a = item.querySelector('.faq-a').value.trim();
            if (q && a) faqs.push({ question: q, answer: a });
        });
        params.qa_list = faqs;
    }
    
    fetch('/api/schema/generate', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ type, params })
    })
    .then(res => res.json())
    .then(data => {
        if (data.success) {
            output.textContent = data.schema;
        } else {
            output.textContent = `Hata: ${data.error}`;
        }
    })
    .catch(() => {
        output.textContent = "Bağlantı hatası.";
    });
}

function generateGeoSummary() {
    const text = document.getElementById('geoInputText').value.trim();
    if (!text) {
        alert("Lütfen makale metnini giriniz.");
        return;
    }
    
    const output = document.getElementById('studioOutputCode');
    output.textContent = "// Yapay zeka GEO / AIO özet yapısı kurgulanıyor...\n// BLUF ve Liste yapıları kuruluyor...";
    
    fetch('/api/ai/optimize', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ type: 'geo_summary', text: text })
    })
    .then(res => res.json())
    .then(data => {
        if (data.success) {
            output.textContent = data.data;
        } else {
            output.textContent = `Hata: ${data.error}`;
        }
    })
    .catch(() => {
        output.textContent = "Bağlantı hatası.";
    });
}

function copyStudioOutput() {
    const text = document.getElementById('studioOutputCode').textContent;
    navigator.clipboard.writeText(text)
        .then(() => alert("Kod panoya kopyalandı!"))
        .catch(() => alert("Kopyalama başarısız."));
}

// ==========================================================================
// 5. Competitor Comparison Logic
// ==========================================================================
function compareCompetitors() {
    const urlA = document.getElementById('compareUrlA').value.trim();
    const urlB = document.getElementById('compareUrlB').value.trim();
    const kw = document.getElementById('compareKeyword').value.trim();
    
    if (!urlA || !urlB) return;
    
    const progress = document.getElementById('compareProgress');
    const results = document.getElementById('compareResults');
    
    progress.classList.remove('hidden');
    results.classList.add('hidden');
    
    fetch('/api/compare', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ url_a: urlA, url_b: urlB, keyword: kw })
    })
    .then(res => res.json())
    .then(data => {
        progress.classList.add('hidden');
        if (data.success) {
            results.classList.remove('hidden');
            renderComparison(data);
        } else {
            alert(`Hata: ${data.error}`);
        }
    })
    .catch(() => {
        progress.classList.add('hidden');
        alert("Bağlantı hatası.");
    });
}

function renderComparison(data) {
    const a = data.site_a;
    const b = data.site_b;
    const winners = data.winners;
    
    document.getElementById('compNameA').textContent = new URL(a.url).hostname;
    document.getElementById('compNameB').textContent = new URL(b.url).hostname;
    
    document.getElementById('compScoreA').textContent = a.scores.total_score;
    document.getElementById('compScoreB').textContent = b.scores.total_score;
    
    // Highlight overall winner
    const scoreBoxA = document.getElementById('compScoreA');
    const scoreBoxB = document.getElementById('compScoreB');
    if (winners.total_score === 'A') {
        scoreBoxA.style.textShadow = '0 0 15px var(--success)';
        scoreBoxB.style.textShadow = 'none';
    } else if (winners.total_score === 'B') {
        scoreBoxB.style.textShadow = '0 0 15px var(--success)';
        scoreBoxA.style.textShadow = 'none';
    }
    
    // Build detail lists
    const makeRow = (lbl, valA, valB, winner) => {
        const iconA = winner === 'A' ? '🟢' : (winner === 'B' ? '🔴' : '⚪');
        const iconB = winner === 'B' ? '🟢' : (winner === 'A' ? '🔴' : '⚪');
        return `
            <div class="comp-metric-row">
                <span class="comp-metric-val">${iconA} ${valA}</span>
                <span class="comp-metric-lbl">${lbl}</span>
                <span class="comp-metric-val">${valB} ${iconB}</span>
            </div>
        `;
    };
    
    const listA = document.getElementById('compListA');
    const listB = document.getElementById('compListB');
    
    let html = "";
    html += makeRow("Genel SEO Skoru", `${a.scores.total_score}/100`, `${b.scores.total_score}/100`, winners.total_score);
    html += makeRow("On-Page Skoru", `${a.scores.on_page_score}/25`, `${b.scores.on_page_score}/25`, winners.on_page_score);
    html += makeRow("Güvenlik Skoru", `${a.scores.security_score}/25`, `${b.scores.security_score}/25`, winners.security_score);
    html += makeRow("İçerik Skoru", `${a.scores.content_score}/25`, `${b.scores.content_score}/25`, winners.content_score);
    html += makeRow("E-E-A-T Skoru", `${a.scores.eeat_score}/25`, `${b.scores.eeat_score}/25`, winners.eeat_score);
    html += makeRow("GEO/AIO Skoru", `${a.scores.geo_score}/100`, `${b.scores.geo_score}/100`, winners.geo_score);
    
    html += `<div style="padding: 10px; text-align:center; font-weight:bold; color:var(--text-secondary); font-size:12px;">META & İÇERİK DETAYLARI</div>`;
    
    html += makeRow("Title Uzunluğu", `${a.meta.title_len} karakter`, `${b.meta.title_len} karakter`, a.meta.title_len >= 50 && a.meta.title_len <= 60 ? 'A' : 'B');
    html += makeRow("H1 Başlık Sayısı", `${a.meta.h1_count} H1`, `${b.meta.h1_count} H1`, a.meta.h1_count === 1 ? 'A' : 'B');
    html += makeRow("Kelime Sayısı", `${a.content.word_count} kelime`, `${b.content.word_count} kelime`, a.content.word_count > b.content.word_count ? 'A' : 'B');
    html += makeRow("Anahtar Kelime Yoğunluğu", `%${a.content.density}`, `%${b.content.density}`, a.content.density >= 1 && a.content.density <= 3.5 ? 'A' : 'B');
    
    listA.innerHTML = html;
    listB.innerHTML = html; // they both share the middle-aligned structure row
}

// ==========================================================================
// 6. Academy Lessons & Quiz Controller
// ==========================================================================
function loadLesson(lessonId) {
    const lesson = LESSONS[lessonId];
    if (lesson) {
        document.getElementById('lessonTitle').textContent = lesson.title;
        document.getElementById('lessonContent').innerHTML = lesson.content;
    }
}

function startQuiz() {
    currentQuizIndex = 0;
    quizScore = 0;
    document.getElementById('quizStartArea').classList.add('hidden');
    document.getElementById('quizScoreArea').classList.add('hidden');
    document.getElementById('quizPlayArea').classList.remove('hidden');
    
    showQuizQuestion();
}

function showQuizQuestion() {
    const question = QUIZ_QUESTIONS[currentQuizIndex];
    document.getElementById('quizQuestionNum').textContent = currentQuizIndex + 1;
    document.getElementById('quizQuestionText').textContent = question.q;
    
    const container = document.getElementById('quizOptionsContainer');
    container.innerHTML = question.options.map((opt, idx) => {
        return `<button class="quiz-opt-btn" onclick="submitQuizAnswer(${idx})">${opt}</button>`;
    }).join('');
    
    document.getElementById('quizFeedbackArea').classList.add('hidden');
}

function submitQuizAnswer(selectedIndex) {
    const question = QUIZ_QUESTIONS[currentQuizIndex];
    const buttons = document.querySelectorAll('#quizOptionsContainer .quiz-opt-btn');
    
    // Disable all options
    buttons.forEach(btn => btn.disabled = true);
    
    const feedbackArea = document.getElementById('quizFeedbackArea');
    const feedbackTitle = document.getElementById('quizFeedbackTitle');
    const feedbackText = document.getElementById('quizFeedbackText');
    
    feedbackArea.classList.remove('hidden');
    feedbackText.textContent = question.explanation;
    
    if (selectedIndex === question.correct) {
        quizScore++;
        buttons[selectedIndex].classList.add('correct');
        feedbackTitle.textContent = "✅ Doğru Cevap!";
        feedbackTitle.style.color = "var(--success)";
    } else {
        buttons[selectedIndex].classList.add('incorrect');
        buttons[question.correct].classList.add('correct');
        feedbackTitle.textContent = "❌ Yanlış Cevap!";
        feedbackTitle.style.color = "var(--danger)";
    }
}

function nextQuizQuestion() {
    currentQuizIndex++;
    if (currentQuizIndex < QUIZ_QUESTIONS.length) {
        showQuizQuestion();
    } else {
        finishQuiz();
    }
}

function finishQuiz() {
    document.getElementById('quizPlayArea').classList.add('hidden');
    const scoreArea = document.getElementById('quizScoreArea');
    scoreArea.classList.remove('hidden');
    
    const scoreVal = document.getElementById('quizFinalScore');
    scoreVal.textContent = `${quizScore} / ${QUIZ_QUESTIONS.length}`;
    
    const evalText = document.getElementById('quizScoreEval');
    if (quizScore === QUIZ_QUESTIONS.length) {
        evalText.textContent = "Mükemmel! Tam puan aldınız. SEO Uzmanı olmaya hazırsınız! 🚀";
        evalText.style.color = "var(--success)";
    } else if (quizScore >= 11) {
        evalText.textContent = "Çok İyi! SEO temellerine ve 2026 trendlerine oldukça hakimsiniz. 🌟";
        evalText.style.color = "var(--primary)";
    } else if (quizScore >= 7) {
        evalText.textContent = "Orta Düzey. Bazı teknik metrikleri dersleri tekrar okuyarak pekiştirmelisiniz. 📚";
        evalText.style.color = "var(--warning)";
    } else {
        evalText.textContent = "Geliştirilmeli. SEO Akademi derslerini baştan sona dikkatlice okuyup tekrar deneyin. 🦾";
        evalText.style.color = "var(--danger)";
    }
}

function restartQuiz() {
    startQuiz();
}
