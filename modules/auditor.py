import re
import ssl
import socket
import urllib.parse
from datetime import datetime
import requests
from bs4 import BeautifulSoup

def check_ssl_and_headers(url_parsed):
    hostname = url_parsed.hostname
    port = url_parsed.port or 443
    
    result = {
        "is_https": url_parsed.scheme == "https",
        "ssl_valid": False,
        "ssl_expiry": None,
        "ssl_issuer": None,
        "hsts_header": False,
        "security_headers": {
            "Content-Security-Policy": False,
            "X-Frame-Options": False,
            "X-Content-Type-Options": False,
            "Referrer-Policy": False
        }
    }
    
    if not hostname:
        return result
        
    # Check HSTS and Security Headers
    try:
        response = requests.head(f"{url_parsed.scheme}://{url_parsed.netloc}", timeout=5, allow_redirects=True)
        headers = response.headers
        
        result["hsts_header"] = "strict-transport-security" in [k.lower() for k in headers.keys()]
        
        for header_name in result["security_headers"].keys():
            result["security_headers"][header_name] = header_name.lower() in [k.lower() for k in headers.keys()]
    except Exception:
        pass
        
    # Check SSL Certificate Validity
    if url_parsed.scheme == "https":
        try:
            context = ssl.create_default_context()
            with socket.create_connection((hostname, port), timeout=5) as sock:
                with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                    cert = ssock.getpeercert()
                    
                    # Parse certificate expiry
                    if cert and 'notAfter' in cert:
                        expiry_str = cert['notAfter']
                        # Format: "Feb 15 17:00:12 2027 GMT"
                        try:
                            expiry_dt = datetime.strptime(expiry_str, '%b %d %H:%M:%S %Y %Z')
                            result["ssl_expiry"] = expiry_dt.strftime('%Y-%m-%d %H:%M:%S')
                            result["ssl_valid"] = expiry_dt > datetime.utcnow()
                        except ValueError:
                            result["ssl_expiry"] = expiry_str
                            result["ssl_valid"] = True
                            
                    # Get certificate issuer
                    if cert and 'issuer' in cert:
                        issuer_info = dict(x[0] for x in cert['issuer'])
                        result["ssl_issuer"] = issuer_info.get('commonName', 'Bilinmiyor')
        except Exception as e:
            result["ssl_valid"] = False
            result["ssl_error"] = str(e)
            
    return result

