from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
from FreshFold import settings
from .views import *
# from .views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',couverture, name="couverture"),
    path('accounts/', include('allauth.urls')),
    path('pressing/', include('PRESSING.urls')),
    path('pressing/', include('AUTH.urls')),  
    path('payment/notify',notify, name="notify"),
    path('payment/return',retour, name="retour"),
    path('payment',init_payment, name="payer"),


] + static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)
