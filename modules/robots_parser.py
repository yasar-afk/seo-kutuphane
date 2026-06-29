import requests
from urllib.robotparser import RobotFileParser
import urllib.parse
from bs4 import BeautifulSoup

def fetch_and_parse_robots(base_url):
    """
    Fetches robots.txt using requests with a custom User-Agent to avoid 403 Forbidden blocks,
    and parses it using RobotFileParser.
    """
    parsed_base = urllib.parse.urlparse(base_url)
    robots_url = f"{parsed_base.scheme}://{parsed_base.netloc}/robots.txt"
    
    result = {
        "url": robots_url,
        "exists": False,
        "content": "",
        "sitemaps": [],
        "crawl_delay": None,
        "agent_rules": {},
        "raw_lines": []
    }
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html) SEO-Pilot/1.0'
    }
    
    try:
        response = requests.get(robots_url, timeout=8, headers=headers)
        if response.status_code == 200:
            result["exists"] = True
            result["content"] = response.text
            
            # Parse line by line to extract sitemaps and agents
            lines = response.text.split('\n')
            result["raw_lines"] = [line.strip() for line in lines if line.strip()]
            
            current_agent = None
            for line in lines:
                line_clean = line.strip()
                if not line_clean or line_clean.startswith('#'):
                    continue
                    
                if ':' in line_clean:
                    key, value = line_clean.split(':', 1)
                    key = key.strip().lower()
                    value = value.strip()
                    
                    if key == 'sitemap':
                        result["sitemaps"].append(value)
                    elif key == 'user-agent':
                        current_agent = value.lower()
                        if current_agent not in result["agent_rules"]:
                            result["agent_rules"][current_agent] = {"disallows": [], "allows": []}
                    elif key == 'disallow' and current_agent:
                        result["agent_rules"][current_agent]["disallows"].append(value)
                    elif key == 'allow' and current_agent:
                        result["agent_rules"][current_agent]["allows"].append(value)
                    elif key == 'crawl-delay' and current_agent == '*':
                        try:
                            result["crawl_delay"] = float(value)
                        except ValueError:
                            pass
                            
    except Exception as e:
        result["error"] = str(e)
        
    return result

def is_url_allowed(robots_content, user_agent, target_url):
    """
    Checks if a target URL is allowed to be crawled by a specific user agent
    according to the robots.txt rules.
    """
    if not robots_content:
        return True # Default to allowed if no robots.txt content
        
    rp = RobotFileParser()
    # Feed lines
    lines = robots_content.split('\n')
    rp.parse(lines)
    
    return rp.can_fetch(user_agent, target_url)

def parse_sitemap(sitemap_url):
    """
    Downloads and parses sitemap.xml.
    Supports standard xml sitemaps and sitemap index files.
    """
    headers = {
        'User-Agent': 'Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html) SEO-Pilot/1.0'
    }
    
    result = {
        "url": sitemap_url,
        "success": False,
        "url_count": 0,
        "urls": [],
        "sitemaps": [], # if index sitemap
        "is_index": False,
        "error": None
    }
    
    try:
        response = requests.get(sitemap_url, timeout=10, headers=headers)
        if response.status_code != 200:
            result["error"] = f"Sitemap indirilemedi: HTTP {response.status_code}"
            return result
            
        soup = BeautifulSoup(response.content, 'xml')
        
        # Check if sitemapindex
        sitemapindex = soup.find('sitemapindex')
        if sitemapindex:
            result["is_index"] = True
            result["success"] = True
            sitemaps_tags = soup.find_all('sitemap')
            for s in sitemaps_tags:
                loc = s.find('loc')
                if loc:
                    result["sitemaps"].append(loc.text.strip())
            result["url_count"] = len(result["sitemaps"])
            return result
            
        # Parse standard sitemap
        url_tags = soup.find_all('url')
        if url_tags:
            result["success"] = True
            for u in url_tags:
                loc = u.find('loc')
                if loc:
                    url_entry = {
                        "loc": loc.text.strip(),
                        "lastmod": u.find('lastmod').text.strip() if u.find('lastmod') else None,
                        "changefreq": u.find('changefreq').text.strip() if u.find('changefreq') else None,
                        "priority": u.find('priority').text.strip() if u.find('priority') else None
                    }
                    result["urls"].append(url_entry)
            result["url_count"] = len(result["urls"])
        else:
            # Check if there are raw loc tags
            locs = soup.find_all('loc')
            if locs:
                result["success"] = True
                result["urls"] = [{"loc": l.text.strip()} for l in locs]
                result["url_count"] = len(result["urls"])
            else:
                result["error"] = "Sitemap içinde <url> veya <loc> etiketi bulunamadı."
                
    except Exception as e:
        result["error"] = f"Sitemap çözümleme hatası: {str(e)}"
        
    return result
