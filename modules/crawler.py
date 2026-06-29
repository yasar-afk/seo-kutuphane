import time
import threading
import urllib.parse
import sqlite3
import requests
from bs4 import BeautifulSoup
from modules.robots_parser import fetch_and_parse_robots, is_url_allowed

# Active crawl threads list (for debugging or cancel operations)
ACTIVE_CRAWLS = {}

def get_db_connection(db_path):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn

def crawl_site_thread(session_id, base_url, db_path, max_pages=50, delay=0.5):
    """
    Crawls a website in a background thread. Saves progress and results directly to SQLite.
    """
    base_url = base_url.strip()
    if not base_url.startswith(('http://', 'https://')):
        base_url = 'https://' + base_url
        
    parsed_base = urllib.parse.urlparse(base_url)
    base_domain = parsed_base.hostname
    
    # 1. Fetch Robots.txt
    robots_data = fetch_and_parse_robots(base_url)
    robots_txt_content = robots_data["content"] if robots_data["exists"] else ""
    
    # Initialize variables
    queue = [(base_url, 0)] # (url, depth)
    visited = set()
    total_pages = 0
    broken_links = 0
    redirects = 0
    blocked_by_robots = 0
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html) SEO-Pilot/1.0'
    }
    
    # Add initial session record in DB is assumed to be already created by the API endpoint,
    # but we will make sure we update it as we progress.
    
    while queue and total_pages < max_pages:
        # Check if job was cancelled
        if session_id in ACTIVE_CRAWLS and ACTIVE_CRAWLS[session_id].get('status') == 'CANCELLED':
            break
            
        current_url, depth = queue.pop(0)
        
        # Normalize URL
        url_parsed = urllib.parse.urlparse(current_url)
        # remove fragments like #section
        normalized_url = urllib.parse.urlunparse((url_parsed.scheme, url_parsed.netloc, url_parsed.path, url_parsed.params, url_parsed.query, ''))
        
        if normalized_url in visited:
            continue
            
        visited.add(normalized_url)
        
        # 2. Check Robots.txt Permission
        allowed = True
        if robots_txt_content:
            allowed = is_url_allowed(robots_txt_content, '*', normalized_url)
            
        if not allowed:
            blocked_by_robots += 1
            # Log blocked page in DB
            save_crawled_page(db_path, session_id, normalized_url, status_code=None, redirect_to=None, title="[BLOCKED BY ROBOTS.TXT]", h1="", is_noindex=False, is_blocked_robots=True, depth=depth)
            continue
            
        # Polite delay
        if total_pages > 0:
            time.sleep(delay)
            
        total_pages += 1
        
        # 3. Fetch Page
        try:
            response = requests.get(normalized_url, timeout=8, headers=headers, allow_redirects=False)
            status_code = response.status_code
            
            # Handle Redirects (3xx)
            redirect_to = None
            if status_code in [301, 302, 303, 307, 308]:
                redirects += 1
                redirect_to = response.headers.get('Location', '')
                # Make relative redirects absolute
                if redirect_to and not redirect_to.startswith(('http://', 'https://')):
                    redirect_to = urllib.parse.urljoin(normalized_url, redirect_to)
                
                # If redirect is internal, add to queue
                redirect_parsed = urllib.parse.urlparse(redirect_to)
                if redirect_parsed.hostname == base_domain and redirect_to not in visited:
                    queue.append((redirect_to, depth + 1))
                    
                save_crawled_page(db_path, session_id, normalized_url, status_code=status_code, redirect_to=redirect_to, title="[REDIRECT]", h1="", is_noindex=False, is_blocked_robots=False, depth=depth)
                continue
                
            # Handle Broken Links (4xx, 5xx)
            if status_code >= 400:
                broken_links += 1
                save_crawled_page(db_path, session_id, normalized_url, status_code=status_code, redirect_to=None, title="[BROKEN LINK]", h1="", is_noindex=False, is_blocked_robots=False, depth=depth)
                continue
                
            # Handle 200 OK HTML pages
            content_type = response.headers.get('Content-Type', '')
            if 'text/html' not in content_type:
                save_crawled_page(db_path, session_id, normalized_url, status_code=status_code, redirect_to=None, title=f"[{content_type.split(';')[0]}]", h1="", is_noindex=False, is_blocked_robots=False, depth=depth)
                continue
                
            # Parse HTML
            response.encoding = response.apparent_encoding or 'utf-8'
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Extract Meta elements
            title_tag = soup.find('title')
            title = title_tag.get_text().strip() if title_tag else "[No Title]"
            
            h1_tag = soup.find('h1')
            h1 = h1_tag.get_text().strip() if h1_tag else ""
            
            robots_meta = soup.find('meta', attrs={'name': 'robots'})
            is_noindex = False
            if robots_meta:
                is_noindex = 'noindex' in robots_meta.get('content', '').lower()
                
            # Save to Database
            save_crawled_page(db_path, session_id, normalized_url, status_code=status_code, redirect_to=None, title=title, h1=h1, is_noindex=is_noindex, is_blocked_robots=False, depth=depth)
            
            # Extract Outlinks
            if depth < 3: # limit crawl depth to prevent infinite crawling
                links = soup.find_all('a', href=True)
                for link in links:
                    href = link.get('href', '').strip()
                    if not href or href.startswith(('#', 'javascript:', 'mailto:', 'tel:')):
                        continue
                        
                    # Make relative links absolute
                    absolute_link = urllib.parse.urljoin(normalized_url, href)
                    link_parsed = urllib.parse.urlparse(absolute_link)
                    
                    # Crawl internal links only
                    if link_parsed.hostname == base_domain:
                        clean_link = urllib.parse.urlunparse((link_parsed.scheme, link_parsed.netloc, link_parsed.path, link_parsed.params, link_parsed.query, ''))
                        if clean_link not in visited and clean_link not in [q[0] for q in queue]:
                            queue.append((clean_link, depth + 1))
                            
        except Exception as e:
            broken_links += 1
            save_crawled_page(db_path, session_id, normalized_url, status_code=0, redirect_to=None, title=f"[CRAWL ERROR: {str(e)[:50]}]", h1="", is_noindex=False, is_blocked_robots=False, depth=depth)
            
        # Update session statistics in real-time
        update_session_stats(db_path, session_id, total_pages, broken_links, redirects, blocked_by_robots)
        
    # Mark session as completed
    mark_session_completed(db_path, session_id, total_pages, broken_links, redirects, blocked_by_robots)
    
    # Remove from active list
    if session_id in ACTIVE_CRAWLS:
        del ACTIVE_CRAWLS[session_id]

