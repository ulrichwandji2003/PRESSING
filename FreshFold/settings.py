from pathlib import Path
import os

import pymysql
pymysql.install_as_MySQLdb()


BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'django-insecure-kge!7m^hl54wi28%dd9hxqb2e5!_bp(*%%1-6$d)m$x)s*84_l'

DEBUG = True

ALLOWED_HOSTS = []


CAMPAY_API_KEY = "n0HaXjWyGPueoSvEPuVcm6Z79PojGIfEDYLcr8t9p1WnxoGWCdbYYl4wfdNKVZE6CvQetJvY7X2xD63e2JDDGw"
CAMPAY_SECRET_KEY = "rD4NHr1VJKP0qMP91lqNN_VCzKYHeEmUNY5YoPYX5GoeWFog2PPXCwHs5wS5ufgJDnbHAkKtmun6XAGBiTjgAg"
CAMPAY_BASE_URL = "https://api.campay.net/api/token/" 

# Application definition

INSTALLED_APPS = [
    'AUTH',
    'PRESSING',
    
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'django.contrib.sites', 
    
    'allauth',
    'allauth.account',
    'allauth.socialaccount',
    'allauth.socialaccount.providers.google',
     



]
SITE_ID = 1

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',

    'allauth.account.middleware.AccountMiddleware',
]

ROOT_URLCONF = 'FreshFold.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'Templates')],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',

                # Required for allauth templates to function
                # 'allauth.account.context_processors.account',
                # 'allauth.socialaccount.context_processors.socialaccount',
            ],
        },
    },
]

WSGI_APPLICATION = 'FreshFold.wsgi.application'

ASGI_APPLICATION = 'FreshFold.asgi.application'

CHANNEL_LAYERS = {
    'default': {
        'BACKEND': 'channels.layers.InMemoryChannelLayer'
        # Pour la prod, utilise Redis :
        # 'BACKEND': 'channels_redis.core.RedisChannelLayer',
        # 'CONFIG': {"hosts": [('127.0.0.1', 6379)]},
    },
}


DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# DATABASES = {
#     'default': {
#         'ENGINE': 'django.db.backends.mysql',
#         'NAME': 'FreshFold',          # Nom de votre base
#         'USER': 'root',        # Utilisateur MySQL
#         'PASSWORD': '',
#         'HOST': '127.0.0.1',          # Ou '127.0.0.1'
#         'PORT': 3306,               # Port par défaut de MySQL
#         'OPTIONS': {
#             'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",  # Évite les avertissements
#             'charset': 'utf8mb4',    # Encodage étendu (émojis, etc.)
#         },
#     }
# }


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

# **********************************************************************************************



# Backend d'authentification pour allauth
AUTHENTICATION_BACKENDS = (
    # Required for admin panel login
    'django.contrib.auth.backends.ModelBackend',
    # allauth specific authentication methods, such as login by email
    'allauth.account.auth_backends.AuthenticationBackend',
)


# ACCOUNT_AUTHENTICATION_METHOD = "username_email" # Permet la connexion par nom d'utilisateur ou email
# ACCOUNT_EMAIL_REQUIRED = True # Exige un email
ACCOUNT_USERNAME_REQUIRED = False # N'exige pas de nom d'utilisateur (peut être généré automatiquement)
ACCOUNT_SIGNUP_PASSWORD_ENTER_TWICE = False # Pas besoin de retaper le mot de passe à l'inscription
ACCOUNT_SESSION_REMEMBER = True # Permet de "se souvenir de moi"
ACCOUNT_UNIQUE_EMAIL = True # Assure que les emails sont uniques
SOCIALACCOUNT_AUTO_SIGNUP = True
ACCOUNT_AUTHENTICATION_METHOD = "email"
ACCOUNT_EMAIL_VERIFICATION = 'none'
SOCIALACCOUNT_EMAIL_REQUIRED = False  # Ne force pas la saisie d'email
ACCOUNT_EMAIL_REQUIRED = False



LOGIN_REDIRECT_URL = '/pressing/dashboard_client' # URL de redirection après connexion réussie
ACCOUNT_LOGOUT_REDIRECT_URL = '/' # URL de redirection après déconnexion réussie




SOCIALACCOUNT_PROVIDERS = {
    'google': {
        'APP': {
            'client_id': '214396274816-a3ll1sn5lui4faabn04dsc9hl0stkb0h.apps.googleusercontent.com',
            'secret': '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',
            'key': ''
        },
        'SCOPE': [
            'profile',
            'email',  # <--- Assurez-vous que 'email' est inclus ici
        ],
        'AUTH_PARAMS': {
            'access_type': 'online',
            'prompt': 'select_account',  # Force l'affichage direct du sélecteur de compte
        }
    }
}



# **********************************************************************************************

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_TZ = True


BASE_DIR = Path(__file__).resolve().parent.parent
STATIC_URL = 'static/'
STATICFILES_DIRS =[BASE_DIR,'static']
MEDIA_URL ='media/'
MEDIA_ROOT= os.path.join(BASE_DIR, 'media')



DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


