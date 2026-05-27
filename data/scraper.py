"""爬虫模块 — 收集职场 PUA 案例和法律信息"""
import re
import json
import time
import logging
from typing import Optional
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

from config import SCRAPER_USER_AGENT, SCRAPER_TIMEOUT, LAW_URLS
from data.database import Database

logger = logging.getLogger(__name__)

HEADERS = {"User-Agent": SCRAPER_USER_AGENT}


class Scraper:
    """Base scraper with common utilities"""

    def __init__(self, db: Optional[Database] = None):
        self.db = db
        self.session = requests.Session()
        self.session.headers.update(HEADERS)

    def fetch(self, url: str) -> Optional[str]:
        """Fetch page content with error handling"""
        try:
            resp = self.session.get(url, timeout=SCRAPER_TIMEOUT)
            resp.raise_for_status()
            resp.encoding = resp.apparent_encoding
            return resp.text
        except requests.RequestException as e:
            logger.error(f"Fetch failed: {url} — {e}")
            return None

    def close(self):
        self.session.close()


class ZhihuScraper(Scraper):
    """Scrape Zhihu for workplace PUA related content"""

    SEARCH_URL = "https://www.zhihu.com/search"

    def search_cases(self, keyword: str = "职场PUA", pages: int = 2) -> list:
        """Search Zhihu for workplace PUA cases"""
        results = []
        for page in range(pages):
            params = {"q": keyword, "type": "content", "page": page + 1}
            html = self.fetch(self.SEARCH_URL + "?" + "&".join(f"{k}={v}" for k, v in params.items()))
            if not html:
                continue

            soup = BeautifulSoup(html, "lxml")
            # Find content cards
            for item in soup.select(".ContentItem"):
                title_el = item.select_one(".ContentItem-title")
                content_el = item.select_one(".RichContent-inner")
                if title_el and content_el:
                    results.append({
                        "title": title_el.get_text(strip=True),
                        "content": content_el.get_text(strip=True)[:500],
                        "source": "知乎",
                        "url": self.SEARCH_URL,
                    })
            time.sleep(1)

        return results


class LegalScraper(Scraper):
    """Scrape legal websites for labor law references"""

    def scrape_law_cases(self) -> list:
        """Scrape labor law related cases from legal sites"""
        results = []
        for url in LAW_URLS:
            html = self.fetch(url)
            if not html:
                continue

            soup = BeautifulSoup(html, "lxml")
            # Generic extraction of text content
            text = soup.get_text(separator="\n", strip=True)
            paragraphs = [p for p in text.split("\n") if len(p) > 50]

            entry = {
                "source": url,
                "content": "\n".join(paragraphs[:20]),
                "scraped_at": time.strftime("%Y-%m-%d %H:%M:%S"),
            }
            results.append(entry)
            time.sleep(1)

        return results


class CaseExtractor:
    """Extract structured case data from raw text"""

    @staticmethod
    def extract_case(text: str) -> Optional[dict]:
        """Try to extract a structured case from text"""
        patterns = {
            "title": r"标题[：:]\s*(.+?)[\n。]",
            "pua_types": r"(贬低打压|威胁恐吓|情感勒索|比较打击|过度要求|信息封锁|忽冷忽热|责任推卸)",
            "resolution": r"(解决方案?|结果|后续|建议)[：:]\s*(.+?)(?:\n\n|\Z)",
        }

        result = {"title": "", "pua_types": "", "resolution": ""}
        for key, pattern in patterns.items():
            match = re.search(pattern, text, re.DOTALL)
            if match:
                result[key] = match.group(1).strip() if key != "resolution" else match.group(2).strip()

        if result["pua_types"]:
            return result
        return None

    @staticmethod
    def save_to_database(db: Database, cases: list):
        """Save extracted cases to database"""
        for case in cases:
            if case.get("title") and case.get("pua_types"):
                db.conn.execute(
                    "INSERT INTO cases (title, description, pua_types, source) VALUES (?,?,?,?)",
                    (case["title"], case.get("content", ""), case["pua_types"], case.get("source", "网络")),
                )
        db.conn.commit()
        logger.info(f"Saved {len(cases)} cases to database")


def run_scraper(db_path: str = None):
    """Run all scrapers and save results to database"""
    from config import DB_PATH as DEFAULT_DB
    db = Database(db_path or DEFAULT_DB)
    db.connect()

    zhihu = ZhihuScraper(db)
    legal = LegalScraper(db)

    print("🔍 Searching Zhihu for workplace PUA cases...")
    zhihu_cases = zhihu.search_cases()
    print(f"   Found {len(zhihu_cases)} potential cases")

    print("⚖️  Scraping legal references...")
    law_cases = legal.scrape_law_cases()
    print(f"   Scraped {len(law_cases)} legal entries")

    # Extract structured cases
    extractor = CaseExtractor()
    structured = [extractor.extract_case(str(c)) for c in zhihu_cases]
    structured = [c for c in structured if c]
    extractor.save_to_database(db, structured)

    zhihu.close()
    legal.close()
    db.close()

    print(f"✅ Scraping complete. Added {len(structured)} new cases.")
    return structured


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    run_scraper()