def save_crawled_page(db_path, session_id, url, status_code, redirect_to, title, h1, is_noindex, is_blocked_robots, depth):
    conn = get_db_connection(db_path)
    try:
        conn.execute('''
            INSERT INTO crawl_pages (session_id, url, status_code, redirect_to, title, h1, is_noindex, is_blocked_robots, depth)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (session_id, url, status_code, redirect_to, title, h1, 1 if is_noindex else 0, 1 if is_blocked_robots else 0, depth))
        conn.commit()
    except Exception:
        pass
    finally:
        conn.close()

def update_session_stats(db_path, session_id, total_pages, broken_links, redirects, blocked_by_robots):
    conn = get_db_connection(db_path)
    try:
        conn.execute('''
            UPDATE crawl_sessions
            SET total_pages = ?, broken_links = ?, redirects = ?, blocked_by_robots = ?
            WHERE id = ?
        ''', (total_pages, broken_links, redirects, blocked_by_robots, session_id))
        conn.commit()
    except Exception:
        pass
    finally:
        conn.close()

def mark_session_completed(db_path, session_id, total_pages, broken_links, redirects, blocked_by_robots):
    conn = get_db_connection(db_path)
    try:
        conn.execute('''
            UPDATE crawl_sessions
            SET total_pages = ?, broken_links = ?, redirects = ?, blocked_by_robots = ?, completed_at = CURRENT_TIMESTAMP
            WHERE id = ?
        ''', (total_pages, broken_links, redirects, blocked_by_robots, session_id))
        conn.commit()
    except Exception:
        pass
    finally:
        conn.close()

def start_crawl(base_url, db_path, max_pages=50, delay=0.5):
    """
    Spawns a new background thread to crawl the site.
    Returns the session_id (which matches the row ID in database).
    """
    conn = get_db_connection(db_path)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO crawl_sessions (base_url, total_pages, broken_links, redirects, blocked_by_robots, started_at)
        VALUES (?, 0, 0, 0, 0, CURRENT_TIMESTAMP)
    ''', (base_url,))
    session_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    # Start thread
    crawl_thread = threading.Thread(
        target=crawl_site_thread,
        args=(session_id, base_url, db_path, max_pages, delay),
        daemon=True
    )
    
    ACTIVE_CRAWLS[session_id] = {
        "thread": crawl_thread,
        "status": "RUNNING",
        "started_at": time.time()
    }
    
    crawl_thread.start()
    return session_id
