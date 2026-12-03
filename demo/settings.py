"""Settings for the demo project, a demonstration target that is never deployed."""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = "django-insecure-demo-project-only"

DEBUG = True

# The development server is reached over the network by hostname, not only at
# localhost. DEBUG auto-allows localhost and nothing else, so a bare list here
# answers any other hostname with 400 Bad Request.
ALLOWED_HOSTS = ["*"]

# The development server speaks plain HTTP. A cookie marked Secure is discarded
# by the browser, which leaves GET pages rendering perfectly while every form
# post comes back 403.
SESSION_COOKIE_SECURE = False
CSRF_COOKIE_SECURE = False

# Own apps first so demo/templates/base.html wins over the libraries' copies.
# A template here named after one django-mvp ships replaces it everywhere.
INSTALLED_APPS = [
    "demo",
    "mvp_forms",
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.sites",
    "django.contrib.staticfiles",
    "mvp",
    # The components django-mvp draws its shell with. It is installed with
    # django-mvp and listed below it: both ship an `icon` component, and the
    # one in `mvp` must be found first.
    "daisy_cotton",
    # The layout django-mvp stacks its card, dialog and sheet with. It is
    # installed with django-mvp and listed below daisy_cotton.
    "mvp_layout",
    # django-mvp's list pages take their search, sort and filters from it.
    "django_filters",
    # Serves the pages under demo/docs inside the shell.
    "mvp_sphinx",
    "easy_icons",
    "crispy_forms",
    "flex_menu",
    # Stores each person's preferences. django-mvp requires it.
    "object_preferences",
    "django_cotton",
    # A supported third-party package, for the pages that show its widgets. The
    # package itself never depends on it.
    "django_tomselect",
    # A second one. Listing it is what serves its flag images.
    "django_countries",
    # A third, whose concept fields are drawn with django-tomselect's widgets.
    "controlled_vocabularies",
    # Reloads the browser on a change to a template, a stylesheet or Python. It
    # arrives with the shared development bundle rather than a pin of its own,
    # and its middleware removes itself from the chain unless DEBUG is on.
    "django_browser_reload",
]

SITE_ID = 1

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    # The shell puts the site's name in every page title, reading it from
    # request.site. This middleware is what puts it there.
    "django.contrib.sites.middleware.CurrentSiteMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    # Applies each person's timezone and language.
    "mvp.middleware.PreferencesMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    # Hands the request to django-tomselect's widgets, which read it to find
    # their autocomplete view.
    "django_tomselect.middleware.TomSelectMiddleware",
    # Last, because it rewrites the response body to insert its script tag and
    # anything that encodes or compresses the body has to run after it.
    "django_browser_reload.middleware.BrowserReloadMiddleware",
]

ROOT_URLCONF = "demo.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "django_tomselect.context_processors.tomselect",
                "mvp.context_processors.mvp_config",
            ],
        },
    },
]

WSGI_APPLICATION = "demo.wsgi.application"

# django-mvp stores each person's preferences on the user model.
AUTH_USER_MODEL = "demo.User"

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "demo.sqlite3",
    }
}

AUTH_PASSWORD_VALIDATORS: list[dict] = []

# The sign-in page django-mvp's URLs register. Django's default, /accounts/login/,
# is an address nothing here serves.
LOGIN_URL = "account_login"
LOGIN_REDIRECT_URL = "/"
LOGOUT_REDIRECT_URL = "/"

# A documentation page shows a page of this site in a frame, and Django's
# default refuses every frame.
X_FRAME_OPTIONS = "SAMEORIGIN"

CRISPY_ALLOWED_TEMPLATE_PACKS = ["daisyui"]
CRISPY_TEMPLATE_PACK = "daisyui"

# Which class draws the sidebar tree declared in demo/menus.py, and which draws
# the dock shown below the sidebar breakpoint.
FLEX_MENUS = {
    "renderers": {
        # Draws the documentation's contents in the sidebar as well as the menus.
        "sidebar": "mvp_sphinx.renderers.SidebarRenderer",
        "dock": "mvp.renderers.MobileFooterNavRenderer",
    },
    "log_url_failures": DEBUG,
}

# Icons are referenced by name. django-mvp's pack covers the names the shell
# uses for itself; anything this project names goes on top of it. An
# unregistered name raises rather than drawing nothing.
EASY_ICONS = {
    "default": {
        "renderer": "easy_icons.renderers.ProviderRenderer",
        "config": {"tag": "i"},
        "packs": ["mvp.utils.BS5_ICONS"],
        "icons": {
            "overview": "bi bi-house",
            "text-inputs": "bi bi-input-cursor-text",
            "choice-inputs": "bi bi-ui-checks",
            "layout-objects": "bi bi-layout-three-columns",
            "tabs": "bi bi-segmented-nav",
            "accordion": "bi bi-chevron-bar-expand",
            "modal": "bi bi-window-stack",
            "alert": "bi bi-exclamation-triangle",
            "attached-text": "bi bi-currency-dollar",
            "inline-choices": "bi bi-ui-radios",
            "field-with-buttons": "bi bi-search",
            "uneditable-field": "bi bi-lock",
            "inline-field": "bi bi-input-cursor",
            "multi-widget-field": "bi bi-calendar-event",
            "choices": "bi bi-palette",
            "drawings": "bi bi-toggles",
            "rating-and-range": "bi bi-star",
            "floating-labels": "bi bi-tag",
            "joined-groups": "bi bi-distribute-horizontal",
            "formset-stacked": "bi bi-card-list",
            "formset-table": "bi bi-table",
            "input-masks": "bi bi-123",
            "partial-dates": "bi bi-calendar3",
            "coordinates": "bi bi-geo-alt",
            "themes": "bi bi-brush",
            "tomselect": "bi bi-menu-button-wide",
            "countries": "bi bi-globe",
        },
    },
}

# Deep-merged over django-mvp's defaults, so only the differences appear here.
MVP_CONFIG = {
    "layout": {
        "sidebar": {
            "title": "MVP Forms",
        },
    },
    "theme": {
        # Several to switch between, so what this package renders can be looked
        # at light and dark without editing a setting.
        "choices": ["light", "dark", "corporate", "dracula"],
    },
}

# Start a control as soon as its markup arrives, and not only when a full page
# has loaded, so that one in content htmx swaps in starts up too.
TOMSELECT = {"DEFAULT_CONFIG": {"use_htmx": True}}

STATIC_URL = "/static/"

USE_TZ = True
USE_I18N = True
LANGUAGE_CODE = "en-us"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
