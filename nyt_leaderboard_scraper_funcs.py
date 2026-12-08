"""مولّد تلقائياً — مكتبة nyt_leaderboard_scraper لـ APL.

مكتبة nyt_leaderboard_scraper للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nyt_leaderboard_scraper، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NYT_LEADERBOARD_SCRAPER_FUNCS = {
    "نيت_ليديربورد_سكرابير_سكرابير_إنشاء_ريكويستس_سيسيون": "nyt_leaderboard_scraper.scraper.create_requests_session",
    "نيت_ليديربورد_سكرابير_سكرابير_جلب_كورينت_كروسورد_تاريخ": "nyt_leaderboard_scraper.scraper.get_current_crossword_date",
    "نيت_ليديربورد_سكرابير_سكرابير_سكراب_ليديربورد": "nyt_leaderboard_scraper.scraper.scrape_leaderboard",
    "نيت_ليديربورد_سكرابير_سكور_سكور": "nyt_leaderboard_scraper.score.Score",
    "نيت_ليديربورد_سكرابير_سكور_سكور_كوليكتيون": "nyt_leaderboard_scraper.score.ScoreCollection",
}

NYT_LEADERBOARD_SCRAPER_CONSTS = {
    "نيت_ليديربورد_سكرابير_سكرابير_ليديربورد_URL": "nyt_leaderboard_scraper.scraper.LEADERBOARD_URL",
}

IMPORT_MODULES = ['nyt_leaderboard_scraper', 'nyt_leaderboard_scraper.score', 'nyt_leaderboard_scraper.scraper']
IMPORT_CHECK = r"(?<![\w.])(?:nyt_leaderboard_scraper)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NYT_LEADERBOARD_SCRAPER_HELP = [
    "# nyt_leaderboard_scraper - مكتبة nyt_leaderboard_scraper للغة APL",
]

_NYT_LEADERBOARD_SCRAPER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nyt_leaderboard_scraper_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NYT_LEADERBOARD_SCRAPER_CONSTS:
        return NYT_LEADERBOARD_SCRAPER_CONSTS[word]
    if word in NYT_LEADERBOARD_SCRAPER_FUNCS:
        return NYT_LEADERBOARD_SCRAPER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NYT_LEADERBOARD_SCRAPER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NYT_LEADERBOARD_SCRAPER_TOKEN.sub(_nyt_leaderboard_scraper_replace, text)
