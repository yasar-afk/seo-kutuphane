import csv
import io
import json

def export_crawl_to_csv(pages_list):
    """
    Exports crawled page results into CSV format.
    pages_list: List of dicts representing crawl_pages.
    """
    output = io.StringIO()
    writer = csv.writer(output)
    
    # Header
    writer.writerow(['URL', 'Durum Kodu', 'Yönlendirme Adresi', 'Başlık (Title)', 'H1 Etiketi', 'Noindex mi?', 'Robots Engeli var mı?', 'Tarama Derinliği'])
    
    for page in pages_list:
        writer.writerow([
            page.get('url', ''),
            page.get('status_code', '') or 'Engellendi/Hata',
            page.get('redirect_to', '') or '',
            page.get('title', '') or '',
            page.get('h1', '') or '',
            'Evet' if page.get('is_noindex') else 'Hayır',
            'Evet' if page.get('is_blocked_robots') else 'Hayır',
            page.get('depth', 0)
        ])
        
    return output.getvalue()

def export_keywords_to_csv(keywords_list):
    """
    Exports tracked keywords.
    """
    output = io.StringIO()
    writer = csv.writer(output)
    
    writer.writerow(['Anahtar Kelime', 'Hedef URL', 'Arama Hacmi', 'Zorluk Skoru', 'Notlar', 'Kayıt Tarihi'])
    
    for kw in keywords_list:
        writer.writerow([
            kw.get('keyword', ''),
            kw.get('target_url', ''),
            kw.get('search_volume', 0),
            kw.get('difficulty_score', 0),
            kw.get('notes', ''),
            kw.get('created_at', '')
        ])
        
    return output.getvalue()

def generate_html_report(audit_data):
    """
    Generates a beautiful standalone HTML report of a single-page SEO audit.
    Includes a printing stylesheet so the user can easily print or save as PDF.
    """
    metrics = audit_data.get("metrics", {})
    scores = audit_data.get("score_summary", {})
    url = audit_data.get("url", "")
    time_str = audit_data.get("audit_time", "")
    
    # Generate warning list
    warnings_li = "".join([f"<li>⚠️ {w}</li>" for w in audit_data.get("warnings", [])])
    criticals_li = "".join([f"<li class='critical'>🔴 {c}</li>" for c in audit_data.get("critical_issues", [])])
    passed_li = "".join([f"<li>✅ {p}</li>" for p in audit_data.get("passed_audits", [])])
    
    if not warnings_li:
        warnings_li = "<li>Hafif sorun veya uyarı bulunamadı.</li>"
    if not criticals_li:
        criticals_li = "<li>Kritik hata bulunamadı! Harika iş.</li>"
    if not passed_li:
        passed_li = "<li>Başarılı test bulunmuyor.</li>"
        
    html = f"""<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SEO Denetim Raporu - {url}</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-color: #f8fafc;
            color: #1e293b;
            margin: 0;
            padding: 40px 20px;
        }}
        .container {{
            max-width: 900px;
            margin: 0 auto;
            background-color: #ffffff;
            padding: 40px;
            border-radius: 12px;
            box-shadow: 0 4px 6px -1px rgb(0 0 0 / 0.1), 0 2px 4px -2px rgb(0 0 0 / 0.1);
        }}
        h1 {{
            color: #0f172a;
            margin-top: 0;
            border-bottom: 2px solid #e2e8f0;
            padding-bottom: 20px;
        }}
        .meta-info {{
            font-size: 14px;
            color: #64748b;
            margin-bottom: 30px;
        }}
        .score-board {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            gap: 20px;
            margin-bottom: 40px;
        }}
        .score-card {{
            background-color: #f1f5f9;
            padding: 20px;
            border-radius: 8px;
            text-align: center;
        }}
        .score-card .val {{
            font-size: 32px;
            font-weight: bold;
            color: #2563eb;
            margin-top: 10px;
        }}
        .score-card.total .val {{
            color: #10b981;
        }}
        .section-title {{
            font-size: 20px;
            font-weight: bold;
            color: #334155;
            margin-top: 30px;
            margin-bottom: 15px;
            border-left: 4px solid #2563eb;
            padding-left: 10px;
        }}
        ul {{
            list-style: none;
            padding-left: 0;
        }}
        li {{
            padding: 12px;
            margin-bottom: 8px;
            background-color: #f8fafc;
            border-left: 4px solid #e2e8f0;
            border-radius: 0 4px 4px 0;
            font-size: 15px;
        }}
        li.critical {{
            background-color: #fef2f2;
            border-left-color: #ef4444;
            color: #991b1b;
        }}
        li:hover {{
            background-color: #f1f5f9;
        }}
        .footer {{
            margin-top: 50px;
            text-align: center;
            font-size: 12px;
            color: #94a3b8;
            border-top: 1px solid #e2e8f0;
            padding-top: 20px;
        }}
        .print-btn {{
            background-color: #2563eb;
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 6px;
            cursor: pointer;
            font-size: 14px;
            font-weight: bold;
            margin-bottom: 20px;
        }}
        .print-btn:hover {{
            background-color: #1d4ed8;
        }}
        
        @media print {{
            .print-btn {{ display: none; }}
            body {{ padding: 0; background-color: white; }}
            .container {{ box-shadow: none; padding: 0; }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <button class="print-btn" onclick="window.print()">📄 Raporu Yazdır / PDF Kaydet</button>
        <h1>SEO Denetim Raporu</h1>
        <div class="meta-info">
            <strong>Analiz Edilen Sayfa:</strong> <a href="{url}" target="_blank">{url}</a><br>
            <strong>Tarih:</strong> {time_str} (UTC) | Generated by SEO-Pilot
        </div>
        
        <div class="score-board">
            <div class="score-card total">
                <div>Genel SEO Skoru</div>
                <div class="val">{scores.get('total_score', 0)} / 100</div>
            </div>
            <div class="score-card">
                <div>On-Page Skoru</div>
                <div class="val">{scores.get('on_page_score', 0)} / 25</div>
            </div>
            <div class="score-card">
                <div>Güvenlik Skoru</div>
                <div class="val">{scores.get('security_score', 0)} / 25</div>
            </div>
            <div class="score-card">
                <div>İçerik Skoru</div>
                <div class="val">{scores.get('content_score', 0)} / 25</div>
            </div>
            <div class="score-card">
                <div>E-E-A-T Skoru</div>
                <div class="val">{scores.get('eeat_score', 0)} / 25</div>
            </div>
        </div>
        
        <div class="section-title">🔴 Kritik Hatalar (Düzeltilmesi Gerekli)</div>
        <ul>{criticals_li}</ul>
        
        <div class="section-title">⚠️ Uyarılar ve Öneriler (Geliştirilebilir)</div>
        <ul>{warnings_li}</ul>
        
        <div class="section-title">✅ Başarılı Geçen Testler</div>
        <ul>{passed_li}</ul>
        
        <div class="footer">
            SEO-Pilot — Yerel Yapay Zeka Destekli SEO Analiz ve Takip Uygulaması
        </div>
    </div>
</body>
</html>
"""
    return html
