import os

from .get_token import get_token
from .settings import *

from urllib.parse import urlencode

print('dev settings')
print(os.environ['DBTYPE'])

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

SECRET_KEY = os.getenv('LOCAL_SECRET_KEY')

# Don't use Whitenoise to avoid having to run collectstatic first.
STATICFILES_STORAGE = 'django.contrib.staticfiles.storage.StaticFilesStorage'

ALLOWED_HOSTS = ['*']

# Configure connection setting for local PostgreSQL instance.
# Set these environment variables in the .env file for this project.  

if os.environ['DBTYPE'] == 'POSTGRESQL':
    if 'USE_REMOTE_POSTGRESQL' in os.environ:
        # Configure database connection for remote PostgreSQL instance.
        DATABASE_USER = os.environ['DBUSER']
        DATABASE_PASSWORD = 'set with get_token()'
        DATABASE_HOST = os.environ['DBHOST'] + ".postgres.database.azure.com"
        DATABASE_NAME = os.environ['DBNAME']
    else:
        # Configure database connection for local PosgreSQL instance.
        DATABASE_USER = os.environ['DBUSER']
        DATABASE_PASSWORD = os.environ['DBPASS']
        DATABASE_HOST = os.environ['DBHOST']
        DATABASE_NAME = os.environ['DBNAME']
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.postgresql',
            'NAME': DATABASE_NAME,
            'HOST': DATABASE_HOST,
            'USER': DATABASE_USER,
            'PASSWORD': DATABASE_PASSWORD,
        }
    }
elif os.environ['DBTYPE'] == 'MONGO':
    if 'USE_REMOTE_POSTGRESQL' in os.environ:
        print('Using remote postgres')
        DATABASE_USER = os.environ['MONGO_REMOTE_USERNAME']
        DATABASE_PASSWORD = os.environ['MONGO_REMOTE_PASSWORD']
        DATABASE_HOST = os.environ['MONGO_REMOTE_HOST']
        DATABASE_PORT = ''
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
        
    else:
        DATABASE_USER = os.environ['MONGO_LOCAL_USERNAME']
        DATABASE_PASSWORD = os.environ['MONGO_LOCAL_PASSWORD']
        DATABASE_HOST = os.environ['MONGO_LOCAL_HOST']
        DATABASE_PORT = ':' + str(os.environ['MONGO_LOCAL_PORT'])
        mongo_protocol = 'mongodb://'
        mongo_params = {
            'directConnection': True,
            'tls': True,
            'tlsCAFile': os.getenv('MONGO_TLS_CA_FILE'),
            'tlsCertificateKeyFile': os.getenv('MONGO_TLS_SERVER_CERT'),
            'tlsAllowInvalidCertificates': True
        }

        mongo_url = '{}{}:{}@{}{}/?'.format(
            mongo_protocol,
            DATABASE_USER, 
            DATABASE_PASSWORD, 
            DATABASE_HOST, 
            DATABASE_PORT
        )

    mongo_url = mongo_url + urlencode(mongo_params)
    print(mongo_url)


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
