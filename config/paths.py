from pathlib import Path

# Project Root
BASE_DIR = Path(r"D:\Desktop\AffiliateAIOS")

# Database
DATABASE_DIR = BASE_DIR / "database"
DB_FILE = DATABASE_DIR / "affiliate_ai.db"

# Output
OUTPUT_DIR = BASE_DIR / "output"

IMAGES_DIR = OUTPUT_DIR / "images"
SEO_DIR = OUTPUT_DIR / "seo"
PINTEREST_DIR = OUTPUT_DIR / "pinterest"
EXPORT_DIR = OUTPUT_DIR / "exports"
TEMP_DIR = OUTPUT_DIR / "temp"

# Logs
LOG_DIR = BASE_DIR / "logs"

# Create folders automatically
for folder in [
    DATABASE_DIR,
    OUTPUT_DIR,
    IMAGES_DIR,
    SEO_DIR,
    PINTEREST_DIR,
    EXPORT_DIR,
    TEMP_DIR,
    LOG_DIR,
]:
    folder.mkdir(parents=True, exist_ok=True)