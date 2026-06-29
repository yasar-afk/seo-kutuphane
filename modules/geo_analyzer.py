import urllib.parse
import re
import requests
from bs4 import BeautifulSoup

def analyze_geo_readiness(url, soup, auditor_eeat_data):
    """
    Performs AIO/GEO (AI Search Engine Optimization) and E-E-A-T readiness check.
    """
    url_parsed = urllib.parse.urlparse(url)
    base_url = f"{url_parsed.scheme}://{url_parsed.netloc}"
    
    results = {
        "llmstxt_exists": False,
        "llmsfulltxt_exists": False,
        "llmstxt_url": f"{base_url}/llms.txt",
        "quick_answer_present": False,
        "first_paragraph_length": 0,
        "has_question_headings": False,
        "question_headings_list": [],
        "has_lists": False,
        "list_count": 0,
        "has_tables": False,
        "table_count": 0,
        "has_citations": False,
        "citation_count": 0,
        "geo_score": 0,
        "passed_geo_audits": [],
        "warnings_geo": []
    }
    
    # 1. Check llms.txt & llms-full.txt
    headers = {
        'User-Agent': 'Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html) SEO-Pilot/1.0'
    }
    try:
        r1 = requests.head(f"{base_url}/llms.txt", timeout=4, headers=headers, allow_redirects=True)
        results["llmstxt_exists"] = r1.status_code == 200
    except Exception:
        pass
        
    try:
        r2 = requests.head(f"{base_url}/llms-full.txt", timeout=4, headers=headers, allow_redirects=True)
        results["llmsfulltxt_exists"] = r2.status_code == 200
    except Exception:
        pass
        
    # 2. Quick Answer Block (BLUF - Bottom Line Up Front)
    # Check the first few paragraphs. If one is short, factual, and direct, it serves as a Quick Answer.
    paragraphs = soup.find_all('p')
    first_p_text = ""
    for p in paragraphs[:3]:
        text = p.get_text().strip()
        # Avoid empty paragraphs or cookie notices
        if len(text) > 40 and not any(kw in text.lower() for kw in ['çerez', 'cookie', 'izin', 'accept', 'politikamız']):
            first_p_text = text
            break
            
    if first_p_text:
        words = first_p_text.split()
        results["first_paragraph_length"] = len(words)
        # Ideal quick answer: 30 - 80 words, starts with a definition style or direct assertion
        if 20 <= len(words) <= 90:
            results["quick_answer_present"] = True
            
    # 3. Question-based Headings
    # Check if headings start with question words or end with question marks
    question_regex = re.compile(r'^(nedir|nasıl|neden|niçin|kim|hangisi|what|how|why|who|which)\b|\?$', re.IGNORECASE)
    headings = soup.find_all(['h1', 'h2', 'h3', 'h4'])
    
    q_headings = []
    for h in headings:
        text = h.get_text().strip()
        if question_regex.search(text):
            q_headings.append(text)
            
    results["has_question_headings"] = len(q_headings) > 0
    results["question_headings_list"] = q_headings[:10]
    
    # 4. Lists & Listicles
    lists = soup.find_all(['ol', 'ul'])
    results["has_lists"] = len(lists) > 0
    results["list_count"] = len(lists)
    
    # 5. Tables
    tables = soup.find_all('table')
    results["has_tables"] = len(tables) > 0
    results["table_count"] = len(tables)
    
    # 6. Citations & Numerical Data
    # Look for footnote styles [1], [2], percentages, or source citations
    page_text = soup.get_text()
    citations_found = re.findall(r'(\[\d+\]|%\s*\d+|\d+\s*%|\bsource\b|\bkaynak\b)', page_text.lower())
    results["has_citations"] = len(citations_found) > 0
    results["citation_count"] = len(citations_found)
    
    # 7. Calculate GEO Score (0-100)
    score = 0
    
    # llms.txt (20 points)
    if results["llmstxt_exists"]:
        score += 20
        results["passed_geo_audits"].append("llms.txt dosyası sitenin kök dizininde mevcut. AI Crawler'lar içeriği kolayca parse edebilir.")
    else:
        results["warnings_geo"].append("llms.txt dosyası bulunamadı. Yapay zeka arama motorları (GEO) için sitenizde bu rehber dosyayı oluşturmanız önerilir.")
        
    # Quick Answer (25 points)
    if results["quick_answer_present"]:
        score += 25
        results["passed_geo_audits"].append(f"Sayfa başında ideal uzunlukta ({results['first_paragraph_length']} kelime) direkt cevap bloku (BLUF) tespit edildi.")
    else:
        results["warnings_geo"].append("Sayfa başında yapay zeka özetleri için taranabilir kısa ve net bir cevap bloku (BLUF - Bottom Line Up Front) bulunmuyor.")
        
    # Lists & Tables (20 points)
    if results["has_lists"] or results["has_tables"]:
        score += 20
        results["passed_geo_audits"].append(f"Yapısal zenginlik mevcut: {results['list_count']} liste, {results['table_count']} tablo bulundu. Yapay zeka bu formatları alıntılamayı tercih eder.")
    else:
        results["warnings_geo"].append("Sayfada liste veya karşılaştırma tablosu bulunmuyor. AI arama motorları yapılandırılmış listeleri daha çok alıntılar.")
        
    # Question Headings (15 points)
    if results["has_question_headings"]:
        score += 15
        results["passed_geo_audits"].append(f"Soru-Cevap uyumlu başlıklar tespit edildi ({len(q_headings)} adet).")
    else:
        results["warnings_geo"].append("Başlıklarınız soru formatında değil. Kullanıcıların arama motorlarına/AI'a sorduğu soruları (H2/H3 olarak) doğrudan yanıtlamak GEO için etkilidir.")
        
    # E-E-A-T proxies from auditor (20 points)
    eeat_score_contrib = 0
    eeat_checks = [
        auditor_eeat_data.get('has_author_signature', False),
        auditor_eeat_data.get('has_about_page', False),
        auditor_eeat_data.get('has_contact_page', False),
        auditor_eeat_data.get('has_privacy_policy', False)
    ]
    passed_eeat_count = sum(1 for c in eeat_checks if c)
    eeat_score_contrib = passed_eeat_count * 5
    score += eeat_score_contrib
    
    if passed_eeat_count >= 3:
        results["passed_geo_audits"].append(f"E-E-A-T sinyalleri güçlü ({passed_eeat_count}/4 temel unsur mevcut).")
    else:
        results["warnings_geo"].append(f"Zayıf E-E-A-T yapısı ({passed_eeat_count}/4 unsur mevcut). AI motorları güvenilir yazar ve kurumsal kimlikleri tercih eder.")
        
    results["geo_score"] = score
    
    return results
