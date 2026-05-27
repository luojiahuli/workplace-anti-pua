# 职场反 PUA 智能助手 - 配置
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "data", "anti_pua.db")

# 爬虫配置
SCRAPER_USER_AGENT = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) Anti-PUA/1.0"
SCRAPER_TIMEOUT = 15

# 法律条文来源
LAW_URLS = [
    "https://flk.npc.gov.cn/",
]
