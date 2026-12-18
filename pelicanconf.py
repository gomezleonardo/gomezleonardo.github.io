AUTHOR = "Leonardo Gómez"
SITENAME = "Leonardo Gómez"
SITEURL = ""

PATH = "content"

TIMEZONE = "America/Guayaquil"

DEFAULT_LANG = "es"

ARTICLE_PATHS = ["articles"]
PAGE_PATHS = ["pages"]
ARTICLE_URL = "articulos/{slug}.html"
ARTICLE_SAVE_AS = "articulos/{slug}.html"
PAGE_URL = "{slug}.html"
PAGE_SAVE_AS = "{slug}.html"

DEFAULT_PAGINATION = 10

FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

LINKS = (
    ("Inicio", "/"),
)

SOCIAL = (
    ("GitHub", "https://github.com/gomezleonardo"),
)

DISPLAY_PAGES_ON_MENU = True
THEME = "notmyidea"
