import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Base directory
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# Database Configuration
DATABASE_DIR = os.path.join(BASE_DIR, 'database')
DATABASE_PATH = os.path.join(DATABASE_DIR, 'seo_database.db')

# Ensure database directory exists
os.makedirs(DATABASE_DIR, exist_ok=True)

# API Keys (filter out placeholder values from .env.example)
_psi_key = os.getenv('PAGESPEED_API_KEY', '')
PAGESPEED_API_KEY = _psi_key if _psi_key and 'your_' not in _psi_key.lower() else ''

_gemini_key = os.getenv('GEMINI_API_KEY', '')
GEMINI_API_KEY = _gemini_key if _gemini_key and 'your_' not in _gemini_key.lower() else ''

# Server Settings
PORT = int(os.getenv('PORT', 5000))
DEBUG = os.getenv('DEBUG', 'True').lower() in ('true', '1', 't')

# Crawler Configuration
DEFAULT_MAX_CRAWL_PAGES = 50
DEFAULT_CRAWL_DELAY = 0.5  # Polite delay in seconds between page visits
DEFAULT_CRAWL_TIMEOUT = 10  # Seconds for page requests
