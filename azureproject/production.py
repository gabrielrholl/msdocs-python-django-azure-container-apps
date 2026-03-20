import os
import secrets

from .get_token import get_token
from .settings import *

from urllib.parse import urlencode

# Configure allowed host names that can be served and trusted origins for Azure Container Apps.
ALLOWED_HOSTS = ['.azurecontainerapps.io'] if 'RUNNING_IN_PRODUCTION' in os.environ else []
CSRF_TRUSTED_ORIGINS = ['https://*.azurecontainerapps.io'] if 'RUNNING_IN_PRODUCTION' in os.environ else []
DEBUG = False
DEBUG_PROPAGATE_EXCEPTIONS = True

# SECURITY WARNING: keep the secret key used in production secret!
# Use this py command to create secret 
# python -c 'import secrets; print(secrets.token_hex())'
SECRET_KEY = os.getenv('AZURE_SECRET_KEY') or secrets.token_hex()

STATICFILES_STORAGE = 'whitenoise.storage.CompressedStaticFilesStorage'

if os.environ['DBTYPE'] == 'POSTGRESQL':
    # Configure database connection for Azure PostgreSQL Flexible server instance.
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.postgresql',
            'NAME': os.environ['DBNAME'],
            'HOST': os.environ['DBHOST'] + ".postgres.database.azure.com",
            'USER': os.environ['DBUSER'],
            'PASSWORD': 'set with get_token()'
        }
    }
elif os.environ['DBTYPE'] == 'MONGO':
    DATABASE_USER = os.environ['MONGO_REMOTE_USERNAME']
    DATABASE_PASSWORD = os.environ['MONGO_REMOTE_PASSWORD']
    DATABASE_HOST = os.environ['MONGO_REMOTE_HOST']
    mongo_protocol = 'mongodb+srv://'
    mongo_params = {
        'appName': os.environ['MONGODB_PROD_APPNAME']
    }

    mongo_url = '{}{}:{}@{}/?'.format(
        mongo_protocol,
        DATABASE_USER, 
        DATABASE_PASSWORD, 
        DATABASE_HOST
    )

    mongo_url = mongo_url + urlencode(mongo_params)

    DATABASES = {
        "default": {
            "ENGINE": "django_mongodb_backend",
            "HOST": mongo_url,
            "NAME": os.getenv('MONGO_DB_NAME'),
        },
    }
    
    # Database routers
    # https://docs.djangoproject.com/en/dev/ref/settings/#database-routers
    DATABASE_ROUTERS = ["django_mongodb_backend.routers.MongoRouter"]

    DEFAULT_AUTO_FIELD = 'django_mongodb_backend.fields.ObjectIdAutoField'


# get_token()
