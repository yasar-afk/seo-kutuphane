from modules.auditor import audit_url
from modules.geo_analyzer import analyze_geo_readiness
from bs4 import BeautifulSoup
import requests

def compare_sites(url_a, url_b, target_keyword=None):
    """
    Runs full audits on both websites and returns a comparative side-by-side analysis.
    """
    audit_a = audit_url(url_a, target_keyword)
    audit_b = audit_url(url_b, target_keyword)
    
    if not audit_a["success"]:
        return {"success": False, "error": f"Site A analiz edilemedi: {audit_a['error']}"}
    if not audit_b["success"]:
        return {"success": False, "error": f"Site B analiz edilemedi: {audit_b['error']}"}
        
    # Inject GEO score checks for comparison
    # Site A GEO
    try:
        res_a = requests.get(url_a, timeout=10, headers={'User-Agent': 'Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)'})
        soup_a = BeautifulSoup(res_a.text, 'html.parser')
        geo_a = analyze_geo_readiness(url_a, soup_a, audit_a["metrics"]["eeat"])
        audit_a["score_summary"]["geo_score"] = geo_a["geo_score"]
    except Exception:
        audit_a["score_summary"]["geo_score"] = 0
        
    # Site B GEO
    try:
        res_b = requests.get(url_b, timeout=10, headers={'User-Agent': 'Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)'})
        soup_b = BeautifulSoup(res_b.text, 'html.parser')
        geo_b = analyze_geo_readiness(url_b, soup_b, audit_b["metrics"]["eeat"])
        audit_b["score_summary"]["geo_score"] = geo_b["geo_score"]
    except Exception:
        audit_b["score_summary"]["geo_score"] = 0
        
    # Build comparison comparison object
    comparison = {
        "success": True,
        "site_a": {
            "url": url_a,
            "scores": audit_a["score_summary"],
            "meta": {
                "title": audit_a["metrics"]["on_page"]["title"],
                "title_len": audit_a["metrics"]["on_page"]["title_length"],
                "desc": audit_a["metrics"]["on_page"]["meta_description"],
                "desc_len": audit_a["metrics"]["on_page"]["meta_description_length"],
                "h1_count": audit_a["metrics"]["on_page"]["h1_count"]
            },
            "content": {
                "word_count": audit_a["metrics"]["content"]["word_count"],
                "text_ratio": audit_a["metrics"]["content"]["text_ratio_percent"],
                "density": audit_a["metrics"]["content"]["keyword_density_percent"] if target_keyword else 0
            },
            "security": {
                "is_https": audit_a["metrics"]["security_ssl"]["is_https"],
                "ssl_valid": audit_a["metrics"]["security_ssl"]["ssl_valid"]
            }
        },
        "site_b": {
            "url": url_b,
            "scores": audit_b["score_summary"],
            "meta": {
                "title": audit_b["metrics"]["on_page"]["title"],
                "title_len": audit_b["metrics"]["on_page"]["title_length"],
                "desc": audit_b["metrics"]["on_page"]["meta_description"],
                "desc_len": audit_b["metrics"]["on_page"]["meta_description_length"],
                "h1_count": audit_b["metrics"]["on_page"]["h1_count"]
            },
            "content": {
                "word_count": audit_b["metrics"]["content"]["word_count"],
                "text_ratio": audit_b["metrics"]["content"]["text_ratio_percent"],
                "density": audit_b["metrics"]["content"]["keyword_density_percent"] if target_keyword else 0
            },
            "security": {
                "is_https": audit_b["metrics"]["security_ssl"]["is_https"],
                "ssl_valid": audit_b["metrics"]["security_ssl"]["ssl_valid"]
            }
        },
        "winners": {}
    }
    
    # Calculate Winners
    # Total Score
    tot_a = audit_a["score_summary"]["total_score"]
    tot_b = audit_b["score_summary"]["total_score"]
    comparison["winners"]["total_score"] = "A" if tot_a > tot_b else ("B" if tot_b > tot_a else "TIE")
    
    # On-Page
    op_a = audit_a["score_summary"]["on_page_score"]
    op_b = audit_b["score_summary"]["on_page_score"]
    comparison["winners"]["on_page_score"] = "A" if op_a > op_b else ("B" if op_b > op_a else "TIE")
    
    # Content
    co_a = audit_a["score_summary"]["content_score"]
    co_b = audit_b["score_summary"]["content_score"]
    comparison["winners"]["content_score"] = "A" if co_a > co_b else ("B" if co_b > co_a else "TIE")
    
    # Security
    sec_a = audit_a["score_summary"]["security_score"]
    sec_b = audit_b["score_summary"]["security_score"]
    comparison["winners"]["security_score"] = "A" if sec_a > sec_b else ("B" if sec_b > sec_a else "TIE")
    
    # EEAT
    eat_a = audit_a["score_summary"]["eeat_score"]
    eat_b = audit_b["score_summary"]["eeat_score"]
    comparison["winners"]["eeat_score"] = "A" if eat_a > eat_b else ("B" if eat_b > eat_a else "TIE")
    
    # GEO
    geo_score_a = audit_a["score_summary"]["geo_score"]
    geo_score_b = audit_b["score_summary"]["geo_score"]
    comparison["winners"]["geo_score"] = "A" if geo_score_a > geo_score_b else ("B" if geo_score_b > geo_score_a else "TIE")
    
    return comparison
