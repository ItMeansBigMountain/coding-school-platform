import os
from pathlib import Path

from django.core.exceptions import ImproperlyConfigured

BASE_DIR = Path(__file__).resolve().parent.parent
DEBUG = os.environ.get('SCHOOL_LOCAL_DEMO') == '1'
SECRET_KEY = os.environ.get('SCHOOL_SECRET_KEY') or ('local-demo-not-for-deployment' if DEBUG else '')
if not SECRET_KEY:
    raise ImproperlyConfigured('Set SCHOOL_SECRET_KEY (or use explicit loopback demo mode).')
ALLOWED_HOSTS = ['localhost', '127.0.0.1'] if DEBUG else os.environ.get('SCHOOL_ALLOWED_HOSTS', '').split()
ROOT_URLCONF = 'school_crm.urls'
INSTALLED_APPS = [
    'django.contrib.admin', 'django.contrib.auth', 'django.contrib.contenttypes',
    'django.contrib.sessions', 'django.contrib.messages', 'django.contrib.staticfiles', 'school_crm',
]
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware', 'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware', 'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware', 'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]
TEMPLATES = [{
    'BACKEND': 'django.template.backends.django.DjangoTemplates', 'APP_DIRS': True,
    'OPTIONS': {'context_processors': ['django.template.context_processors.request',
        'django.contrib.auth.context_processors.auth', 'django.contrib.messages.context_processors.messages']},
}]
DATABASES = {'default': {
    'ENGINE': 'django.db.backends.sqlite3',
    'NAME': os.environ.get('SCHOOL_DB_PATH', BASE_DIR / 'school-crm.sqlite3'),
    'OPTIONS': {'timeout': 5, 'transaction_mode': 'IMMEDIATE'},
}}
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
AUTH_PASSWORD_VALIDATORS = [{'NAME': f'django.contrib.auth.password_validation.{name}'} for name in (
    'UserAttributeSimilarityValidator', 'MinimumLengthValidator', 'CommonPasswordValidator', 'NumericPasswordValidator',
)]
USE_TZ = True
TIME_ZONE = 'UTC'
STATIC_URL = '/static/'
SESSION_COOKIE_SECURE = not DEBUG
CSRF_COOKIE_SECURE = not DEBUG
SECURE_SSL_REDIRECT = not DEBUG
# Same-origin referrers allow normal browser POST/CSRF checks over loopback HTTP.
SECURE_REFERRER_POLICY = 'same-origin'
