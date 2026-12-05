AUTHOR = 'Kact Labs'
SITENAME = 'Kact Labs'
SITETITLE = 'Kactii'
SITEURL = ""
PATH = "content"
TIMEZONE = 'America/Moncton'
DEFAULT_LANG = 'en'
# Switch themes by changing this one line: 'theme' or 'theme-james'
THEME = 'theme-james'

# theme-james settings (ignored by the default theme)
SITE_TAGLINE = 'GenAI - SpaceAI - RoboAI'
SITE_DESCRIPTION = 'We deep dive in on GenAI, SpaceAI and RoboAI'
BRAND_MARK = 'K'
if THEME == 'theme-james':
    DIRECT_TEMPLATES = ['index', 'categories', 'tags', 'archives', 'search']
    THEME_STATIC_DIR = 'theme'

import re


def wrap_tables(html):
    """Wrap each <table> in a scroll container so tables keep full width."""
    html = re.sub(r'<table\b', '<div class="table-scroll"><table', html)
    return html.replace('</table>', '</table></div>')


JINJA_FILTERS = {'wrap_tables': wrap_tables}

# Disable URL hash fragments in article links
DISABLE_URL_HASH = True

# Copyright
COPYRIGHT_YEAR = 2026
COPYRIGHT_NAME = 'Kact Labs'

# Dark mode support
THEME_COLOR_AUTO_DETECT_BROWSER_PREFERENCE = True
THEME_COLOR_ENABLE_USER_OVERRIDE = True

# Syntax highlighting
PYGMENTS_STYLE = 'github'  # Light mode
PYGMENTS_STYLE_DARK = 'native'  # Dark mode

# Static files
STATIC_PATHS = ['images', 'image']
SITELOGO = '/images/csp.jpeg'

# Feed generation is usually not desired when developing
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

# Pages
DISPLAY_PAGES_ON_MENU = True

# Menu links (rendered in the left sidebar, not the top nav)
MAIN_MENU = False
MENUITEMS = (
    ('Archives', '/archives.html'),
    ('Categories', '/categories.html'),
)

# Social widget
SOCIAL = (
    ("github", "https://github.com/kactlabs"),
    ("linkedin", "http://linkedin.com/company/kactii"),
    ("substack", "https://articlevil.substack.com/"),
    ("python", "https://kactlabs.github.io/"),
)

DEFAULT_PAGINATION = 10

# Uncomment following line if you want document-relative URLs when developing
# RELATIVE_URLS = True
