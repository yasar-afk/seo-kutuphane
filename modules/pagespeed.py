import requests
import urllib.parse
from config import PAGESPEED_API_KEY

def get_pagespeed_metrics(url, strategy='mobile'):
    """
    Fetches Core Web Vitals and Lighthouse metrics from Google PageSpeed Insights API.
    """
    url_encoded = urllib.parse.quote_plus(url)
    api_url = f"https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url={url_encoded}&strategy={strategy}"
    
    if PAGESPEED_API_KEY:
        api_url += f"&key={PAGESPEED_API_KEY}"
        
    result = {
        "success": False,
        "error": None,
        "strategy": strategy,
        "lighthouse_scores": {
            "performance": None,
            "accessibility": None,
            "best_practices": None,
            "seo": None
        },
        "core_web_vitals": {
            "lcp_s": None,
            "inp_ms": None,
            "cls": None,
            "ttfb_s": None,
            "fcp_s": None,
            "tbt_ms": None
        },
        "raw_metrics": {}
    }
    
    try:
        # Increase timeout because PageSpeed API takes a while to render and analyze (usually 15-25s)
        response = requests.get(api_url, timeout=30)
        
        if response.status_code != 200:
            error_data = response.json()
            error_msg = error_data.get('error', {}).get('message', f'HTTP Error {response.status_code}')
            result["error"] = f"PageSpeed API Hatası: {error_msg}"
            return result
            
        data = response.json()
        result["success"] = True
        
        # 1. Extract Lighthouse Scores (0-100)
        categories = data.get('lighthouseResult', {}).get('categories', {})
        for cat_name in result["lighthouse_scores"].keys():
            cat_data = categories.get(cat_name, {})
            score = cat_data.get('score')
            if score is not None:
                result["lighthouse_scores"][cat_name] = int(score * 100)
                
        # 2. Extract Core Web Vitals Lab Metrics
        audits = data.get('lighthouseResult', {}).get('audits', {})
        
        # Largest Contentful Paint (LCP)
        lcp_audit = audits.get('largest-contentful-paint', {})
        lcp_val = lcp_audit.get('numericValue') # in ms
        if lcp_val is not None:
            result["core_web_vitals"]["lcp_s"] = round(lcp_val / 1000, 2)
            
        # Cumulative Layout Shift (CLS)
        cls_audit = audits.get('cumulative-layout-shift', {})
        cls_val = cls_audit.get('numericValue')
        if cls_val is not None:
            result["core_web_vitals"]["cls"] = round(cls_val, 3)
            
        # Interaction to Next Paint (INP) / Total Blocking Time (TBT)
        # Note: Lab tests simulate load and use Total Blocking Time (TBT) as a proxy for interactivity since there is no real user interaction.
        # CruX (Chrome User Experience Report) fields contain actual field INP, if available. Let's look for field data first!
        crux_metrics = data.get('loadingExperience', {}).get('metrics', {})
        
        # Try to get field INP first from Chrome User Experience Report (CruX)
        field_inp = crux_metrics.get('INTERACTION_TO_NEXT_PAINT', {})
        if field_inp:
            # percentile value is the 75th percentile of actual users
            result["core_web_vitals"]["inp_ms"] = field_inp.get('percentile')
            
        # If field INP is not available, we use Total Blocking Time (TBT) as the lab proxy for INP.
        tbt_audit = audits.get('total-blocking-time', {})
        tbt_val = tbt_audit.get('numericValue')
        if tbt_val is not None:
            result["core_web_vitals"]["tbt_ms"] = int(tbt_val)
            # If we didn't find a CruX INP, we can estimate/simulate it based on TBT
            if result["core_web_vitals"]["inp_ms"] is None:
                # TBT is a decent representation of blocking main thread tasks
                result["core_web_vitals"]["inp_ms"] = int(tbt_val)
                
        # Time to First Byte (TTFB) / Server Response Time
        ttfb_audit = audits.get('server-response-time', {})
        ttfb_val = ttfb_audit.get('numericValue')
        if ttfb_val is not None:
            result["core_web_vitals"]["ttfb_s"] = round(ttfb_val / 1000, 2)
            
        # First Contentful Paint (FCP)
        fcp_audit = audits.get('first-contentful-paint', {})
        fcp_val = fcp_audit.get('numericValue')
        if fcp_val is not None:
            result["core_web_vitals"]["fcp_s"] = round(fcp_val / 1000, 2)
            
        # Try to load CruX field LCP, CLS, TTFB if available (overrides lab data for real-world representation)
        field_lcp = crux_metrics.get('LARGEST_CONTENTFUL_PAINT_MS', {})
        if field_lcp:
            val = field_lcp.get('percentile')
            if val is not None:
                result["core_web_vitals"]["lcp_s"] = round(val / 1000, 2)
                
        field_cls = crux_metrics.get('CUMULATIVE_LAYOUT_SHIFT_SCORE', {})
        if field_cls:
            val = field_cls.get('percentile')
            if val is not None:
                result["core_web_vitals"]["cls"] = round(val / 100, 3) # stored as score * 100 in CruX
                
        field_ttfb = crux_metrics.get('EXPERIMENTAL_TIME_TO_FIRST_BYTE', {})
        if field_ttfb:
            val = field_ttfb.get('percentile')
            if val is not None:
                result["core_web_vitals"]["ttfb_s"] = round(val / 1000, 2)
                
    except requests.exceptions.Timeout:
        result["error"] = "Zaman Aşımı: PageSpeed API 30 saniye içinde yanıt vermedi."
    except Exception as e:
        result["error"] = f"Bağlantı Hatası: PageSpeed API bağlantısı kurulamadı. ({str(e)})"
        
    return result