def audit_url(url, target_keyword=None):
    """
    Performs a 30+ metric On-Page & Technical SEO audit on a single URL.
    """
    url = url.strip()
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url
        
    url_parsed = urllib.parse.urlparse(url)
    
    results = {
        "url": url,
        "success": False,
        "error": None,
        "audit_time": datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S'),
        "metrics": {
            "on_page": {},
            "speed_performance": {},
            "security_ssl": {},
            "content": {},
            "schema_markup": {},
            "social_media": {},
            "eeat": {},
            "robots_txt": {}
        },
        "score_summary": {
            "on_page_score": 0,
            "security_score": 0,
            "content_score": 0,
            "eeat_score": 0,
            "total_score": 0
        },
        "warnings": [],
        "critical_issues": [],
        "passed_audits": []
    }
    
    # 1. Fetch Page
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html) SEO-Pilot/1.0'
        }
        start_time = datetime.now()
        response = requests.get(url, timeout=12, headers=headers, allow_redirects=True)
        end_time = datetime.now()
        
        results["success"] = True
        response.encoding = response.apparent_encoding or 'utf-8'
        html_content = response.text
        
        # Calculate size & simulated TTFB
        html_size_kb = len(html_content.encode('utf-8')) / 1024
        ttfb_ms = int(response.elapsed.total_seconds() * 1000) # approximate
        
        results["metrics"]["speed_performance"] = {
            "page_size_kb": round(html_size_kb, 2),
            "response_time_ms": ttfb_ms,
            "status_code": response.status_code
        }
        
    except requests.exceptions.Timeout:
        results["error"] = "Zaman Aşımı: Sunucu 12 saniye içinde yanıt vermedi."
        return results
    except requests.exceptions.SSLError:
        results["error"] = "SSL Hatası: Güvenli bağlantı kurulamadı."
        return results
    except requests.exceptions.ConnectionError:
        results["error"] = "Bağlantı Hatası: URL'e erişilemedi."
        return results
    except Exception as e:
        results["error"] = f"Beklenmeyen Hata: {str(e)}"
        return results

    # 2. Parse HTML
    soup = BeautifulSoup(html_content, 'html.parser')
    
    # --- A) Meta & Temel HTML ---
    # Title
    title_tag = soup.find('title')
    title_text = title_tag.get_text().strip() if title_tag else ""
    title_len = len(title_text)
    
    # Description
    desc_tag = soup.find('meta', attrs={'name': 'description'}) or soup.find('meta', attrs={'property': 'og:description'})
    desc_text = desc_tag.get('content', '').strip() if desc_tag else ""
    desc_len = len(desc_text)
    
    # Viewport
    viewport_tag = soup.find('meta', attrs={'name': 'viewport'})
    has_viewport = viewport_tag is not None
    
    # Robots Meta
    robots_meta_tag = soup.find('meta', attrs={'name': 'robots'})
    robots_content = robots_meta_tag.get('content', '').lower() if robots_meta_tag else ""
    is_noindex = 'noindex' in robots_content
    is_nofollow = 'nofollow' in robots_content
    
    # Canonical
    canonical_tag = soup.find('link', attrs={'rel': 'canonical'})
    canonical_url = canonical_tag.get('href', '').strip() if canonical_tag else ""
    is_canonical_self = canonical_url == url or canonical_url == response.url
    
    # Hreflang
    hreflangs = []
    hreflang_tags = soup.find_all('link', attrs={'rel': 'alternate', 'hreflang': True})
    for tag in hreflang_tags:
        hreflangs.append({
            "lang": tag.get('hreflang'),
            "href": tag.get('href')
        })
        
    # Headings
    h1s = [h.get_text().strip() for h in soup.find_all('h1')]
    h2s = [h.get_text().strip() for h in soup.find_all('h2')]
    h3s = [h.get_text().strip() for h in soup.find_all('h3')]
    h4s = [h.get_text().strip() for h in soup.find_all('h4')]
    h5s = [h.get_text().strip() for h in soup.find_all('h5')]
    h6s = [h.get_text().strip() for h in soup.find_all('h6')]
    
    # Heading hierarchy check
    headings_seq = []
    all_headers = soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6'])
    hierarchy_error = False
    last_level = 0
    for h in all_headers:
        level = int(h.name[1])
        headings_seq.append({"level": level, "text": h.get_text().strip()})
        if last_level > 0 and level - last_level > 1:
            hierarchy_error = True
        last_level = level
        
    results["metrics"]["on_page"] = {
        "title": title_text,
        "title_length": title_len,
        "meta_description": desc_text,
        "meta_description_length": desc_len,
        "has_viewport": has_viewport,
        "is_noindex": is_noindex,
        "is_nofollow": is_nofollow,
        "canonical_url": canonical_url,
        "is_canonical_self": is_canonical_self,
        "hreflangs": hreflangs,
        "h1_count": len(h1s),
        "h1_list": h1s,
        "headings_summary": {
            "h1": len(h1s), "h2": len(h2s), "h3": len(h3s),
            "h4": len(h4s), "h5": len(h5s), "h6": len(h6s)
        },
        "headings_sequence": headings_seq[:100], # limit for UI
        "heading_hierarchy_error": hierarchy_error
    }
    
    # --- B) SSL & Security ---
    ssl_results = check_ssl_and_headers(url_parsed)
    results["metrics"]["security_ssl"] = ssl_results
    
    # --- D) Structured Data (Schema.org) --- (Must run BEFORE decompose removes script tags)
    json_ld_blocks = soup.find_all('script', type='application/ld+json')
    schemas_detected = []
    has_valid_json = True
    
    import json
    for block in json_ld_blocks:
        try:
            data = json.loads(block.get_text())
            # Find types (single dict or array)
            def extract_types(obj):
                types = []
                if isinstance(obj, dict):
                    if '@type' in obj:
                        types.append(obj['@type'])
                    for k, v in obj.items():
                        types.extend(extract_types(v))
                elif isinstance(obj, list):
                    for item in obj:
                        types.extend(extract_types(item))
                return types
            
            schemas_detected.extend(extract_types(data))
        except Exception:
            has_valid_json = False
            
    results["metrics"]["schema_markup"] = {
        "schema_blocks_count": len(json_ld_blocks),
        "detected_types": list(set(schemas_detected)),
        "has_valid_json": has_valid_json
    }
    
    # --- E) Open Graph & Social Media --- (Must run BEFORE decompose removes meta tags from soup context)
    og_title = soup.find('meta', attrs={'property': 'og:title'})
    og_desc = soup.find('meta', attrs={'property': 'og:description'})
    og_img = soup.find('meta', attrs={'property': 'og:image'})
    
    tw_card = soup.find('meta', attrs={'name': 'twitter:card'})
    tw_title = soup.find('meta', attrs={'name': 'twitter:title'})
    tw_img = soup.find('meta', attrs={'name': 'twitter:image'})
    
    results["metrics"]["social_media"] = {
        "og_title": og_title.get('content', '') if og_title else "",
        "og_description": og_desc.get('content', '') if og_desc else "",
        "og_image": og_img.get('content', '') if og_img else "",
        "twitter_card": tw_card.get('content', '') if tw_card else "",
        "twitter_title": tw_title.get('content', '') if tw_title else "",
        "twitter_image": tw_img.get('content', '') if tw_img else ""
    }
    
    # --- C) Content Analysis ---
    # Remove script/style (AFTER schema & social extractions above)
    for s in soup(["script", "style", "noscript", "iframe"]):
        s.decompose()
    page_text = soup.get_text()
    
    # Clean whitespace and words
    words = re.findall(r'\b\w+\b', page_text.lower())
    word_count = len(words)
    
    # Text/HTML ratio
    text_size = len(page_text.encode('utf-8'))
    html_size = len(html_content.encode('utf-8'))
    text_ratio = round((text_size / html_size) * 100, 2) if html_size > 0 else 0
    
    # Images audit
    imgs = soup.find_all('img')
    total_imgs = len(imgs)
    missing_alt = []
    lazy_loaded = 0
    modern_format = 0
    
    for img in imgs:
        src = img.get('src', '') or img.get('data-src', '')
        alt = img.get('alt', None)
        loading = img.get('loading', '')
        
        if alt is None or alt.strip() == "":
            missing_alt.append(src)
            
        if loading == 'lazy':
            lazy_loaded += 1
            
        if any(src.lower().endswith(ext) for ext in ['.webp', '.avif']):
            modern_format += 1
        
    # Keyword density analysis (if keyword is supplied)
    density = 0.0
    keyword_in_title = False
    keyword_in_h1 = False
    
    if target_keyword:
        keyword_clean = target_keyword.strip().lower()
        keyword_count = len(re.findall(r'\b' + re.escape(keyword_clean) + r'\b', page_text.lower()))
        density = round((keyword_count / word_count) * 100, 2) if word_count > 0 else 0
        
        keyword_in_title = keyword_clean in title_text.lower()
        keyword_in_h1 = any(keyword_clean in h.lower() for h in h1s)
        
    results["metrics"]["content"] = {
        "word_count": word_count,
        "text_ratio_percent": text_ratio,
        "total_images": total_imgs,
        "missing_alt_count": len(missing_alt),
        "missing_alt_urls": missing_alt[:30],
        "lazy_loaded_images": lazy_loaded,
        "modern_format_images": modern_format,
        "target_keyword": target_keyword,
        "keyword_density_percent": density,
        "keyword_in_title": keyword_in_title,
        "keyword_in_h1": keyword_in_h1
    }
    
    # --- F) E-E-A-T Sinyalleri ---
    has_author = False
    author_selectors = ['[class*="author"]', '[class*="yazar"]', '[id*="author"]', '[id*="yazar"]', 'a[rel="author"]']
    for sel in author_selectors:
        if soup.select(sel):
            has_author = True
            break
            
    # Check about/contact/privacy links
    has_about_link = False
    has_contact_link = False
    has_privacy_link = False
    
    links = soup.find_all('a', href=True)
    about_regex = re.compile(r'(hakkimizda|hakkimiz-da|hakkinda|hakkinda-da|about|who-we-are)', re.IGNORECASE)
    contact_regex = re.compile(r'(iletisim|contact|bize-ulasin|bize-ulas)', re.IGNORECASE)
    privacy_regex = re.compile(r'(gizlilik|privacy|terms|sartlar|kullanim-kosullari)', re.IGNORECASE)
    
    external_citations = 0
    for link in links:
        href = link.get('href', '')
        if about_regex.search(href):
            has_about_link = True
        if contact_regex.search(href):
            has_contact_link = True
        if privacy_regex.search(href):
            has_privacy_link = True
            
        # Count trusted external domains (e.g. wikipedia, .edu, .gov)
        if href.startswith(('http://', 'https://')):
            link_parsed = urllib.parse.urlparse(href)
            if link_parsed.hostname and link_parsed.hostname != url_parsed.hostname:
                if any(ext in link_parsed.hostname for ext in ['wikipedia.org', '.gov', '.edu', 'w3.org']):
                    external_citations += 1
                    
    # Date modification
    date_mod = soup.find('meta', attrs={'property': 'article:modified_time'}) or soup.find('meta', attrs={'name': 'revised'})
    has_date = date_mod is not None or "modified" in page_text.lower() or "güncellenme" in page_text.lower()
    
    results["metrics"]["eeat"] = {
        "has_author_signature": has_author,
        "has_about_page": has_about_link,
        "has_contact_page": has_contact_link,
        "has_privacy_policy": has_privacy_link,
        "has_last_modified_date": has_date,
        "external_trusted_citations": external_citations
    }
    
    # 3. Calculate Section Scores & Compile Audit Messages
    # --- On-Page Score (max 25) ---
    on_page_score = 0
    # Title checks
    if title_len >= 50 and title_len <= 60:
        on_page_score += 6
        results["passed_audits"].append("Başlık uzunluğu ideal sınırda (50-60 karakter).")
    elif title_len > 0:
        on_page_score += 3
        results["warnings"].append(f"Başlık uzunluğu ideal aralığın dışında (Uzunluk: {title_len} karakter). 50-60 karakter önerilir.")
    else:
        results["critical_issues"].append("Sayfa başlığı (Title) bulunamadı!")
        
    # Meta Description checks
    if desc_len >= 140 and desc_len <= 160:
        on_page_score += 6
        results["passed_audits"].append("Meta açıklama uzunluğu ideal sınırda (140-160 karakter).")
    elif desc_len > 0:
        on_page_score += 3
        results["warnings"].append(f"Meta açıklama uzunluğu ideal aralığın dışında (Uzunluk: {desc_len} karakter). 140-160 karakter önerilir.")
    else:
        results["critical_issues"].append("Meta açıklaması (Meta Description) bulunamadı!")
        
    # H1 counts
    if len(h1s) == 1:
        on_page_score += 5
        results["passed_audits"].append("Sayfada tam olarak 1 adet H1 etiketi kullanılmış.")
    elif len(h1s) > 1:
        results["warnings"].append(f"Sayfada birden fazla ({len(h1s)}) H1 etiketi var. Her sayfada tek bir H1 bulunmalıdır.")
    else:
        results["critical_issues"].append("Sayfada H1 etiketi bulunamadı! H1, arama motorlarına sayfa konusunu bildirir.")
        
    # Heading hierarchy
    if not hierarchy_error:
        on_page_score += 4
        results["passed_audits"].append("Başlık hiyerarşisi (H1-H6) sıralı ve düzenli.")
    else:
        results["warnings"].append("Başlık yapısında hiyerarşi atlaması tespit edildi (Örn: H1'den doğrudan H3'e geçiş).")
        
    # Viewport & Canonical
    if has_viewport:
        on_page_score += 2
        results["passed_audits"].append("Viewport etiketi mevcut, sayfa mobil uyumlu.")
    else:
        results["critical_issues"].append("Viewport etiketi eksik! Mobil kullanıcı deneyimi ve SEO için zorunludur.")
        
    if is_canonical_self:
        on_page_score += 2
        results["passed_audits"].append("Canonical etiketi mevcut ve kendini işaret ediyor.")
    elif canonical_url:
        results["warnings"].append(f"Canonical etiketi farklı bir adresi işaret ediyor: {canonical_url}")
    else:
        results["warnings"].append("Canonical (özgün URL) etiketi bulunamadı.")
        
    # --- Security Score (max 25) ---
    security_score = 0
    if ssl_results["is_https"]:
        security_score += 10
        results["passed_audits"].append("Güvenli protokol (HTTPS) kullanılıyor.")
    else:
        results["critical_issues"].append("Web sitesi güvenli olmayan HTTP protokolünü kullanıyor!")
        
    if ssl_results["ssl_valid"]:
        security_score += 5
        results["passed_audits"].append("SSL Sertifikası geçerli.")
    elif ssl_results["is_https"]:
        results["critical_issues"].append("SSL Sertifikası geçersiz veya süresi dolmuş!")
        
    if ssl_results["hsts_header"]:
        security_score += 5
        results["passed_audits"].append("HSTS güvenlik başlığı etkinleştirilmiş.")
    else:
        results["warnings"].append("HSTS (Strict-Transport-Security) başlığı bulunamadı.")
        
    sec_headers_present = sum(1 for v in ssl_results["security_headers"].values() if v)
    if sec_headers_present >= 2:
        security_score += 5
        results["passed_audits"].append(f"Güvenlik başlıklarının çoğu aktif ({sec_headers_present}/4).")
    else:
        results["warnings"].append(f"Güvenlik başlıkları eksik ({4 - sec_headers_present}/4 eksik).")
        
    # --- Content Score (max 25) ---
    content_score = 0
    # Word count
    if word_count >= 600:
        content_score += 8
        results["passed_audits"].append(f"Sayfa içerik uzunluğu ideal düzeyde ({word_count} kelime).")
    elif word_count >= 300:
        content_score += 4
        results["warnings"].append(f"Sayfa kelime sayısı sınırda ({word_count} kelime). En az 600 kelime önerilir.")
    else:
        results["critical_issues"].append(f"Sayfa kelime sayısı çok az ({word_count} kelime). Zayıf içerik uyarısı!")
        
    # Text ratio
    if text_ratio >= 15.0:
        content_score += 5
        results["passed_audits"].append(f"Metin/Kod oranı iyi (%{text_ratio}).")
    else:
        results["warnings"].append(f"Düşük Metin/Kod oranı (%{text_ratio}). Sayfada çok fazla kod veya az içerik var.")
        
    # Image Alts
    if total_imgs == 0:
        content_score += 7
        results["passed_audits"].append("Sayfada görsel bulunmuyor, görsel SEO optimizasyonu gerekmiyor.")
    elif len(missing_alt) == 0:
        content_score += 7
        results["passed_audits"].append("Harika! Tüm görsellerde 'alt' açıklaması mevcut.")
    else:
        pct_missing = round((len(missing_alt) / total_imgs) * 100, 1)
        results["warnings"].append(f"Görsellerin %{pct_missing}'inde ({len(missing_alt)} görsel) 'alt' etiketi eksik.")
        
    # Image formatting & lazy loading
    if total_imgs > 0 and lazy_loaded > 0:
        content_score += 3
        results["passed_audits"].append("Görsellerde lazy-loading (yavaş yükleme) uygulanmış.")
    elif total_imgs > 0:
        results["warnings"].append("Görsellerde lazy loading (loading='lazy') tespit edilmedi. Sayfa yükleme hızını düşürebilir.")
        
    if total_imgs > 0 and modern_format > 0:
        content_score += 2
        results["passed_audits"].append("Yeni nesil görsel formatları (WebP/AVIF) kullanılıyor.")
    elif total_imgs > 0:
        results["warnings"].append("Tüm görseller eski formatta (PNG/JPG). WebP veya AVIF'e çevrilerek boyut azaltılabilir.")
        
    # --- EEAT Score (max 25) ---
    eeat_score = 0
    if has_author:
        eeat_score += 5
        results["passed_audits"].append("Yazar imzası veya yazar bilgisi sayfada yer alıyor.")
    else:
        results["warnings"].append("Yazar (Author) bilgisi bulunamadı. E-E-A-T için yazarın belirtilmesi önemlidir.")
        
    if has_about_link and has_contact_link:
        eeat_score += 8
        results["passed_audits"].append("Hakkımızda ve İletişim sayfalarına bağlantılar mevcut.")
    else:
        results["warnings"].append("Hakkımızda veya İletişim sayfalarına giden linkler eksik.")
        
    if has_privacy_link:
        eeat_score += 4
        results["passed_audits"].append("Gizlilik Politikası veya Kullanım Şartları linki mevcut.")
    else:
        results["critical_issues"].append("Gizlilik Politikası linki bulunamadı. Güvenilirlik ve yasallık için zorunludur.")
        
    if has_date:
        eeat_score += 4
        results["passed_audits"].append("İçeriğin güncellenme/yayınlanma tarihi belirtilmiş.")
    else:
        results["warnings"].append("İçerik yayın/güncellenme tarihi bulunamadı.")
        
    if external_citations >= 1:
        eeat_score += 4
        results["passed_audits"].append(f"Otoriter dış kaynaklara atıfta bulunulmuş ({external_citations} link).")
    else:
        results["warnings"].append("Güvenilir dış sitelere (Wikipedia, resmi kaynaklar vb.) atıf/link verilmemiş.")
        
    # Compile final score summaries
    results["score_summary"] = {
        "on_page_score": on_page_score,
        "security_score": security_score,
        "content_score": content_score,
        "eeat_score": eeat_score,
        "total_score": on_page_score + security_score + content_score + eeat_score
    }
    
    return results
