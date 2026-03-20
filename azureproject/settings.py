import os
from pathlib import Path
from urllib.parse import urlencode

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
# Use this py command to create secret 
# python -c 'import secrets; print(secrets.token_hex())'
SECRET_KEY = os.getenv('LOCAL_SECRET_KEY')

# Application definition
INSTALLED_APPS = [
    'azureproject.apps.MongoAdminConfig',
    'azureproject.apps.MongoAuthConfig',
    'azureproject.apps.MongoContentTypesConfig',
    'restaurant_review.apps.RestaurantReviewConfig',
    'django.contrib.sessions',
    'django.contrib.messages',
    'whitenoise.runserver_nostatic',
    'django.contrib.staticfiles',
    'django_mongodb_backend'
]

MIDDLEWARE = [                                                                   
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',                      
    'django.middleware.common.CommonMiddleware',                                 
    'django.middleware.csrf.CsrfViewMiddleware',                                 
    'django.contrib.auth.middleware.AuthenticationMiddleware',                   
    'django.contrib.messages.middleware.MessageMiddleware',                      
    'django.middleware.clickjacking.XFrameOptionsMiddleware',                    
]

print('In settings file')
# mongo_url = 'mongodb://{}:{}@{}:{}/?'.format(
#     os.getenv('MONGO_LOCAL_USERNAME'), 
#     os.getenv('MONGO_LOCAL_PASSWORD'), 
#     os.getenv('MONGO_LOCAL_HOST'), 
#     os.getenv('MONGO_LOCAL_PORT')
# )

# mongo_params = {
#     'directConnection': True,
#     'tls': True,
#     'tlsCAFile': os.getenv('MONGO_TLS_CA_FILE'),
#     'tlsCertificateKeyFile': os.getenv('MONGO_TLS_SERVER_CERT'),
#     'tlsAllowInvalidCertificates': True
# }

# mongo_url = mongo_url + urlencode(mongo_params)

# DATABASES = {
#     "default": {
#         "ENGINE": "django_mongodb_backend",
#         "HOST": mongo_url,
#         "NAME": os.getenv('MONGO_DB_NAME'),
#     },
# }

# # Database routers
# # https://docs.djangoproject.com/en/dev/ref/settings/#database-routers
# DATABASE_ROUTERS = ["django_mongodb_backend.routers.MongoRouter"]

# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/4.0/howto/static-files/

STATIC_URL = 'static/'
STATICFILES_DIRS = (str(BASE_DIR.joinpath('static')),)
STATIC_ROOT = str(BASE_DIR.joinpath('staticfiles'))

WHITENOISE_USE_FINDERS = True
WHITENOISE_AUTOREFRESH = True
WHITENOISE_MANIFEST_STRICT = False

ROOT_URLCONF = 'azureproject.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

MESSAGE_STORAGE = 'django.contrib.messages.storage.session.SessionStorage'

WSGI_APPLICATION = 'azureproject.wsgi.application'

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization
# https://docs.djangoproject.com/en/4.0/topics/i18n/

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

# Default primary key field type
# https://docs.djangoproject.com/en/4.0/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = 'django_mongodb_backend.fields.ObjectIdAutoField'

MIGRATION_MODULES = {
    'admin': 'mongo_migrations.admin',
    'auth': 'mongo_migrations.auth',
    'contenttypes': 'mongo_migrations.contenttypes',
}
