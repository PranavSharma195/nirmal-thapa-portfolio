"""
Settings for Nirmal Thapa's portfolio site.

The page content lives in a database and is edited from the admin pages.
Environment variables (see .env.example):
  DATABASE_URL        connection link of the Postgres database (Neon). Without it the
                      site shows its built-in content and the admin is switched off.
  DJANGO_SECRET_KEY   a long random string. Required on Vercel once a database is used.
  ADMIN_PATH          secret address of the admin pages (default: edit-portfolio/)
  ADMIN_USERNAME / ADMIN_PASSWORD   create the first admin login during deploy.
  DJANGO_DEBUG, DJANGO_ALLOWED_HOSTS   optional.
"""

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DEBUG = os.environ.get("DJANGO_DEBUG", "False") == "True"

ON_VERCEL = bool(os.environ.get("VERCEL"))
DATABASE_URL = os.environ.get("DATABASE_URL", "").strip()

SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "")
if not SECRET_KEY:
    if ON_VERCEL and DATABASE_URL:
        from django.core.exceptions import ImproperlyConfigured
        raise ImproperlyConfigured("Set DJANGO_SECRET_KEY in the Vercel environment variables.")
    SECRET_KEY = "local-development-only-key-do-not-use-online"

ALLOWED_HOSTS = ["localhost", "127.0.0.1", ".vercel.app", ".now.sh"] + [
    h.strip() for h in os.environ.get("DJANGO_ALLOWED_HOSTS", "").split(",") if h.strip()
]

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "main",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
]

ROOT_URLCONF = "portfolio.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {"context_processors": [
            "django.template.context_processors.request",
            "django.contrib.auth.context_processors.auth",
            "django.contrib.messages.context_processors.messages",
        ]},
    }
]

WSGI_APPLICATION = "portfolio.wsgi.application"

if DATABASE_URL:
    import dj_database_url
    DATABASES = {"default": dj_database_url.parse(DATABASE_URL, conn_max_age=0, conn_health_checks=False)}
elif not ON_VERCEL:
    DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": BASE_DIR / "db.sqlite3"}}
else:
    DATABASES = {}  # no database connected yet: the site shows its built-in content

# Secret address of the admin pages.
ADMIN_PATH = os.environ.get("ADMIN_PATH", "edit-portfolio/").strip("/") + "/"

# Logins are kept in a signed cookie, so no session table is needed.
SESSION_ENGINE = "django.contrib.sessions.backends.signed_cookies"
SESSION_COOKIE_AGE = 60 * 15            # logged out after 15 minutes without activity
SESSION_SAVE_EVERY_REQUEST = True       # every click in the editor restarts the 15 minutes
SESSION_EXPIRE_AT_BROWSER_CLOSE = True  # closing the browser logs you out
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SECURE = ON_VERCEL
CSRF_COOKIE_SECURE = ON_VERCEL
CSRF_TRUSTED_ORIGINS = ["https://*.vercel.app"] + [
    "https://" + h.strip().lstrip(".") for h in os.environ.get("DJANGO_ALLOWED_HOSTS", "").split(",") if h.strip()
]

LANGUAGE_CODE = "en"
TIME_ZONE = "Asia/Kathmandu"
USE_I18N = False
USE_TZ = True

STATIC_URL = "/static/"
STATICFILES_DIRS = [BASE_DIR / "main" / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"
STORAGES = {
    "staticfiles": {"BACKEND": "whitenoise.storage.CompressedStaticFilesStorage"},
}
# Lets the site run locally (even with DEBUG off) before collectstatic has run.
WHITENOISE_USE_FINDERS = True

SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
