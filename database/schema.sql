-- SEO-Pilot Database Schema (Safe - preserves existing data)

-- 1. Keywords Table
CREATE TABLE IF NOT EXISTS keywords (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    keyword TEXT NOT NULL,
    target_url TEXT NOT NULL,
    search_volume INTEGER DEFAULT 0,
    difficulty_score REAL DEFAULT 0,
    notes TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_keywords_keyword ON keywords(keyword);

-- 2. Keyword Rankings Table (Historical Tracking)
CREATE TABLE IF NOT EXISTS keyword_rankings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    keyword_id INTEGER REFERENCES keywords(id) ON DELETE CASCADE,
    position INTEGER,
    serp_url TEXT,
    checked_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_rankings_keyword_date ON keyword_rankings(keyword_id, checked_at);

-- 3. Audits Table (Historical Page Audits)
CREATE TABLE IF NOT EXISTS audits (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    url TEXT NOT NULL,
    score REAL,
    lcp REAL,
    inp REAL,
    cls REAL,
    ttfb REAL,
    performance_score INTEGER,
    issues_count INTEGER,
    report_json TEXT,
    audited_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_audits_url ON audits(url);
CREATE INDEX IF NOT EXISTS idx_audits_date ON audits(audited_at);

-- 4. Crawl Sessions Table
CREATE TABLE IF NOT EXISTS crawl_sessions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    base_url TEXT NOT NULL,
    total_pages INTEGER DEFAULT 0,
    broken_links INTEGER DEFAULT 0,
    redirects INTEGER DEFAULT 0,
    blocked_by_robots INTEGER DEFAULT 0,
    started_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    completed_at DATETIME
);

-- 5. Crawl Pages Table (Details of each crawled page in a session)
CREATE TABLE IF NOT EXISTS crawl_pages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id INTEGER REFERENCES crawl_sessions(id) ON DELETE CASCADE,
    url TEXT NOT NULL,
    status_code INTEGER,
    redirect_to TEXT,
    title TEXT,
    h1 TEXT,
    is_noindex BOOLEAN DEFAULT 0,
    is_blocked_robots BOOLEAN DEFAULT 0,
    depth INTEGER DEFAULT 0
);
CREATE INDEX IF NOT EXISTS idx_crawl_pages_session ON crawl_pages(session_id);
